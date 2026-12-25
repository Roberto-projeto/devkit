# Port architecture work area

This is the target-side architecture plan for a faithful port. It deliberately keeps original game data separate from engine/platform code.

```
port/
  platform/xbox360/       Xbox-specific startup, input, storage and audio backends
  runtime/object/         GameObject, Component, Transform and lifecycle
  runtime/scene/          Scene and resource loading
  runtime/physics/        Collision, triggers and ray queries
  runtime/render/         Meshes, materials, shaders, camera and lighting
  runtime/audio/           Clips, sources, spatial audio and mixer
  runtime/animation/      Skeletons, clips and state playback
  runtime/ui/             Canvas, text and interaction prompts
  game/                   Original-game behavior integration
```

## Integration rule

Game-specific behavior belongs in `port/game`; engine compatibility belongs in `port/runtime`; Xbox 360 services belong in `port/platform/xbox360`. Avoid embedding platform checks throughout game scripts.

## First integration milestone

The first milestone is not a title screen mockup. It is a measurable loader/runtime proof:
- Read the original managed assembly and list its Unity API references.
- Load one original scene's asset metadata and identify referenced resources.
- Implement only the runtime calls proven necessary by that scene.
- Execute an original game behavior method and record its observable result.

## Build integration

The repository's existing SDL3/Vulkan template is a diagnostic reference only. Do not replace its working files or claim that it is the Unity runtime. A separate target will be added after the toolchain and API audit establish the correct runtime entry point and dependencies.
