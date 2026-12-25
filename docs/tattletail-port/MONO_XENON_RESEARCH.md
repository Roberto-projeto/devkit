# Runtime research: Mono/Xenon

## Repository inspected

- Project: `xenosworks/mono-xenon`
- Branch: `xenon`
- Public repository: https://github.com/xenosworks/mono-xenon
- The repository README describes Mono as a .NET/CLR implementation: managed assembly loading/execution, garbage collection, JIT/AOT compilation and the base class libraries.

## What this means for Tattletail

The game's `Assembly-CSharp.dll` is a managed assembly, so a compatible CLR/Mono runtime is one required part of executing its C# code. The Mono/Xenon source is therefore a relevant runtime candidate to investigate for the Xbox 360 target.

Mono does not, by itself, implement Unity's engine APIs. Tattletail also references Unity types and systems for object/component lifecycle, scenes, physics, input, rendering, audio, UI and coroutines. Those APIs must be supplied by a compatible Unity player/runtime layer, or by a carefully validated compatibility implementation that preserves the original game behavior and assets. A CLR that merely loads the C# assembly is not enough to run the game.

## Integration investigation checklist

1. Record the exact Mono/Xenon commit and supported target ABI/toolchain.
2. Verify whether its runtime can load the game's managed assembly format and Unity 5.5-era managed profile.
3. Check AOT/JIT requirements on Xbox 360 and whether the target build supports the needed execution mode.
4. Inventory P/Invoke calls and native libraries. Windows Steamworks imports must be isolated from core gameplay and mapped to a platform service where appropriate.
5. Determine how Unity's native engine entry points are expected to be provided. Do not treat the presence of `UnityEngine.dll` as proof that the native Unity player is available.
6. Prototype a minimal managed test executable on the target before attempting the full game.

## Current conclusion

Keep Mono/Xenon as the managed-runtime research candidate. In parallel, the key engineering task is identifying a compatible Unity 5.5 player/runtime path for Xbox 360 and mapping the exact Unity API surface used by Tattletail. No game port or XEX build is claimed by this research note.
