# ZENITH — Character Track Brief (Greybox Only)

Status: **Stage 0 production track active**  
Scope: **Layout, proportions, gameplay readability only** (no materials/textures/shader polish)

## 1) Track objective
Deliver a playable third-person character foundation that supports:
- traversal,
- combat readability,
- Urban Interceptor interaction,
- clean handoff to animation and gameplay systems.

## 2) Stage 0 minimum playable spec
- Collision capsule (placeholder):
  - Height: **1.80 m** (editable)
  - Radius: **0.40 m** (editable)
- Camera:
  - Third-person over-shoulder baseline, shoulder swap optional later.
  - Start offset placeholder: back 2.8 m / up 1.5 m (editable in UE test).
- Motion baseline:
  - Walk, jog, sprint, jump, land, stop, turn-in-place.
- Interaction baseline:
  - Enter/exit vehicle,
  - interact point for objective/device,
  - weapon-ready and movement-ready stances.

## 3) Vehicle transformation constraints
Character + Interceptor constraints (Stage 0):
- No clipping at canopy open/close path.
- Character root must clear seat pivot and entry arc.
- Seat contact point and hand reach targets must be stable under steering animation.
- Exit path must be valid on both sides where level geometry allows.

## 4) Deliverables checklist
| Item | Owner | Status | Notes |
|---|---|---|---|
| Character proportion blockout (A-pose + gameplay pose) | [Owner] | TODO | Greybox meshes only |
| Collision/capsule validation in UE | [Owner] | TODO | Record dimensions used |
| Basic locomotion state set | [Owner] | TODO | Walk/jog/sprint/jump/land |
| Vehicle enter/exit markers | [Owner] | TODO | Seat + door/canopy interaction points |
| Weapon-ready stance placeholder | [Owner] | TODO | No final weapon art needed |
| Capture set (front/side/back + motion clips) | [Owner] | TODO | For review and tune |

## 5) Do / Don't
Do:
- Preserve silhouette readability and gameplay spacing.
- Keep geometry light and editable.
- Log every dimension change used in validation.

Don’t:
- Spend time on material polish.
- Lock final topology.
- Mark Stage 0 approved from this track alone.
