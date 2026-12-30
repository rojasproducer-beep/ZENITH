# ZENITH — Production Execution Board (Greybox-Only)

Status: Active  
Mode: **Greybox / primitive layout only** (no materials, textures, shader polish)

## Track owners (fill)
- Track Lead: [Name]
- Character Lead: [Name]
- World Blockout Lead: [Name]
- Gameplay Loop Lead: [Name]
- Vehicle Fit Support Lead: [Name]
- QA/Validation Lead: [Name]

## Priority order (now)
1. Character Creation Track
2. Environment + World Blockout Track
3. Core Gameplay Loop Track
4. Vehicle Fit/Surface support (non-blocking)
5. UE integration validation

## Day-by-day (next 5 production days)

### Day 1
- Character: lock scale/capsule targets, produce first body greybox.
- World: lock Stage 0 play space boundaries and route skeleton.
- Gameplay: lock P0 loop diagram + controller baseline task split.
- Vehicle support: freeze current fit baseline for integration tests.

### Day 2
- Character: locomotion placeholders (walk/jog/sprint/jump).
- World: first pass traversal lanes + 2 encounter spaces.
- Gameplay: implement movement + interaction shell.
- Validation: capture first cross-track integration checklist.

### Day 3
- Character: vehicle entry/exit alignment points.
- World: objective pathing (critical + optional loop).
- Gameplay: first encounter + objective completion trigger.
- Validation: issue triage, blocker reassignment.

### Day 4
- Character: iteration pass from gameplay feedback.
- World: combat readability pass, spacing corrections.
- Gameplay: extraction/fail-reset loop.
- Validation: full run smoke test.

### Day 5
- Character: record validation captures.
- World: record traversal/encounter captures.
- Gameplay: complete one end-to-end playable loop.
- Validation: Stage 0 readiness report draft.

## Cross-track dependencies
- Character -> Gameplay: movement states + interaction points.
- World -> Gameplay: encounter lanes + objective spaces.
- Vehicle -> Character/Gameplay: enter/exit and clearances.

## Daily required outputs (every track)
1. One measurable artifact (file, build, capture, or checklist update)
2. One blocker list with owner + ETA
3. Next 24h top 3 actions

## Blocker escalation rule
If a blocker stalls >4 hours, reassign within same day and continue in parallel.
