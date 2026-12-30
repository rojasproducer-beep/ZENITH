# Core Loop P0 Breakdown (Day 1)

Timestamp: 2026-12-30 04:30 EST  
Mode: Greybox-first

## P0 sequence
1. Traverse space
2. Engage encounter
3. Complete objective step
4. Reach extraction trigger
5. Resolve run (success/fail)

## Task breakdown
- Player controller baseline (IN PROGRESS)
- Combat encounter prototype (IN PROGRESS)
- Objective chain prototype (IN PROGRESS)
- Extraction trigger (PROMOTED TO IN PROGRESS)
- Fail/reset loop (PROMOTED TO IN PROGRESS)

## Dependencies
- Character: movement and interaction markers
- World: route lanes and encounter spaces

## Acceptance gates
- One complete loop can be executed end-to-end.
- Failure path returns to runnable state.
- Extraction trigger condition is testable.
