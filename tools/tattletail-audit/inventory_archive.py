#!/usr/bin/env python3
"""Inventory a Unity game's _Data ZIP using only the Python standard library."""
from __future__ import annotations
import argparse
import collections
import json
import zipfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="original _Data ZIP")
    parser.add_argument("-o", "--output", type=Path, help="write JSON report")
    parser.add_argument("--verify-crc", action="store_true", help="read all entries and verify ZIP CRCs")
    args = parser.parse_args()

    with zipfile.ZipFile(args.archive) as archive:
        entries = [item for item in archive.infolist() if not item.is_dir()]
        groups: dict[str, dict[str, int]] = collections.defaultdict(
            lambda: {"files": 0, "bytes": 0, "compressed_bytes": 0}
        )
        for item in entries:
            parts = item.filename.split("/")
            group = parts[1] if len(parts) > 1 else "(root)"
            groups[group]["files"] += 1
            groups[group]["bytes"] += item.file_size
            groups[group]["compressed_bytes"] += item.compress_size

        report = {
            "archive": args.archive.name,
            "file_count": len(entries),
            "uncompressed_bytes": sum(item.file_size for item in entries),
            "compressed_bytes": sum(item.compress_size for item in entries),
            "crc_verified": False,
            "groups": dict(sorted(groups.items())),
            "entries": [
                {
                    "path": item.filename,
                    "size": item.file_size,
                    "compressed_size": item.compress_size,
                    "crc32": f"{item.CRC:08x}",
                }
                for item in entries
            ],
        }
        if args.verify_crc:
            bad = archive.testzip()
            if bad is not None:
                raise SystemExit(f"CRC failure: {bad}")
            report["crc_verified"] = True

    output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
