# WORLD BLOCKOUT BRIEF (GREYBOX ONLY)

## Scope and Intent
This document defines the **Environment + World Blockout** track for ZENITH in greybox phase.

- Phase: **Greybox / blockout only**
- Excludes: material pass, texturing, lighting lookdev, shader polish
- Goal: deliver a readable, playable, performance-sane world layout for a Stage 0 vertical slice

---

## Open-World Shooter Assumptions (Working)
These are production assumptions to align layout decisions. Replace when design direction is finalized.

1. Camera/format assumption: third-person shooter readability requirements (medium-to-long sightlines plus close cover pockets).
2. Vehicle assumption: at least one drivable lane class exists for the Urban Interceptor in Stage 0.
3. Combat rhythm assumption: alternating traversal, skirmish, and recovery/reposition beats.
4. Encounter assumption: mixed engagement distances (close, mid, long) in the same macro route.
5. Streaming assumption: Stage 0 playable area can be split into contiguous cells with controlled cross-cell visibility.
6. Production assumption: world space built first for gameplay flow, visual fidelity layered later.

> Status: **Assumptions, not final design facts.**

---

## Stage 0 Vertical Slice Area Definition

### Purpose
Build one contiguous playable zone that proves:
- Core traversal loop
- Core combat loop
- Vehicle lane usability
- Cell boundary/streaming viability

### Area Envelope (Editable)
- Gross playable footprint: `[TBD_LENGTH]m x [TBD_WIDTH]m`
- Target traversal time (critical path, no combat): `[TBD_MIN]` to `[TBD_MAX]` minutes
- Encounter count target (Stage 0): `[TBD_ENCOUNTER_MIN]` to `[TBD_ENCOUNTER_MAX]`
- Streaming cell count target: `[TBD_CELL_COUNT]`

### Minimum Spatial Components
1. **Primary ingress zone** (spawn/entry legibility)
2. **Critical path corridor network** (main objective route)
3. **At least 2 side-loop spaces** (optional risk/reward or flanking)
4. **At least 1 traversal shortcut** (skill/knowledge reward)
5. **At least 1 vehicle-usable lane segment** (turn radius + speed readability)
6. **Primary climax arena** (multi-vector combat test)
7. **Extraction/egress zone** (loop closure)

---

## Route Topology

### A) Critical Path
- Single clearly legible backbone route from ingress to egress
- Player should re-acquire route after combat displacement without UI dependence
- Route should expose periodic line-of-sight breaks and re-openings

### B) Side Loops
- Optional loops reconnecting to critical path at distinct downstream points
- Loop purpose options:
  - flank route
  - elevation route
  - resource detour
- Each loop must have at least one commit point and one safe-ish re-entry point

### C) Traversal Shortcuts
- Non-obvious but readable path compression routes
- Should trade effort/risk for time or tactical advantage
- Must not hard-lock progression if missed

### Topology Placeholders (Editable)
- Critical path segments: `[TBD_SEGMENT_COUNT]`
- Side loops count: `[TBD_LOOP_COUNT]`
- Shortcuts count: `[TBD_SHORTCUT_COUNT]`
- Rejoin points count: `[TBD_REJOIN_COUNT]`

---

## Encounter Space Types (Greybox)

1. **Lane Skirmish Space**
   - Elongated combat lane
   - Forward pressure with intermittent hard cover

2. **Node Arena Space**
   - Multi-entry combat bowl/node
   - Supports wrap, flank, and suppression play

3. **Choke/Gate Space**
   - Constriction zone controlling pacing transition
   - Must provide at least one counter-angle or alternate micro-route

4. **Elevation Split Space**
   - Vertical difference creates role separation (high/low pressure)
   - Requires readable ascent/descent routes

5. **Vehicle Passage Combat Space**
   - Lane wide enough for traversal-through while maintaining infantry threat envelopes

Encounter allocation placeholders:
- Lane skirmishes: `[TBD_COUNT]`
- Node arenas: `[TBD_COUNT]`
- Chokes/gates: `[TBD_COUNT]`
- Elevation splits: `[TBD_COUNT]`
- Vehicle passages: `[TBD_COUNT]`

---

## Greybox Metrics (Editable Placeholders)
Use these as tunable production placeholders until gameplay tuning locks values.

### Combat Readability Metrics
- Average hard-cover spacing (infantry): `[TBD_MIN]m - [TBD_MAX]m`
- Soft-cover spacing: `[TBD_MIN]m - [TBD_MAX]m`
- Effective lane width (infantry): `[TBD_MIN]m - [TBD_MAX]m`
- Long-sightline cap in Stage 0 (before break): `[TBD_METERS]m`

### Traversal Metrics
- Standard jump gap: `[TBD_METERS]m`
- Max non-upgraded jump gap: `[TBD_METERS]m`
- Drop-down safe height: `[TBD_METERS]m`
- Climbable ledge height: `[TBD_METERS]m`
- Sprint-to-cover expected time window: `[TBD_SECONDS]s`

### Vehicle Metrics
- Vehicle lane clear width: `[TBD_MIN]m - [TBD_MAX]m`
- Vehicle turn pocket diameter: `[TBD_METERS]m`
- Vehicle choke minimum width: `[TBD_METERS]m`
- Mixed infantry/vehicle overlap length: `[TBD_METERS]m`

### Streaming/Perf Proxy Metrics
- Approx objects per cell (greybox primitives): `[TBD_COUNT]`
- Concurrent visible cells target: `[TBD_COUNT]`
- Worst-case overlook test point count: `[TBD_COUNT]`

---

## Deliverables for Blockout Track
1. Stage 0 blockout map with named sectors
2. Route overlay (critical path, loops, shortcuts)
3. Encounter zoning overlay by type
4. Preliminary streaming cell partition map
5. Greybox metric sheet with current values + open TBDs

---

## Open Questions (To Resolve Early)
- Final Stage 0 footprint and target traversal duration?
- Vehicle role in Stage 0: mandatory, optional, or showcase-only?
- Required encounter density per minute of progression?
- Initial streaming cell budget and max visible cell constraint?
- Target combat readability thresholds by weapon class?
