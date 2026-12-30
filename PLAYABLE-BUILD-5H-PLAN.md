# ZENITH — Playable Build Plan (Next ~5 Hours)

Mode: Greybox-first, no material polish  
Goal: One first playable loop build as fast as possible.

## Timebox plan

### 0:00–1:00 — Foundation lock
- Confirm Character/World/Gameplay Day1 artifacts in repo.
- Confirm vehicle Stage 0 baseline is integrated as support asset.
- Confirm Jolt plugin is present in `Plugins/UnrealJolt`.

### 1:00–2:00 — World + character wiring
- Build first test slice lane (spawn -> encounter -> objective -> extraction).
- Drop character controller baseline into slice.
- Place vehicle entry/exit interaction points.

### 2:00–3:00 — Core loop wiring
- Implement/enable first encounter trigger.
- Implement objective step completion trigger.
- Implement extraction trigger.
- Implement fail/reset fallback.

### 3:00–4:00 — Physics + motion sanity
- Enable Jolt plugin in project and configure basic layers.
- Tag first dynamic/static test actors (`jolt-dynamic`, `jolt-static`) where needed.
- Validate car movement sanity in test slice.

### 4:00–5:00 — First playable package
- Run first full dry loop.
- Log issues (severity-tagged).
- Produce first build/report snapshot and next-fix queue.

## Must-have deliverables by end of window
1. One end-to-end playable loop run record.
2. One issue list with severity + owner placeholders.
3. One updated tracking snapshot with blockers/next steps.

## Hard constraints
- No material/shader polish detours.
- Keep scope to first playable loop only.
- Stage 0 approval remains out of scope.
