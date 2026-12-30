# RIG-CHECKLIST-V26

Scope: Stage 0 validation capture plan for `Zenith/Fit/V26/Interceptor.glb`.

Status: **Planning/checklist scaffold only**. No pass/fail outcomes are recorded in this document.

---

## 0) Capture package requirements (for every test)

- Capture folder: `Zenith/Fit/evidence/validation-rig-v26/`
- Naming:
  - Stills: `RIG-<area>-<view>-V26-###.png`
  - Video: `RIG-<area>-V26.mp4`
  - Notes: `RIG-OBSERVATIONS-V26.md`
- Required angles per test set:
  - Side orthographic (left)
  - Front 3/4 (left)
  - Rear 3/4 (left)
  - Top-down
  - Driver-seat POV (where relevant)
- Every test record must include:
  - Build ID / date / operator
  - Test setup (pose/control input)
  - Expected pass criteria
  - Observed result
  - Evidence filenames

---

## 1) Seat validation

### Test objective
Validate that single-seat driver position, entry clearance, and seated sightline are usable and consistent.

### Capture angles
- Driver-seat POV (primary)
- Side orthographic (for seat height and fore/aft location)
- Top-down (for lateral centering)

### Pass criteria
- Seat root is centered on vehicle centerline (no visible lateral offset in top view).
- Driver eye-line is above dashboard top edge and below canopy frame occlusion band in POV.
- Leg/knee space does not visibly intersect dashboard/steering geometry in seated pose.
- Seat transform remains stable while steering/suspension are actuated (no drift/jitter).

### Fail conditions
- Any clipping/intersection in neutral seated pose.
- Eye-line blocked by canopy frame in neutral forward view.
- Seat offset from centerline or transform drift during animation.

---

## 2) Canopy lift/slide clearance

### Test objective
Verify canopy open/close motion has no body collisions and completes full travel.

### Capture angles
- Side orthographic (primary for travel path)
- Front 3/4 (header/side rail clearances)
- Rear 3/4 (rear rail and tail clearance)

### Pass criteria
- Canopy clears A-pillars, roof frame, and rear body through full range (closed -> open -> closed).
- No mesh penetration during transition frames.
- Final open and closed keyframes match intended alignment (no gap spike, no over-travel).
- Motion path is continuous (no snap/pop between keyframes).

### Fail conditions
- Any frame with canopy/body penetration.
- End-state misalignment or visible floating gap beyond design intent.
- Discontinuous transform jump.

---

## 3) Steering articulation

### Test objective
Validate front wheel steering bones/pivots and linkage behavior at full lock both directions.

### Capture angles
- Front view (primary lock symmetry)
- Top-down (turn angle and toe behavior)
- Front 3/4 (linkage clearance)

### Pass criteria
- Left/right max lock is symmetric within acceptable tolerance (visual match; measured if tools available).
- Wheel rotates around steering pivot without off-axis wobble.
- Tie-rod/arm linkages do not clip wheel, tire, or chassis.
- Neutral steering returns to zero without residual offset.

### Fail conditions
- Asymmetric lock range, wobble, or residual yaw at neutral.
- Visible clipping at any lock angle.

---

## 4) Wheel rotation

### Test objective
Confirm wheel spin axis, direction, and hub stability under forward/reverse motion.

### Capture angles
- Side orthographic (spin axis and contact behavior)
- Front view (camber/wobble visibility)

### Pass criteria
- Front and rear wheels spin around local axle axis (no cone wobble).
- Forward input rotates all driven wheels in correct direction; reverse flips direction.
- Hubs remain seated (no radial drift from wheel center).

### Fail conditions
- Off-axis rotation, hub drift, or incorrect spin direction mapping.

---

## 5) Suspension travel

### Test objective
Validate suspension compression/rebound for clearance, pivot integrity, and wheel contact behavior.

### Capture angles
- Side orthographic (primary travel arc)
- Front view (left/right sync)
- Rear 3/4 (rear linkage clearance)

### Pass criteria
- Compression/rebound occurs through intended range without geometry collision.
- Wheel remains visually grounded through nominal ride travel.
- Suspension pivots remain fixed to mount points (no sliding mounts).
- Left/right behavior is consistent under mirrored inputs.

### Fail conditions
- Clipping at full bump/droop, pivot drift, or wheel detachment artifacts.

---

## 6) Arm travel / pivots (rear arm + related articulated members)

### Test objective
Validate rear arm kinematics and pivot-chain consistency across travel.

### Capture angles
- Side orthographic (primary arm path)
- Top-down (pivot chain alignment)
- Rear 3/4 (hub interface)

### Pass criteria
- Arm rotates around intended pivot(s) only; no unintended secondary translation.
- Pivot bosses remain coincident with rig control points through full travel.
- Arm-to-hub interface remains aligned (no twist mismatch).
- No arm/chassis or arm/wheel penetration.

### Fail conditions
- Pivot drift, broken hierarchy behavior, or penetration at any sampled frame.

---

## 7) Test execution order (rig)

1. Baseline pose capture (all required angles).
2. Seat validation.
3. Canopy lift/slide cycle.
4. Steering full-lock sweeps.
5. Wheel spin forward/reverse.
6. Suspension bump/rebound sweeps.
7. Arm/pivot full-range sweep.
8. Consolidate observations in `RIG-OBSERVATIONS-V26.md`.

---

## 8) Sign-off fields (leave blank until real run)

- Rig operator: [name]
- Reviewer: [name]
- Date: [YYYY-MM-DD]
- Build / commit: [hash]
- Result: [PASS / FAIL / BLOCKED]
- Blocking issues summary: [text]

> Stage 0 is **not approved** by this checklist. Approval requires completed evidence and independent review.
