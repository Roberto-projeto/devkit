# Tattletail — Xbox 360 port investigation

## Goal
Investigate a native Xbox 360 homebrew port that preserves the original Tattletail game data and behavior. This is a compatibility/porting project, not a remake. No original game assets are copied into this repository.

## Source files inspected
- `tattletailWindows.exe`: 32-bit Windows PE executable.
- `tattletailWindows_Data.zip`: Unity 5.5.0f3 data folder; includes `Managed/Assembly-CSharp.dll`, Unity managed assemblies, scene/asset files, and `output_log.txt`.
- The supplied archive does not include `UnityPlayer.dll`.

## Known technical constraints
- A Windows Unity executable cannot be converted directly into an Xbox 360 `.XEX`.
- The current `devkit` template is an SDL3 + Vulkan diagnostic app; it is not a Unity runtime.
- Mono/Xbox 360 support, even if usable, would only address managed-code execution. It does not provide UnityEngine native APIs, scene loading, physics, rendering, audio, input, or Unity asset deserialization.
- Unity's public reference source marks Xbox 360 as removed in Unity versions >=5.5; the original game is Unity 5.5.0f3. See [the Unity 5.5 gate](UNITY_55_XBOX360_GATE.md).
- The `xenosworks/mono-xenon` `xenon` branch is a real Xbox 360 Mono/JIT runtime, with an xsdk build and physical-console measurements. It solves the CLR layer only; see [Mono/Xenon research](MONO_XENON_RESEARCH.md).
- A separate [assembly probe XEX](../../port/tattletail-probe/README.md) is prepared to test whether Mono can open the original Unity/game DLLs. It is not yet built or run.

## Work sequence
1. Audit the existing devkit toolchain and its actual Xbox target capabilities.
2. Inspect the original managed assemblies and enumerate Unity API references and native plugin dependencies.
3. Inventory Unity scenes/assets and identify the minimum engine subsystems needed by the original game. The supplied ZIP currently inventories to 350 files / 244,014,068 uncompressed bytes; its CRC check passes. See [archive inventory](ASSET_ARCHIVE_INVENTORY.md).
4. Build and test a minimal independent Xbox 360 diagnostic using the existing devkit before attempting game integration.
5. Make a go/no-go assessment based on measured API coverage and console constraints.

## Acceptance rules
- Do not replace original gameplay with a visual remake.
- Do not claim the game runs until the original game code and content are demonstrably executing on real hardware.
- Keep proprietary game files and assets out of this public repository; only the owner-provided local copies are used for analysis.
- Record every tested build, toolchain revision, and real-console result.

## Current status
- Original `_Data` archive: 350 files, 244,014,068 uncompressed bytes; full ZIP CRC verification passed.
- Mono/Xenon: source-level support for Xbox 360 confirmed; its managed runtime is available as a potential foundation.
- Probe project: source and CMake target prepared. A GitHub Actions cloud-build workflow was added, but its first run ended in failure and produced no artifact; the probe XEX is therefore still not built or tested.
- Unity 5.5: confirmed platform blocker; no compatible Unity native player has been identified.
- No Tattletail gameplay code has been ported and no Tattletail `.XEX` exists yet.
