# Assembly-CSharp static audit — 2026-12-25

## Input examined

- User-provided archive: `tattletailWindows_Data.zip` (156,553,033 bytes).
- Extracted locally from `tattletailWindows_Data/Managed/Assembly-CSharp.dll` (438,784 bytes).
- Companion game assembly: `Assembly-CSharp-firstpass.dll` (402,944 bytes).
- Unity managed API assembly: `UnityEngine.dll` (1,200,128 bytes).
- Engine version recorded in the archive's `output_log.txt`: Unity 5.5.0f3.

This is a static string/PE inspection plus review of the archived Unity startup log. It is not a full IL decompilation, call graph, or runtime trace. Names below are observed symbols/strings; exact method signatures and reachability still need IL-level verification.

## Confirmed managed assembly format

`Assembly-CSharp.dll` is a PE32/i386 managed assembly:
- CLR Runtime Header is present (data directory entry 14).
- Imports `mscoree.dll!_CorDllMain`.
- It is not the native Windows game launcher; it is the game's managed C# assembly.

## Original Windows runtime evidence\n\nThe archived `output_log.txt` records Unity 5.5.0f3 starting with a Direct3D 11.0 graphics device and loading `UnityEngine.dll`, `Assembly-CSharp-firstpass.dll`, `Assembly-CSharp.dll`, `UnityEngine.UI.dll`, and `UnityEngine.Networking.dll` into the Mono child domain. It also records initialization of Unity input and touch support. This confirms the supplied build is the Windows/Direct3D player configuration, not a platform-neutral executable.\n\n## Unity API surface observed

Strings in the assembly identify these API families:

| Family | Observed symbols | Port subsystem |
|---|---|---|
| Object/scene | `UnityEngine`, `Scene`, `SceneManager`, `LoadScene`, `LoadSceneAsync`, `LoadSceneMode`, `OnSceneLoaded` | Object lifecycle, scene loading |
| Physics/collision | `Physics`, `Collider`, `BoxCollider`, `CapsuleCollider`, `Rigidbody`, `CharacterController` | Collision, movement, trigger/raycast |
| Camera/rendering | `Camera`, `CameraEvent`, `UnityEngine.Rendering`, `UnityEngine.PostProcessing`, `MeshFilter` | Camera, mesh/material/render pipeline |
| Audio | `AudioSource`, `AudioListener`, `AudioClip`, `AudioMixerGroup`, `AudioLowPassFilter`, `AudioSettings` | Voice, ambience, effects, spatial audio |
| Input | `Input`, `CrossPlatformInputManager`, `UnityStandardAssets.CrossPlatformInput` | Keyboard/controller and player controls |
| UI/events | `UnityEngine.UI`, `UnityEngine.EventSystems`, `UnityEngine.Events`, `InputField` | Menus, prompts, objectives and event routing |
| Runtime flow | `System.Collections.IEnumerator`, compiler-generated iterator symbols | Coroutines and timed sequences |
| Steam integration | `SteamAPI`, `SteamManager`, `SteamUserStats`, `Steamworks` | Achievements/platform service |

These observations establish that the original gameplay depends on considerably more than C# execution. The target runtime must supply the actual Unity behavior expected by these API families.

## Native plugin inventory

The archive contains:
- `Plugins/CSteamworks.dll`
- `Plugins/steam_api.dll`
- `Mono/mono.dll`
- `Mono/MonoPosixHelper.dll`

The assembly includes Steamworks-related symbols and diagnostic strings mentioning `steam_api.dll`. Steam support should be isolated behind a platform service so that core gameplay can be tested without the Windows Steam binaries; achievement behavior can be mapped separately. This is a compatibility boundary, not permission to substitute gameplay.

No other native plugin file with a `.dll`, `.so`, `.bundle`, or `.exe` extension was present in the archive listing.

## Game-specific systems confirmed in symbol strings

- Player: `PlayerActionController`, `PlayerSpawn`
- Tattletail: `TattletailController`, `TattletailNeeds`, `TattletailAnimator`, `TattletailCarry`
- Mama: `Mama`, `MamaManager`, `MamaSpawner`
- Interactions/objectives: `Interactable`, `Interactions`, `LevelFlow`, `QuestInteractable`
- Light/audio/dialogue: `FlashlightController`, `AudioController`, `TattleConvo`
- Scene flow: `SceneLoader`, `SkipScene`, `OnSceneLoadComplete`

## Asset payload inventory

The archive includes:
- `globalgamemanagers.assets`
- `resources.assets` (22,239,488 bytes)
- `resources.resource` (53,627,296 bytes)
- `sharedassets0.assets` through `sharedassets15.assets`
- multiple `sharedassets*.resource` files

The scene files `level0` through `level15` were also present in the archive. Asset files remain user-owned and are not copied into this repository.

## Immediate implementation order

1. Build a metadata/IL extractor for the supplied managed assemblies and export every AssemblyRef, TypeRef, MemberRef and MethodDef.
2. Trace the first playable scene from scene entry to player movement and first interaction.
3. Identify the exact Unity methods touched by that trace, including inherited MonoBehaviour lifecycle methods and coroutine yields.
4. Add a separate Xbox target/runtime skeleton only after the API surface is concrete; keep the current SDL/Vulkan diagnostic intact.
5. Isolate Steamworks calls behind a no-op-capable platform adapter for local compatibility tests; preserve game logic and record achievement differences explicitly.

## Evidence boundary

This report is based on archive inventory, PE headers and symbol/string inspection. It does not assert that any Unity subsystem has been ported, that the game currently builds for Xbox 360, or that a Tattletail XEX exists.
