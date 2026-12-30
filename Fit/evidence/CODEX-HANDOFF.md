# ZENITH — Codex handoff (Stage 0 Urban Interceptor, vehicle)

**Read this first, then `PROJECT-ZENITH-HANDOFF.md` (the original brief).** This document is the
state of the work at handover, what was measured, what was decided, and exactly what is left.

---

## 0. Where everything is

| Thing | Path |
|---|---|
| Workspace | `C:/Users/TYG3R/.abacusai-bot/session-home/` |
| Isolated repo | `C:/Users/TYG3R/.abacusai-bot/session-home/Zenith/` (git) |
| Blender | `D:/blender.exe` — 5.3.1, run with `-b -P` |
| Unreal Engine | `D:/UE_5.9/` |
| Source references | `C:/Users/TYG3R/Pictures/GAME TWO CRACKDOWN LIKE GAME/IMAGES REF/` (54 files) |
| Video references | `.../GAME TWO CRACKDOWN LIKE GAME/VIDEO REF/` (4 mp4 + 4 .url + `keyframes/`) |
| Workbook | `Zenith/Fit/Zenith-Master.xlsx` (5 sheets; backup `evidence/Zenith-Master-original-backup.xlsx`) |
| Current model | `Zenith/Fit/V26/` — `Interceptor.blend`, `Interceptor.glb`, `Profile.png`, `Front.png`, `Rear.png` |
| Preserved baseline | `Zenith/Fit/evidence/V25-preserved/` (never overwrite) |
| Evidence | `Zenith/Fit/evidence/` (measurements, overlays, reports) |
| Generators | `Zenith/build.py`, `Zenith/Fit/pass5.py`, `Zenith/Fit/pass6.py` |
| Tools | `Zenith/Fit/tools/measure.py`, `ref_index.py`, `build_master_sheet.py`, `build_master_xlsx.cjs`, `video_ref_index.py` |

Git log (local, no remote push confirmed):

```
297d1a4 V26 third pass: canopy within 47mm of S0-A, front wheel contact matched
e02c6d1 V26 second pass: canopy lowered to reference height, front wheel ground line corrected
5a47fb8 V26: canopy raised, wheels set to one ground line; five-view renders + measured overlay
0cd60cd Video reference register: four Crackdown gameplay references downloaded, analysed, keyframes
cc1800a Reference library: 54 IMAGES REF classified, master reference sheet, workbook sheet
2d7dafa Zenith V2.5: traced side sections, exposed swingarm, wheel detail; Fit pipeline + workbook
3aa46ce Zenith V2.0: Stage 0 Urban Interceptor modular geometry and three camera studies
```

---

## 1. Gate state

**Phase 04D. HOLD. Stage 0 is NOT approved.** V2.5 was preserved and V26 is the current working
iteration. Nothing in this handoff claims approval.

- Stage 5 / Stage 10 crops (`Fit/Stage5.png`, `Fit/Stage10.png`) are **unapproved and on hold** —
  they are untracked in git on purpose. Do not use them until Stage 0 passes.
- The workbook's Review gates wording was changed to **delegated review** (a fresh independent AI
  verifies against S0-A/S0-B; the user ratifies). Do not revert it to "User must approve".

---

## 2. The vehicle spec (from the brief)

- Urban Interceptor: **4.40 × 2.00 × 1.45 m** (length × width × height), Stage 0.
- Two independently steered front wheels, one centred rear wheel, tri-motor electric drive.
- Low forward-biased centre of mass, arcade handling grounded in physics.
- Single fighter seat. Canopy **lifts then slides back**.
- Exposed rear swingarm. Permanently installed upgrade hardware, adaptive materials.
- Apex speed target **220 mph** (target, not a measured result).
- One vehicle, 11 levels (0–10), three design anchors (0, 5, 10). Do not freeze topology before
  comparing all anchors.

## 3. References (the three approved ones)

