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
- No compatibility claim is made yet for Unity 5.5.0f3 on Xbox 360.

## Work sequence
1. Audit the existing devkit toolchain and its actual Xbox target capabilities.
2. Inspect the original managed assemblies and enumerate Unity API references and native plugin dependencies.
3. Inventory Unity scenes/assets and identify the minimum engine subsystems needed by the original game.
4. Build and test a minimal independent Xbox 360 diagnostic using the existing devkit before attempting game integration.
5. Make a go/no-go assessment based on measured API coverage and console constraints.

## Acceptance rules
- Do not replace original gameplay with a visual remake.
- Do not claim the game runs until the original game code and content are demonstrably executing on real hardware.
- Keep proprietary game files and assets out of this public repository; only the owner-provided local copies are used for analysis.
- Record every tested build, toolchain revision, and real-console result.

## Current status
Branch created for isolated investigation. No Tattletail code has been ported and no Tattletail `.XEX` exists yet.
