# Jolt Integration Notes (UE5)

Timestamp: 2026-12-30 04:32 EST

## Source selected
- UE plugin: `https://github.com/Yadhu-S/UnrealJolt`
- Upstream physics library: `https://github.com/jrouwe/JoltPhysics`

## Why this source
- Active UE5 plugin focused on Unreal integration.
- Explicit install path as UE plugin.
- Documents deterministic and multiplayer-oriented use cases.

## Repository integration mode
- Added as git submodule:
  - `Plugins/UnrealJolt`

## Important caveats from plugin readme
- Bolt-on integration, not full Chaos replacement.
- UE version requirement notes UE 5.8.1 (may work on other versions).
- Multicore processing notes mention limitations in current implementation.

## Next integration actions
1. When UE project is in repo, enable UnrealJolt from Plugins panel.
2. Configure `Project Settings -> Plugins -> Jolt`.
3. Validate first dynamic/static actor tagging and runtime behavior.
4. Record UE-side observations in validation notes.