| File | What it is |
|---|---|
| `IMAGES REF/Gemini_Generated_Image_f16b196369a661d5.jpeg` | 3-stage master sheet (Stage 0 / 5 / 10) — **approved** |
| `IMAGES REF/download.png` | Approved V1.0 side view (2048×1152) → workspace `ref1.png` (850×478) |
| `IMAGES REF/download (1).png` | Approved V1.1 front three-quarter → workspace `ref0.png` |
| workspace `Urban_Interceptor_Stage_0.png` | Approved Stage 0 excerpt (441×198) |

No approved top or rear view exists — do not invent one as "approved".

All 54 IMAGES REF files were classified: **3 approved, 15 style, 36 secondary, 0 duplicates**
(`evidence/refthumbs/classification.json`, `evidence/REFERENCE-INDEX.csv`). The master reference
sheet (`evidence/MASTER-REFERENCE-SHEET.png`) puts all 54 under one shared palette bar.

**Duplicate rule:** never reuse an asset already referenced for the first car. The approved Stage 0
car appears once, at the top of the master sheet.

## 4. Video references (new this session)

Four Crackdown gameplay references were downloaded from the `.url` shortcuts already in `VIDEO REF/`
and are now playable mp4 files in that folder:

| File | Title | Length | Role |
|---|---|---|---|
| `fHSCKSikcHs.mp4` | CRACKDOWN 3 Gameplay Demo (E3 2017) | 7:35 | Movement, explosions, destruction, tone |
| `qlwetzvrXJ4.mp4` | Crackdown 3 The Outlands All Orbs [Hidden/Agility] | 2:43 | Orb collection and **how orbs attach** |
| `ttEGIxfCAx4.mp4` | Crackdown 4 Is A MUST HAPPEN! | 9:40 | Driving, vehicles, world look, cinematics |
| `_CM0clGWhk4.mp4` | Crackdown Xbox 360 Gameplay — Strength Skill | 2:01 | Strength skill, vehicle flip/throw physics, HUD |

- Register: `evidence/VIDEO-REFERENCE-INDEX.csv` + `evidence/video-ref-index.json`
- Keyframes: `VIDEO REF/keyframes/` (8 stills, named for what they show)
- Full point-by-point breakdown: `evidence/VIDEO-REFERENCE-ANALYSIS.md` (fluidity, physics,
  speed/tempo, explosions, orb attach, vehicle passes, HUD, colour, and a "what we still have to
  hit" table).

**Key points from the analysis (the "to the T" checklist):**
- Traversal is one continuous chain — sprint → jump → air-dash → grab → land → keep running, no
  settle, no dead frame. 60 fps floor, <80 ms input latency.
- Physics has readable mass: thrown cars tumble and slide, flipped cars stay flipped and can be
  picked up again; debris persists and settles.
- Tempo: long traversal runs broken by 2–4 s combat bursts; no cover, no reload lock.
- Explosions are layered: white-hot core → orange fireball → dark smoke → dust ring → debris, with
  a brief camera push and <1 s to readable; secondary fires burn 2–5 s.
- Orbs: glowing sphere with core + halo, colour-codes the skill track; on approach it fires a
  **curved light tether** (bright head, fading tail, sparks) to the character, the orb **collapses
  into the body**, HUD pip pulses and ticks up — **no pause**.
- Vehicle passes: behind-and-left camera, cars bank into turns, long shadows, light streaks.
- HUD: circular minimap bottom-left, ability pips left edge, weapon wheel bottom-right, objective
  top-left; thin, low-contrast, never covers the centre.
- Colour: teal/cyan base, magenta and orange accents, rim-lit dark silhouettes — matches the
  Stage 0 palette bar.

## 5. What was measured (the evidence)

Tool: `Zenith/Fit/tools/measure.py <render.png> <out_prefix>` — threshold silhouette, both images
resized to 850×478, scale fixed at **169.09 px/m** from the 4.40 m target length. Every number is
derived, none typed by hand. Outputs JSON + overlay PNG (red = reference only, cyan = render only,
white = shared).

**V2.5 vs S0-A (side):**

| Measure | S0-A | V2.5 | Delta |
|---|---|---|---|
| Length | 4.39 m | 4.39 m | +6 mm |
| Height (bbox) | 1538 mm | 1437 mm | **−101 mm** |
| Roof crown (dark canopy line, x≈460) | y 105 | y 122 | **+101 mm too low** |
| Front wheel contact | y 356 | y 353 | floats 18 mm |
| Rear wheel contact | y 351 | y 352 | sinks 6 mm |

**V26 (current) vs S0-A:**

| Measure | S0-A | V2.6 | Delta |
|---|---|---|---|
| Length | 4.39 m | 4.39 m | +6 mm ✓ |
| Height (bbox) | 1538 mm | 1455 mm | −83 mm |
| Roof crown | y 103 | y 111 | **47 mm still low** |
| Front wheel contact | y 356 | y 355 | ✓ matched |
| Rear wheel contact | y 351 | y 353 | 2 px low |

The reviewer's original "+31.1 mm length / +59.6 mm height" did **not** reproduce with this
silhouette method. Both readings agree the roof is the main error and the wheels were not on one
contact line. **Treat the measured numbers as the source of truth; re-run `measure.py` on any new
render.**

## 6. What V26 changed

`Zenith/Fit/pass6.py` = copy of `pass5.py` with:

1. **Canopy raised** — the `roof` table's top values lowered in 4 iterations (from ~200 to ~170
   at the crown). Canopy is now 47 mm from the reference line, down from 101 mm.
