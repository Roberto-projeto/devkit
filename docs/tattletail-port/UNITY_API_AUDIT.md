# Unity 5.5 API audit — Tattletail

This file is the working map for extracting the original game's managed-code requirements. Update entries only after inspecting metadata or method bodies in the supplied `Assembly-CSharp.dll`.

## Confirmed game-specific type names

The following names were observed in the managed assembly's strings/metadata during the initial local inspection. Their presence does not, by itself, establish method signatures or call graphs.

| Type | Area to inspect | Priority |
|---|---|---|
| `PlayerActionController` | Player input and action state | P0 |
| `PlayerSpawn` | Initial player placement and scene entry | P0 |
| `TattletailController` | Main creature behavior | P0 |
| `TattletailNeeds` | Needs/state simulation | P0 |
| `Mama` | Antagonist behavior/state | P0 |
| `MamaManager` | Spawn and lifecycle orchestration | P0 |
| `MamaSpawner` | Spawn conditions and scene triggers | P0 |
| `FlashlightController` | Light, battery and input | P1 |
| `Interactable` | Interaction discovery and activation | P0 |
| `Interactions` | Interaction routing | P0 |
| `LevelFlow` | Objectives and scene progression | P0 |
| `QuestInteractable` | Quest/objective integration | P0 |
| `AudioController` | Music, ambience, SFX and voice | P1 |
| `TattleConvo` | Dialogue sequencing | P1 |

## API families to enumerate from Assembly-CSharp

Do not implement these from assumptions. Extract actual references from the assembly and record counts and representative call sites.

| Unity API family | Expected subsystem on target | Status |
|---|---|---|
| `UnityEngine.CoreModule` / legacy `UnityEngine.dll` object, component, transform, time | Object/component lifecycle, transforms, frame clock | Pending metadata audit |
| Scene management / Application / Resources | Scene transitions and resource loading | Pending |
| Physics / colliders / raycasts | Player movement, triggers, interactions | Pending |
| Input / legacy input manager | Keyboard/controller mappings | Pending |
| Camera / audio listener | First-person view and spatial audio | Pending |
| AudioSource / AudioClip / mixer | Dialogue, ambience, music and effects | Pending |
| Renderer / Mesh / Material / Shader | Original 3D presentation | Pending |
| Animation / Animator | Character and creature animation | Pending |
| UI / Text / Canvas | Objectives, prompts and menus | Pending |
| Coroutines / yield instructions | Timed behavior and sequences | Pending |
| Serialization / PlayerPrefs | Save state and settings | Pending |
| Native plugins / P/Invoke | Steamworks and any other native dependencies | Pending |

## Required audit output

For each referenced Unity type/member, record:
- Assembly-qualified type and exact member signature.
- Number of call sites in game assemblies.
- Calling game classes/methods.
- Whether the member is required during the first playable sequence.
- Proposed target implementation and test case.
- Any platform-specific native dependency.

## Priority order for a faithful port

1. Boot and scene/resource loading.
2. Game object/component lifecycle and frame/update timing.
3. First-person camera, movement, collision and trigger volumes.
4. Input and interaction system.
5. Tattletail AI, Mama behavior, objectives and dialogue.
6. Animation, rendering, lighting and materials.
7. Audio, spatial sound, music and voice.
8. Save/settings, menus and platform integrations.

The priority order is an investigation plan, not a claim that the listed systems have already been ported.
