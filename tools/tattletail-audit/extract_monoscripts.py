#!/usr/bin/env python3
"""Extract Unity 5.5 MonoScript metadata from globalgamemanagers.assets."""
from __future__ import annotations
import argparse
import collections
import json
import struct
import zipfile
from pathlib import Path


def align4(value: int) -> int:
    return (value + 3) & ~3


def read_string(raw: bytes, offset: int) -> tuple[str, int]:
    if offset + 4 > len(raw):
        raise ValueError("truncated string length")
    length = struct.unpack_from("<i", raw, offset)[0]
    offset += 4
    if length < 0 or offset + length > len(raw):
        raise ValueError(f"invalid string length {length}")
    value = raw[offset:offset + length].decode("utf-8", "replace").strip("\0")
    return value, align4(offset + length)


def parse_global_managers(data: bytes) -> list[dict]:
    if len(data) < 20:
        raise ValueError("file too short")
    _, _, version, data_offset = struct.unpack_from(">IIII", data, 0)
    if version != 17:
        raise ValueError(f"expected Unity SerializedFile v17, got {version}")
    endian_flag = data[16]
    if endian_flag not in (0, 1):
        raise ValueError(f"invalid endian flag {endian_flag}")
    endian = "<" if endian_flag == 0 else ">"
    pos = 20

    def unpack(fmt: str):
        nonlocal pos
        size = struct.calcsize(endian + fmt)
        if pos + size > len(data):
            raise ValueError("truncated metadata")
        result = struct.unpack_from(endian + fmt, data, pos)
        pos += size
        return result[0] if len(result) == 1 else result

    def cstring():
        nonlocal pos
        end = data.find(b"\0", pos)
        if end < 0:
            raise ValueError("unterminated metadata string")
        value = data[pos:end].decode("utf-8", "replace")
        pos = end + 1
        return value

    unity_version = cstring()
    platform = unpack("i")
    type_tree_enabled = bool(unpack("B"))
    type_count = unpack("i")
    types = []
    for _ in range(type_count):
        class_id = unpack("i")
        unpack("B")
        unpack("h")
        if class_id == 114:
            pos += 16
        pos += 16
        if type_tree_enabled:
            nodes = unpack("i")
            strings = unpack("i")
            pos += nodes * 24 + strings
        types.append(class_id)

    object_count = unpack("i")
    scripts = []
    for _ in range(object_count):
        pos = align4(pos)
        path_id = unpack("q")
        byte_start = unpack("I")
        byte_size = unpack("I")
        type_id = unpack("i")
        if type_id < 0 or type_id >= len(types):
            raise ValueError(f"invalid type index {type_id}")
        if types[type_id] != 115:
            continue
        start = data_offset + byte_start
        end = start + byte_size
        if end > len(data):
            raise ValueError("MonoScript payload outside file")
        raw = data[start:end]
        offset = 0
        name, offset = read_string(raw, offset)
        if offset + 20 > len(raw):
            raise ValueError("truncated MonoScript fixed fields")
        execution_order = struct.unpack_from("<i", raw, offset)[0]
        offset += 4
        properties_hash = raw[offset:offset + 16].hex()
        offset += 16
        class_name, offset = read_string(raw, offset)
        namespace, offset = read_string(raw, offset)
        assembly_name, offset = read_string(raw, offset)
        scripts.append({
            "path_id": path_id,
            "name": name,
            "class_name": class_name,
            "namespace": namespace,
            "assembly": assembly_name,
            "execution_order": execution_order,
            "properties_hash": properties_hash,
            "serialized_size": byte_size,
        })

    if not scripts:
        raise ValueError("no MonoScript objects found")
    return scripts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    with zipfile.ZipFile(args.archive) as archive:
        data = archive.read("tattletailWindows_Data/globalgamemanagers.assets")
    scripts = parse_global_managers(data)
    assemblies = collections.Counter(item["assembly"] for item in scripts)
    result = {
        "source": "globalgamemanagers.assets",
        "unity_version": "5.5.0f3",
        "mono_script_count": len(scripts),
        "assembly_counts": dict(sorted(assemblies.items())),
        "scripts": scripts,
        "scope_note": "MonoScript metadata only; method bodies and scene object references are not decoded.",
    }
    output = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