2. **Ground line** — wheel groups moved: front wheels `location.z -= .012`, rear `-=.006`.
   Front contact now matches; rear is 2 px low.

**Not yet done in V26 (the surface fixes from the reviewer's HOLD list):**
- Canopy seam / roof joint still shows a step; interior reveal is weak.
- Lamps not integrated into one unbroken strip.
- Intake/splitter: splitter is a flat shelf; the reference has a deep dark throat with a lower lip.
- Lower silver flank still shows cloudy mottling; the reference is clean satin silver with
  directional road grime low on the sill and a crisp shoulder crease.
- Swingarm is still a stubby wedge; the reference has a long tapered arm with a visible pivot boss.
- Tail is a flat blade; the reference has a raised ducktail with a red strip wrapping the trailing edge.
- Faceting / seams / overlaps in the front clamshell.

## 7. What was decided (do not re-litigate)

- **V25 is preserved, never overwritten.** All new work goes to V26+.
- **Measurement is scripted evidence** — no figure typed by hand.
- **The reference sheet is a pure contact sheet** — it invents no art.
- **Approved references are exactly 3 items** (see §3).
- **Workbook edits via exceljs/Node** (`build_master_xlsx.cjs`) because `openpyxl`/`xlsxwriter`
  are not installed in this Python. Original `.xlsx` is backed up first.
- **Delegated review** wording in the workbook (independent AI verifies; user ratifies).
- **Ruflo was not installed** — it is an npm harness for Claude Code/Codex; there is no `npx`/`node`
  on this machine's PATH. Reference classification was done with a sub-agent instead.

## 8. What is left — in order

1. **Close the roof number**: the canopy is 47 mm low. The `roof` table in `pass6.py` is the only
   lever (top values drive the crown). Iterate `measure.py` → adjust table → re-render. Target:
   roof crown y 103 ±2 px, rear wheel contact y 351 ±1 px.
2. **Surface fixes** (reviewer HOLD list, §6): canopy seam/roof joint, interior reveal, lamps,
   intake/splitter, silver flank grime, arm taper, ducktail, faceting.
3. **Five views**: Front, Profile, Rear are rendered; **top and chase-camera views are still
   missing** — the brief requires them plus before/after pairs and measured discrepancies.
4. **Rig checks**: single seat, canopy clearance through lift/slide, steering, rotation,
   suspension, arm travel and pivots. None of this has been demonstrated.
5. **Three-round independent review gauntlet**: delegate to a fresh AI each round, compare against
   S0-A/S0-B and the three-stage sheet, fix, repeat. Not started.
6. **Animation captures**: canopy lift/slide, steering, suspension, arm travel → video. Not started.
7. **UE5**: no playable build. `D:/UE_5.9` exists. Import the GLB (`V26/Interceptor.glb`,
   4.43 × 2.00 × 1.51 m) and validate scale/collision/gameplay separately from visual acceptance.
8. **Workbook**: update `Zenith-Master.xlsx` with V26 results and the video references.
9. **Stage 5 / Stage 10**: only after Stage 0 passes (04E–H). Preliminary crops are on hold.

## 9. How to run things

```bash
# build + render V26 (about 90 s, three renders)
D:/blender.exe -b -P Zenith/Fit/pass6.py -- V26

# measure a render against S0-A (writes JSON + overlay)
python Zenith/Fit/tools/measure.py Zenith/Fit/V26/Profile.png Zenith/Fit/evidence/V26-side

# rebuild the reference register / master sheet / workbook
python Zenith/Fit/tools/ref_index.py
python Zenith/Fit/tools/build_master_sheet.py
"$ABACUSAI_BOT_NODE" Zenith/Fit/tools/build_master_xlsx.cjs
```

## 10. The Blender MCP / live-viewpoint request

The user wants to **watch** the work happen, not read about it afterwards. Two routes:

- **Higgsfield Blender extension** is installed at
  `C:/Users/TYG3R/AppData/Roaming/Blender Foundation/Blender/5.3/extensions/user_default/higgsfield_blender/`.
  It runs a TCP exec bridge on `127.0.0.1:9876` plus an outbound MCP bridge (`mcp_service.py`,
  `mcp_bridge/`, `bridge_runner.py`). With Blender open and the extension enabled, `bpy` can be
  pushed to the **live** session — the viewport updates and the user can watch and comment.
- **Codex** can drive the desktop directly (the user has seen it run the machine). That is the
  route the user wants to switch to.

Headless `-b` renders are still the right tool for the measurement loop (they are deterministic and
fast to compare); use the live session for the user-facing "watch it happen" steps.

## 11. Blocked / not available here

- `openpyxl`, `xlsxwriter`, `scipy`, `cv2` — not installed (use Node exceljs, numpy, PIL).
- `gh` CLI — not on PATH; git works over HTTPS with the token in the environment.
- `node` / `npx` — not on PATH (use `$ABACUSAI_BOT_NODE` for Node scripts).
- `ffmpeg` — not on PATH; `imageio_ffmpeg` ships a binary (used for the video contact sheets).
- Ruflo — not installed (see §7).

## 12. One-paragraph summary for Codex

ZENITH is a UE5 third-person open-world shooter; the current milestone is the Stage 0 Urban
Interceptor (4.40 × 2.00 × 1.45 m). The vehicle is generated by `Zenith/Fit/pass6.py` (built on
`Zenith/build.py`), rendered headless with `D:/blender.exe -b -P pass6.py -- V26`, and measured
against the approved side reference with `Zenith/Fit/tools/measure.py` at 169.09 px/m. V26 is the
current iteration: the canopy is 47 mm low and the rear wheel 2 px low; the surface fixes from the
reviewer's HOLD list are not done; the top and chase views, the rig checks, the three-round review
gauntlet and the animation captures are all still outstanding. The 54 IMAGES REF files and the four
Crackdown video references are registered with analyses and keyframes. Stage 0 is not approved and
must not be marked approved until a fresh independent reviewer passes it and the user ratifies.
