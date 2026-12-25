#!/usr/bin/env python3
"""Index Unity 5.5.0f3 SerializedFiles in a game's _Data ZIP (metadata only)."""
from __future__ import annotations
import argparse
import collections
import json
import re
import struct
import zipfile
from pathlib import Path

CLASS_NAMES = {
    1: "GameObject", 4: "Transform", 20: "Camera", 21: "Material",
    23: "MeshRenderer", 28: "Texture2D", 33: "MeshFilter", 43: "Mesh",
    48: "Shader", 54: "Rigidbody", 56: "Collider", 64: "MeshCollider",
    65: "BoxCollider", 74: "AnimationClip", 81: "AudioListener",
    82: "AudioSource", 83: "AudioClip", 89: "Cubemap", 90: "Avatar",
    91: "AnimatorController", 95: "Animator", 104: "RenderSettings",
    108: "Light", 111: "Animation", 114: "MonoBehaviour", 115: "MonoScript",
    124: "FlareLayer", 128: "Font", 134: "PhysicMaterial", 135: "SphereCollider",
    136: "CapsuleCollider", 137: "SkinnedMeshRenderer", 142: "AssetBundle",
    143: "CharacterController", 150: "PreloadData", 157: "LightmapSettings",
    167: "AudioReverbZone", 198: "ParticleSystem", 199: "ParticleSystemRenderer",
    205: "LODGroup", 212: "SpriteRenderer", 213: "Sprite", 215: "ReflectionProbe",
    222: "CanvasRenderer", 223: "Canvas", 224: "RectTransform", 225: "CanvasGroup",
    258: "LightProbes",
}

class Reader:
    def __init__(self, data: bytes, endian: str):
        self.data = data
        self.endian = endian
        self.pos = 0

    def take(self, size: int) -> bytes:
        end = self.pos + size
        if size < 0 or end > len(self.data):
            raise ValueError(f"read outside file at 0x{self.pos:x} (+{size})")
        value = self.data[self.pos:end]
        self.pos = end
        return value

    def unpack(self, fmt: str):
        size = struct.calcsize(self.endian + fmt)
        values = struct.unpack(self.endian + fmt, self.take(size))
        return values[0] if len(values) == 1 else values

    def cstring(self) -> str:
        end = self.data.find(b"\0", self.pos)
        if end < 0:
            raise ValueError("unterminated string")
        value = self.data[self.pos:end].decode("utf-8", "replace")
        self.pos = end + 1
        return value

    def align4(self):
        self.pos = (self.pos + 3) & ~3
        if self.pos > len(self.data):
            raise ValueError("alignment outside file")


def parse_serialized_file(data: bytes, path: str) -> dict:
    if len(data) < 20:
        raise ValueError("file too short for SerializedFile header")
    meta_size, file_size, version, data_offset = struct.unpack_from(">IIII", data, 0)
    if version < 9:
        raise ValueError(f"unsupported old SerializedFile header version {version}")
    endian_flag = data[16]
    if endian_flag not in (0, 1):
        raise ValueError(f"invalid endian flag {endian_flag}")
    endian = "<" if endian_flag == 0 else ">"
    r = Reader(data, endian)
    r.pos = 20
    if version >= 22:
        raise ValueError("extended SerializedFile header (version >= 22) not implemented")
    unity_version = r.cstring() if version >= 7 else "unknown"
    platform = r.unpack("i") if version >= 8 else -1
    type_tree_enabled = bool(r.unpack("B")) if version >= 13 else True
    type_count = r.unpack("i")
    if not 0 <= type_count <= 100000:
        raise ValueError(f"implausible type count {type_count}")

    types = []
    for _ in range(type_count):
        class_id = r.unpack("i")
        if version >= 16:
            r.unpack("B")
        if version >= 17:
            r.unpack("h")
        if version >= 13:
            if version >= 16 and class_id == 114:
                r.take(16)
            r.take(16)
        if type_tree_enabled:
            node_count = r.unpack("i")
            string_size = r.unpack("i")
            if not 0 <= node_count <= 1000000 or not 0 <= string_size <= len(data):
                raise ValueError("implausible type tree size")
            r.take(node_count * 24)
            r.take(string_size)
        types.append(class_id)

    if 7 <= version < 14:
        r.unpack("i")
    object_count = r.unpack("i")
    if not 0 <= object_count <= 10000000:
        raise ValueError(f"implausible object count {object_count}")
    class_counts = collections.Counter()
    object_bytes = collections.Counter()
    for _ in range(object_count):
        if version >= 14:
            r.align4()
            r.unpack("q")
        else:
            r.unpack("i")
        r.unpack("I")
        byte_size = r.unpack("I")
        type_id = r.unpack("i")
        if type_id < 0 or type_id >= len(types):
            raise ValueError(f"invalid type index {type_id}")
        class_id = types[type_id]
        class_counts[class_id] += 1
        object_bytes[class_id] += byte_size

    script_count = 0
    if version >= 11:
        script_count = r.unpack("i")
        if not 0 <= script_count <= 1000000:
            raise ValueError(f"implausible script count {script_count}")
        for _ in range(script_count):
            r.unpack("i")
            if version >= 14:
                r.align4()
                r.unpack("q")
            else:
                r.unpack("i")

    external_count = r.unpack("i")
    if not 0 <= external_count <= 100000:
        raise ValueError(f"implausible external count {external_count}")
    externals = []
    for _ in range(external_count):
        if version >= 6:
            r.cstring()
        if version >= 5:
            r.take(16)
            r.unpack("i")
        externals.append(r.cstring())
    user_info = r.cstring() if version >= 5 else ""

    return {
        "path": path,
        "file_size": len(data),
        "serialized_file_version": version,
        "unity_version": unity_version,
        "target_platform": platform,
        "type_tree_enabled": type_tree_enabled,
        "type_count": type_count,
        "object_count": object_count,
        "script_count": script_count,
        "external_count": external_count,
        "externals": externals,
        "class_counts": {
            str(cid): {"name": CLASS_NAMES.get(cid, f"ClassID_{cid}"), "count": count}
            for cid, count in sorted(class_counts.items())
        },
        "object_bytes_by_class": {str(cid): size for cid, size in sorted(object_bytes.items())},
        "metadata_cursor": r.pos,
        "header_metadata_size": meta_size,
        "header_file_size": file_size,
        "data_offset": data_offset,
        "user_info": user_info,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    with zipfile.ZipFile(args.archive) as archive:
        names = [n for n in archive.namelist() if not n.endswith("/") and (
            re.search(r"(^|/)level\d+$", n) or n.endswith(".assets")
        )]
        reports = [parse_serialized_file(archive.read(name), name) for name in sorted(names)]
    totals = collections.Counter()
    for report in reports:
        if re.search(r"/level\d+$", report["path"]):
            for class_id, item in report["class_counts"].items():
                totals[int(class_id)] += item["count"]
    result = {
        "archive": args.archive.name,
        "serialized_file_count": len(reports),
        "scene_object_count": sum(r["object_count"] for r in reports if re.search(r"/level\d+$", r["path"])),
        "scene_monobehaviour_count": totals.get(114, 0),
        "scene_class_totals": {
            str(cid): {"name": CLASS_NAMES.get(cid, f"ClassID_{cid}"), "count": count}
            for cid, count in sorted(totals.items())
        },
        "files": reports,
        "scope_note": "Unity 5.5 SerializedFile v17 metadata index only; no object payloads or gameplay code are executed.",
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
