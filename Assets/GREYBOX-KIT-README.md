# ZENITH Greybox Asset Kit (free, local: Blender + Python, no credits)

Rebuild: `D:/blender.exe -b -P Fit/tools/build_vehicle_greybox.py` and `D:/blender.exe -b -P Assets/tools_build_kit.py`

## Contents
| Folder | What | Status |
|---|---|---|
| `Assets/greybox/vehicles/<vehicle>/<stage>/` | 12 GLBs (4 vehicles x Stage 0/5/10) + front/back/left/right/top ortho PNGs | **Rough.** Side silhouette traced from reference crops; width/section is a generic superellipse. Wheels are placeholders. Layout/scale only. |
| `Assets/greybox/characters/char_L01..L10.glb` | 10 proxy characters | **Provisional proportions** (height 1.80 to 2.00 m, bulk 1.0 to 1.5x). NOT measured from the sheets yet. |
| `Assets/greybox/props/` | cover_low, cover_half, crate, barrier_road, pillar, ramp_15deg, wall_4m, orb, door_frame, platform_1m | Usable for blockout. |
| `World/blockout/stage0_slice_v02.glb` | Stage 0 slice | Validated layout (choke gap 9 m). Not imported to UE5 yet. |
| `Fit/stages/<vehicle>/<stage>.png` | Side crops, Stage 0/5/10 for 4 vehicles | Crop checked by eye on the contact sheet; European coupe and sports car crops flagged edge-bleed by script. |
| `Fit/stages/profiles.json` | Traced side profiles driving the vehicle greybox | Generated |

## Known gaps (honest list)
1. Vehicle top/rear/front views of the reference vehicles do NOT exist as art. Only side views were supplied. The ortho PNGs here are renders of our greybox, not reference. True rear/top reference needs hand-drawn or generated art.
2. V26 Interceptor ortho set is in `Fit/ortho/V26/`. I corrected a front/back/left/right camera mix-up in `Fit/tools/ortho_views.py`, but have not re-rendered it since.
3. The 3-wheel layout (1 rear wheel) is applied to the Interceptor only.
4. Character proportions need measuring from `ZENITH_L01..L10` sheets before they count as locked.

## Update: findings after opening the character greybox sheets
- Each `ZENITH_Lxx_greybox.png` is a 3x3 grid: THREE different bodies (rows: heavy male, female, male variant) x front/side/back. Proxy characters `char_L01..L10` model one generic body and must be split into 3 body types before they count as matching the references.
- Measurement by threshold is unreliable (textured background close to figure grey). Needs per-cell manual calibration or a segmentation tool.
- Characters sub-task blocked earlier only by folder permissions; sheets can be copied into `Characters/references/` if that route is wanted.

## Update: UE5 and world
- UE 5.9 project `UE/ZenithGreybox` created headless; 33 GLBs imported with 0 failures (`Fit/evidence/validation-ue5-v26/import-log.txt`). Scale, pivots, collision and PIE not yet checked in-editor.
- Meridian Basin macro blockout (`World/blockout/meridian_macro_v01.glb`, renders in `World/renders/`) built from `World/design/world_concept_v01.json`.
