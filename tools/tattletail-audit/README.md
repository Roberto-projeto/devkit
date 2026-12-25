# Tattletail managed assembly audit

This utility inventories CLR metadata from the original Unity managed DLLs. It is designed to produce a machine-readable starting point for the Unity API compatibility audit.

## Run

```sh
python3 -m pip install -r tools/tattletail-audit/requirements.txt
python3 tools/tattletail-audit/audit_managed.py \
  Assembly-CSharp.dll Assembly-CSharp-firstpass.dll \
  -o tattletail-managed-audit.json
```

Pass additional Unity managed assemblies (for example `UnityEngine.dll`) as positional arguments if you want their metadata inventoried too.

## Output

- Assembly references
- Type references and resolution scopes
- Member references with raw signature blobs
- Method definitions with raw signature blobs and RVAs

The output is an inventory, not a decompiler. Raw signatures are not decoded into C# declarations, and method definitions are not grouped into their declaring types yet. Use an IL decompiler for call-flow and method-body analysis.
