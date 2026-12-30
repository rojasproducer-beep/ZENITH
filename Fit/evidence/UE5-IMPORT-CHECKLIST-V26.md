# UE5-IMPORT-CHECKLIST-V26

Scope: UE5 import validation plan for Stage 0 V26.

- UE build target: `D:/UE_5.9`
- Asset under test: `Zenith/Fit/V26/Interceptor.glb`
- Evidence output root: `Zenith/Fit/evidence/validation-ue5-v26/`

Status: **Checklist scaffold only**. No import pass/fail outcomes are recorded here.

---

## 0) Preflight setup

- Confirm source asset exists and is the intended V26 candidate:
  - `Zenith/Fit/V26/Interceptor.glb`
- Confirm project and engine launch path are known:
  - Engine location: `D:/UE_5.9`
- Create evidence folders:
  - `validation-ue5-v26/screens/`
  - `validation-ue5-v26/video/`
  - `validation-ue5-v26/logs/`
  - `validation-ue5-v26/notes/`

Required artifacts per run:
- Import settings screenshots (all relevant tabs)
- Static mesh preview screenshots (orthographic + perspective)
- Physics/collision preview screenshots
- PIE sanity clip or screenshot set
- Notes file: `UE5-OBSERVATIONS-V26.md`

---

## 1) Import settings validation

### Checkpoints
- GLB imported without fatal errors.
- Units/scale option reviewed and documented.
- Mesh combines/splitting behavior captured and intentional.
- Material slots populated and named consistently.
- LOD generation/import setting documented.

### Pass criteria
- Import completes with no fatal error dialogs.
- All settings used are captured (screenshots + notes).
- Mesh/material counts align with expected package structure.

### Fail conditions
- Import aborts, missing critical mesh sections, or untracked setting deviations.

---

## 2) Scale validation

### Checkpoints
- Verify vehicle dimensions in UE5 viewport against expected design envelope.
- Compare wheelbase/overall length relative to mannequin or reference primitives.
- Confirm no unintended global scale multiplier remains on placed actor.

### Pass criteria
- Vehicle appears at intended gameplay scale (not miniature/oversized).
- Actor scale is normalized as expected for pipeline convention.
- Dimension sanity notes are logged.

### Fail conditions
- Obvious scale mismatch, non-normalized actor scale, or inconsistent dimensions.

---

## 3) Collision validation

### Checkpoints
- Inspect generated/imported collision in static mesh editor.
- Verify collision hull count and coverage (body, wheels, protrusions as intended).
- Validate no oversized hull blocking expected traversal spaces.

### Pass criteria
- Collision geometry is present and understandable for gameplay use.
- Coverage is adequate with no severe over/under-collision zones.
- Collision screenshots captured from multiple angles.

### Fail conditions
- Missing collision, severely inaccurate hulls, or unplayable blocking artifacts.

---

## 4) Pivot and transform validation

### Checkpoints
- Verify root pivot location (expected vehicle root reference point).
- Check wheel pivots/attachment transforms for usable steering/spin setup.
- Confirm orientation axes are coherent for gameplay controls.

### Pass criteria
- Root pivot supports predictable placement and rotation.
- Wheel-related pivots are positioned/oriented for downstream rig/blueprint setup.
- No major axis inversions that break controls.

### Fail conditions
- Misplaced root pivot, unusable wheel pivots, or axis orientation errors.

---

## 5) Wheel setup readiness

### Checkpoints
- Identify wheel mesh elements and naming consistency.
- Verify front vs rear wheel references can be uniquely assigned.
- Check visual alignment with suspension/arm components.

### Pass criteria
- Wheel components are clearly assignable in UE vehicle setup.
- Left/right and front/rear mapping is unambiguous.
- No obvious offset/clipping at default pose.

### Fail conditions
- Ambiguous wheel assignment, offset pivots, or default clipping.

---

## 6) Gameplay sanity (PIE smoke test)

### Checkpoints
- Place actor/vehicle setup candidate in a basic test level.
- Run PIE and verify spawn stability.
- Perform simple movement/turn/brake sanity if controls are wired.
- Observe gross clipping, flip instability, or collision traps.

### Pass criteria
- Asset can be placed and simulated without immediate catastrophic behavior.
- Any control test performed is documented with outcome.
- Blocking issues are written with reproduction steps.

### Fail conditions
- Immediate simulation instability, unusable collision response, or repeated spawn failures.

---

## 7) Execution order (UE5 track)

1. Preflight + evidence folder creation.
2. Import with captured settings.
3. Scale checks.
4. Collision checks.
5. Pivot/transform checks.
6. Wheel readiness checks.
7. PIE gameplay sanity.
8. Log findings in `UE5-OBSERVATIONS-V26.md`.

---

## 8) Sign-off fields (blank until executed)

- UE operator: [name]
- Reviewer: [name]
- Date: [YYYY-MM-DD]
- Engine build: [version]
- Asset hash/version: [id]
- Result: [PASS / FAIL / BLOCKED]
- Blocking issues: [text]

> This checklist does **not** approve Stage 0. It defines validation gates only.
