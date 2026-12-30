# ZENITH — progress report (session 2026-12-30)

**Where it stands: Phase 04D, V2.5 preserved, V26 not yet started.** Nothing here claims Stage 0 approval.

## 1. Done this session

| Item | Result | Where |
|---|---|---|
| V2.5 preserved | `Fit/V25` untouched, copied to `Fit/evidence/V25-preserved/` | `Zenith/Fit/evidence/V25-preserved/` |
| Repo checkpoint | Zenith local git: `2d7dafa` (V2.5 + Fit pipeline + workbook), earlier `3aa46ce` tag `v2.0` | `Zenith/` |
| IMAGES REF classified | 54 files, every one viewed: 3 approved, 15 style, 36 secondary, **0 duplicates** | `Fit/evidence/refthumbs/classification.json`, `REFERENCE-INDEX.csv` |
| Master reference sheet | 54 refs under one shared palette bar; approved Stage 0 refs used once at the top | `Fit/evidence/MASTER-REFERENCE-SHEET.png` |
| Workbook updated in place | 4 original sheets + images kept; new **Reference library** sheet (54 thumbnails); Review gates wording now delegated review | `Zenith/Fit/Zenith-Master.xlsx` (copy also in the Pictures folder) |
| Measurement tool | `Fit/tools/measure.py` — reference-vs-render silhouette overlay + mm deltas at 169.09 px/m | `Fit/evidence/V25-side.json`, `-overlay.png` |

## 2. What the measurements say about V2.5 (side view, S0-A = `ref1.png`)

At the handoff scale (169.09 px/m; 4.40 m = 744 px):

| Measure | S0-A | V2.5 | Delta |
|---|---|---|---|
| Length | 744 px (4.40 m) | 745 px | **+6 mm** |
| Roof crown (dark canopy line, x≈460) | y 105 | y 122 | **+100 mm too low** |
| Overall top→bottom span | 269 px (1.53 m incl. ground shadow) | 243 px | **−100 mm** |
| Front wheel ground contact | y 356 | y 353 | **−18 mm** (floats) |
| Rear wheel ground contact | y 348 | y 352 | **+24 mm** (sinks) |
| Front hub centre (dark centroid) | (227, 305) | (220, 296) | −42 mm x, −53 mm z |

So the reviewer's "+31.1 mm length / +59.6 mm height" did not reproduce with this silhouette method; the measured gap is length ≈ 0, **height ≈ −100 mm (roof too low)**. Both readings agree the roof is the main error and the wheels do not sit on one contact line. The overlay (`V25-side-overlay.png`) shows red (reference-only) across the whole canopy and cyan (render-only) under the sills.

Visual gaps confirmed by side-by-side (`_cmp2.png`):

1. Roof/canopy 100 mm too low and flatter; glass area much smaller than S0-A.
2. Front wheel floats 18 mm, rear sinks 24 mm — no common ground line.
3. Front clamshell is faceted and too wide/boxy; the reference is a smooth cheek that stops at the arch.
4. Side flank: V2.5 shows cloudy mottling; S0-A is a clean satin silver with directional road grime low on the sill and a crisp shoulder crease.
5. Swingarm is a stubby wedge; S0-A is a long tapered arm from the pivot to the rear hub with a visible pivot boss.
6. Tail is a flat blade; S0-A has a raised ducktail with a red strip wrapping the trailing edge.
7. Intake/splitter: V2.5's splitter is a flat shelf; S0-A has a deep dark throat with a pronounced lower lip.
8. Canopy seam: V2.5 roof joint is a visible step; S0-A has one continuous dark frame.

## 3. Not done (was next)

- V26 build (`Fit/pass6.py`): raise roof ~100 mm without scaling width, set both wheels on one ground line (front +18 mm, rear −24 mm), re-profile the canopy glass, smooth the clamshell, replace mottling with directional grime, taper the swingarm, raise the ducktail, deepen the intake throat.
- Five views + before/after pairs for V26; front/rear/top/chase camera set.
- Three-round independent review gauntlet (delegated to fresh reviewers) — not started.
- Animation captures (canopy lift/slide, steering, suspension, arm travel) — not started.
- Ruflo: installed nothing; it is an npm harness for Claude Code/Codex (`npx ruflo@latest init`), no `npx`/`node` on PATH here, and this app has no CLI. Work was swarmed with the sub-agent tool instead (reference classification).

## 4. Parallel validation tracks

| Track | Scope | Owner | Status | Evidence path |
|---|---|---|---|---|
| Rig motion validation | Seat, canopy lift/slide clearance, steering articulation, wheel rotation, suspension travel, arm travel/pivots | [assign] | [not started / in progress / blocked / done] | `Zenith/Fit/evidence/validation-rig-v26/` |
| UE5 import validation | Import in `D:/UE_5.9` for `Zenith/Fit/V26/Interceptor.glb`; scale, collision, pivot, wheel setup, gameplay sanity | [assign] | [not started / in progress / blocked / done] | `Zenith/Fit/evidence/validation-ue5-v26/` |
| Consolidation & review packet | Merge both track notes, list blockers, prepare handoff summary (no Stage 0 approval claim) | [assign] | [not started / in progress / blocked / done] | `Zenith/Fit/evidence/PROGRESS-REPORT.md` |

## 5. Notes / corrections

- The workbook's Review gates now say delegated review (independent AI verifies against S0-A/S0-B; user ratifies) instead of "User must approve".
- Stage 5 / Stage 10 crops remain on hold; `Fit/Stage5.png` and `Stage10.png` are still unapproved.
- No paid media calls were made.

## Roof close iteration

- Command loop used: `D:/blender.exe -b -P Zenith/Fit/pass6.py -- V26` then `python Zenith/Fit/tools/measure.py Zenith/Fit/V26/Profile.png Zenith/Fit/evidence/V26-side`.
- Final measured side result (`Fit/evidence/V26-side.json`):
  - Length: ref 744 px vs render 745 px (**+5.913978494623657 mm**).
  - Height: ref 260 px vs render 255 px (**-29.569892473118284 mm**).
  - Ground contact (measure script): ref `(361.0, 360.0)` vs render `(355.0, 351.0)`; rear contact = **y 351.0 px**.
  - Roof crown check on final `Fit/V26/Profile.png` silhouette at x=458..462: top y = **103 px** (target band y 103 ±2 px).
