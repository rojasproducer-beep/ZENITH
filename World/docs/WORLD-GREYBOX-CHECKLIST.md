# WORLD GREYBOX CHECKLIST (PASS/FAIL)

Use this checklist during greybox reviews. Mark each line **PASS** or **FAIL** and attach notes/issues.

---

## 1) Readability

- [ ] **PASS / FAIL**: Critical path is visually and spatially legible without UI guidance.
- [ ] **PASS / FAIL**: After combat displacement, player can re-orient to critical path within `[TBD_SECONDS]s`.
- [ ] **PASS / FAIL**: Major landmarks uniquely identify sectors (no ambiguous repeated silhouettes in adjacent sectors).
- [ ] **PASS / FAIL**: Sightline transitions are readable (openings and closures are intentional, not noisy).
- [ ] **PASS / FAIL**: Side loops are discoverable but not confused with mandatory progression.

---

## 2) Traversal Flow

- [ ] **PASS / FAIL**: Critical path has no dead-end traps that appear valid.
- [ ] **PASS / FAIL**: Side loops reconnect cleanly downstream and do not strand player.
- [ ] **PASS / FAIL**: Shortcuts provide meaningful route compression or tactical advantage.
- [ ] **PASS / FAIL**: Jump/climb/drop metrics are internally consistent with current movement spec.
- [ ] **PASS / FAIL**: Recovery spaces exist between high-intensity encounter nodes.

---

## 3) Combat Arenas and Combat Spaces

- [ ] **PASS / FAIL**: Each encounter space has at least two viable combat lines (not single-lane funnel only).
- [ ] **PASS / FAIL**: Cover distribution supports push, hold, and flank options.
- [ ] **PASS / FAIL**: Arena entries/exits avoid unavoidable kill funnels.
- [ ] **PASS / FAIL**: Elevation usage creates tactical difference without hard dominance.
- [ ] **PASS / FAIL**: Choke spaces include at least one counter-angle or alternate pressure option.

---

## 4) Vehicle Lanes

- [ ] **PASS / FAIL**: Vehicle lane clear width meets current placeholder metric.
- [ ] **PASS / FAIL**: Turns and junctions support intended vehicle turning radius.
- [ ] **PASS / FAIL**: Vehicle pathing does not invalidate infantry routes (both remain meaningful).
- [ ] **PASS / FAIL**: Vehicle chokepoints are intentional and telegraphed.
- [ ] **PASS / FAIL**: At least one vehicle-through combat segment is playable without collision clutter.

---

## 5) Performance Sanity (Greybox Proxy)

- [ ] **PASS / FAIL**: Streaming cell boundaries are placed at sensible occlusion/transition points.
- [ ] **PASS / FAIL**: Worst-case viewpoints do not overexpose too many cells simultaneously.
- [ ] **PASS / FAIL**: Primitive/object density per cell stays within provisional target.
- [ ] **PASS / FAIL**: No obvious high-cost visibility stacks caused by accidental wide-open overlap.
- [ ] **PASS / FAIL**: Traversal across cell boundaries is hitch-safe in review playthrough.

---

## Exit Criteria for Stage 0 Greybox

- [ ] **PASS / FAIL**: Readability section all PASS
- [ ] **PASS / FAIL**: Traversal Flow section all PASS
- [ ] **PASS / FAIL**: Combat Arenas section all PASS
- [ ] **PASS / FAIL**: Vehicle Lanes section all PASS
- [ ] **PASS / FAIL**: Performance Sanity section all PASS

If any section fails, document blockers and re-test after targeted fixes.
