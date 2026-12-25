#!/usr/bin/env python3
"""Inventory CLR metadata from Unity managed assemblies (discovery, not decompilation).

Usage:
  python3 -m pip install dnfile
  python3 tools/tattletail-audit/audit_managed.py Assembly-CSharp.dll -o audit.json

The report lists assembly references, type references, member references and
method definitions. Signatures are emitted as raw blob hex, not decoded IL.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

try:
    import dnfile
except ImportError:
    print("Missing dependency: install dnfile with python3 -m pip install dnfile.", file=sys.stderr)
    raise SystemExit(2)

def value(item):
    if item is None: return None
    return getattr(item, "value", str(item))

def coded_row(item):
    row = getattr(item, "row", None)
    if row is None: return None
    table = row.__class__.__name__
    name = value(getattr(row, "Name", None))
    namespace = value(getattr(row, "TypeNamespace", None))
    if namespace: return f"{table}:{namespace}.{name}"
    return f"{table}:{name}" if name else table

def rows(table):
    return list(getattr(table, "rows", []) or []) if table is not None else []

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assemblies", nargs="+", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    reports = []
    for path in args.assemblies:
        pe = dnfile.dnPE(str(path))
        net = getattr(pe, "net", None)
        if net is None or getattr(net, "mdtables", None) is None:
            raise SystemExit(f"{path}: no CLR metadata found")
        tables = net.mdtables
        assembly_refs = [{"name": value(getattr(r, "Name", None)), "version": ".".join(str(getattr(r, x, 0)) for x in ("MajorVersion", "MinorVersion", "BuildNumber", "RevisionNumber")), "culture": value(getattr(r, "Culture", None))} for r in rows(getattr(tables, "AssemblyRef", None))]
        type_refs = [{"namespace": value(getattr(r, "TypeNamespace", None)), "name": value(getattr(r, "TypeName", None)), "scope": coded_row(getattr(r, "ResolutionScope", None))} for r in rows(getattr(tables, "TypeRef", None))]
        member_refs = [{"parent": coded_row(getattr(r, "Class", None)), "name": value(getattr(r, "Name", None)), "signature_hex": bytes(getattr(getattr(r, "Signature", None), "value", b"")).hex()} for r in rows(getattr(tables, "MemberRef", None))]
        methods = [{"name": value(getattr(r, "Name", None)), "rva": int(getattr(r, "Rva", 0) or 0), "signature_hex": bytes(getattr(getattr(r, "Signature", None), "value", b"")).hex(), "impl_flags": str(getattr(r, "ImplFlags", "")), "flags": str(getattr(r, "Flags", ""))} for r in rows(getattr(tables, "MethodDef", None))]
        reports.append({"file": str(path), "assembly_references": assembly_refs, "type_references": type_refs, "member_references": member_refs, "method_definitions": methods, "counts": {"assembly_references": len(assembly_refs), "type_references": len(type_refs), "member_references": len(member_refs), "method_definitions": len(methods)}, "scope_note": "Metadata inventory only; not IL decompilation or proof of runtime reachability."})
    output = json.dumps(reports, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(output + "\n", encoding="utf-8")
        print(f"Wrote {args.output}")
    else: print(output)

if __name__ == "__main__": main()
