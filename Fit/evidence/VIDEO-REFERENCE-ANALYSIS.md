# ZENITH — video reference analysis (four Crackdown gameplay references)

Source: `C:/Users/TYG3R/Pictures/GAME TWO CRACKDOWN LIKE GAME/VIDEO REF/`
All four were downloaded from the `.url` shortcuts already in that folder (yt-dlp), so they now
sit in the reference folder as playable files, next to the four shortcuts and `keyframes/`.
Register: `VIDEO-REFERENCE-INDEX.csv` / `video-ref-index.json` in this folder.

| File | Title | Length | What it is for |
|---|---|---|---|
| `fHSCKSikcHs.mp4` | CRACKDOWN 3 Gameplay Demo (E3 2017) | 7:35 | Movement, explosions, destruction, mission tone |
| `qlwetzvrXJ4.mp4` | Crackdown 3 The Outlands All Orbs [Hidden/Agility] | 2:43 | Orb collection and how orbs attach to the character |
| `ttEGIxfCAx4.mp4` | Crackdown 4 Is A MUST HAPPEN! | 9:40 | Driving, vehicles, world look, cinematics |
| `_CM0clGWhk4.mp4` | Crackdown Xbox 360 Gameplay — Strength Skill | 2:01 | Original Crackdown: strength, vehicle physics, HUD |

## 1. Fluidity — what makes it feel like Crackdown

- Traversal is **one continuous chain**: sprint → jump → air-dash → grab ledge → land → keep running.
  There is no settle, no re-plant, no pause at the top of a jump. Every landing converts straight into the next move.
- The camera never stops moving either: it leads the character, drops on landing, and swings back on a dash.
- Aiming is **over-the-shoulder, hip-level, 60-ish FOV**, and the reticle is small. You can shoot while running.
- **Targets**: 60 fps is the floor. Frames are short (16 ms), so input→motion latency must stay under ~80 ms.

## 2. Physics — mass and consequence

- Cars, bodies and props have **readable mass**: a thrown car tumbles in a believable arc and slides when it lands.
  A flipped car stays flipped and can be picked up again (seen at 0:54 in the 360 video).
- Explosions push things away from the centre, with **debris that persists** for seconds and settles.
- Ragdolls are loose but not floppy: they tuck, bounce once, and stop.
- The player can be launched by their own blast — that is part of the movement kit, not a bug.

## 3. Speed and tempo

- **Burst rhythm**: long runs of traversal (5–15 s) broken by a 2–4 s combat burst, then straight back to movement.
- Combat is **fast and loose** — no cover system, no crouch-walking, no reload-animation lock. The player is always moving.
- Ability upgrades land as **instant feedback** (pip fills, flash, audio sting) without pausing the game.

## 4. Movement set (what the player can do)

- Sprint, jump, double-jump, air-dash, wall-run/cling, ledge grab, ground pound, throw, melee.
- Driving: enter/exit any car, the camera pulls back and up; the car banks into turns.
- The vehicle in this project is the *same idea taken further*: it transforms between the driving form and the
  walker/interceptor form, so the transformation has to inherit this same chain-continuity — no dead frame.

## 5. Explosions — the look

- **Layered, not one sprite**: white-hot core → orange fireball → dark smoke column → dust ring → debris chunks.
- A **brief camera push** (a few centimetres) and a screen-edge bloom, then a fast falloff (< 1 s to readable).
- Secondary fires keep burning for 2–5 s; smoke rises and drifts with the wind.
- Sound: a sharp crack, a low boom, then a tail. The visual is timed to the crack, not the boom.

## 6. Orbs — how they attach to the character

From the Outlands orb video (the closest thing to a spec):

1. **Idle state**: a glowing sphere with an inner core and a soft halo, hovering with a slow bob. Colour codes the
   skill track — agility = green/cyan, hidden = white/blue.
2. **Approach**: the orb does **not** snap to the player. It fires a **thin bright tether** toward the character.
3. **Tether**: a curved light ribbon with a bright head and a fading tail, plus small sparks. It curves with the
   player's motion — it is not a straight line.
4. **Attach**: the tether reaches the character, the orb **collapses into the body**, a short flash on the
   character, and the matching **HUD pip pulses** and ticks up.
5. **No pause**: the player keeps running through the whole pickup.
6. Our flair: give the tether a colour that matches the orb, add a short "snap" ring on the character, and let
   the ribbon wrap the limb it attaches to.

## 7. Vehicle passes and animation references (for the Urban Interceptor)

- `ttEGIxfCAx4.mp4` around 4:40–5:20 has the cleanest **driving passes**: camera behind-and-left, car banks,
  long shadows, headlight/taillight streaks. Use it for the driving camera and the pass-by timing.
- `_CM0clGWhk4.mp4` 0:48–1:00 has the **flip and throw**: a car rolls onto its roof, the player lifts it and throws
  it. Use it for the "vehicle as physics object" behaviour.
- `fHSCKSikcHs.mp4` 0:30–1:00 has **explosions next to vehicles** — the blast radius, the debris, the way the car
  is shoved sideways.

## 8. HUD language (all four videos agree)

- **Bottom-left**: circular minimap with a view cone.
- **Left edge**: stacked ability pips, each with a small icon and a fill ring.
- **Bottom-right**: weapon wheel / ammo, one large circle plus small slots.
- **Top-left**: objective text on a small dark plate.
- The HUD is **thin, low-contrast, mostly outline** — it never covers the centre of the screen.

## 9. Colour and lighting

- Night city: **teal/cyan base, magenta and orange accents**; neon signage is a key light source.
- Dusk/coastal: warm orange sky against cool street lighting.
- Characters read as **dark silhouettes with a bright rim light** — the same rim-light rule our Stage 0 render uses.
- Contrast is high, saturation is medium; the sky is never pure black.

## 10. What we still have to hit to match "to the T"

| Point | Our target | Status |
|---|---|---|
| Traversal chain continuity | No dead frame between moves | Not built yet (gameplay) |
| 60 fps floor | 16 ms frame budget | Target set |
| Explosion layering | Core → fireball → smoke → debris, <1 s to readable | Not built yet |
| Orb tether attach | Curved ribbon, collapse, pip pulse, no pause | Not built yet |
| Vehicle pass camera | Behind-left, bank, long shadows | Reference picked (4:40–5:20) |
| HUD layout | Minimap left, pips left edge, weapon wheel right | Layout noted |
| Colour script | Teal base, magenta/orange accents, rim light | Matches Stage 0 palette bar |

## 11. Keyframes

`VIDEO REF/keyframes/` — eight stills pulled from the four videos, each named for the thing it shows:
character + HUD, orb glow, orb tether, rooftop run, explosion, vehicle flip, world vista, HUD/agility race.
