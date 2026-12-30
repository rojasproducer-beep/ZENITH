"""Video reference register: the four Crackdown gameplay references, their sources,
durations, what each teaches, and the keyframes extracted from them."""
import json, os

SRC = 'C:/Users/TYG3R/Pictures/GAME TWO CRACKDOWN LIKE GAME/VIDEO REF'
OUT = 'Zenith/Fit/evidence'

videos = [
    dict(file='fHSCKSikcHs.mp4', title='CRACKDOWN 3 Gameplay Demo (E3 2017)', uploader='Punish',
         url='https://www.youtube.com/watch?v=fHSCKSikcHs', duration_s=455,
         role='Movement, explosions, destruction, mission tone',
         points=['Fluidity: rooftop traversal is one continuous chain — sprint, jump, dash, grab, land, keep running; no dead stop between moves.',
                 'Physics: explosions throw bodies, cars and debris with readable mass; props scatter and settle rather than vanish.',
                 'Speed/tempo: dash bursts punctuate sprinting; combat is short bursts between long traversal runs.',
                 'Explosions: orange core + white flash + smoke, with a brief camera push and screen-edge bloom; layered, not one flat sprite.',
                 'Destruction: buildings and towers come apart in stages, dust then debris, and stay as rubble.',
                 'Tone: neon cyan/teal night city with magenta and orange accents; readable silhouettes against dark sky.',
                 'HUD: minimap bottom-left, weapon wheel bottom-right, ability pips on the left edge.',
                 'Shot reference: over-shoulder camera at ~2.5 m height, 60-ish FOV, low horizon for verticality.']),
    dict(file='qlwetzvrXJ4.mp4', title='Crackdown 3 The Outlands All Orbs [Hidden/Agility]', uploader='Karl LICHT',
         url='https://www.youtube.com/watch?v=qlwetzvrXJ4', duration_s=163,
         role='Orb collection and how orbs attach to the character',
         points=['Orbs: glowing cyan/white spheres with an inner core and a soft halo; they sit on ledges and hidden spots, often above eye level.',
                 'Attach: an orb does not snap on contact — it fires a thin bright tether/streamer to the player, the streamer curves and trails, then the orb collapses into the character and the ability pip on the HUD ticks up.',
                 'Trails: the tether is a curved light ribbon with a bright head and a fading tail, plus small spark particles.',
                 'Pickup feedback: short flash on the character, HUD pip pulse, and an audio sting; no pause, movement continues.',
                 'Agility orbs are green/cyan; hidden orbs are white/blue; the colour code tells you the skill track before you collect it.',
                 'Movement: air-dash and double-jump are how you reach orbs — the orb placement is designed around the movement kit.']),
    dict(file='ttEGIxfCAx4.mp4', title='Crackdown 4 Is A MUST HAPPEN! — Why It Can’t Be Overlooked!', uploader='MOB-X Game',
         url='https://www.youtube.com/watch?v=ttEGIxfCAx4', duration_s=580,
         role='Driving, vehicles, world look, cinematics',
         points=['Vehicle passes: cars drive the raised highway and coast roads at speed; camera tracks from behind and to the side, cars bank into turns and cast long shadows.',
                 'Vehicle look: low, wide, dark bodies with strong rim light; headlight/taillight streaks read at distance.',
                 'World: coastal bay, islands, bridges, palms, rock cliffs, dense neon downtown; verticality with jump pads and rooftop routes.',
                 'Cinematics: hard cuts, short 2-3 s shots, shallow depth of field on characters, neon signage as key light.',
                 'Explosions: orange fireball with debris chunks and smoke column; cars flip and slide on the road surface.',
                 'Tempo: mission edits cut every few seconds; gameplay segments run 20-40 s before a cut.',
                 'HUD: same layout as Crackdown 3 — minimap left, weapon wheel right, ability pips left edge.']),
    dict(file='_CM0clGWhk4.mp4', title='Crackdown Xbox 360 Gameplay — Strength Skill', uploader='IGN',
         url='https://www.youtube.com/watch?v=_CM0clGWhk4', duration_s=122,
         role='Original Crackdown: strength skill, vehicle physics, HUD',
         points=['Strength skill: melee launches enemies, ground pound, and lifting/throwing cars; the skill bar fills as you fight.',
                 'Vehicle physics: cars flip, tumble and slide; a flipped car stays flipped and can be picked up and thrown.',
                 'Orbs: the original agility orbs are the same glowing pickups that upgrade the movement kit.',
                 'HUD: circular minimap bottom-left with a cone of view, ability pips stacked on the left, ammo bottom-right.',
                 'Tempo: combat is fast and loose — the player is always moving, never in cover.',
                 'World: dusk city, warm orange sky against cool street lighting.']),
]

keyframes = [
    ('01_character_platform_shooter.jpg', 'ttEGIxfCAx4', 'Character on a platform, weapon read, HUD layout'),
    ('02_orb_pickup_glow.jpg', 'qlwetzvrXJ4', 'Agility orb glowing on a rock, player approaching'),
    ('03_orb_tether_trails.jpg', 'qlwetzvrXJ4', 'Orb tethers streaming into the character'),
    ('04_rooftop_run_shift.jpg', 'fHSCKSikcHs', 'Rooftop run at speed, night city'),
    ('05_explosion_blast.jpg', 'fHSCKSikcHs', 'Explosion: core, flash, smoke'),
    ('06_vehicle_flip_physics.jpg', '_CM0clGWhk4', 'Vehicle flipped by strength skill'),
    ('07_world_vista.jpg', 'ttEGIxfCAx4', 'Coastal world vista, bridges and islands'),
    ('08_hud_agility_race.jpg', '_CM0clGWhk4', 'HUD: minimap, ability pips, weapon wheel'),
]

os.makedirs(OUT, exist_ok=True)
json.dump(dict(source=SRC, videos=videos, keyframes=keyframes), open(os.path.join(OUT, 'video-ref-index.json'), 'w'), indent=1)

# CSV register
rows = ['file,title,uploader,url,duration_s,role']
for v in videos:
    rows.append('"%s","%s","%s","%s",%d,"%s"' % (v['file'], v['title'].replace('"', "'"), v['uploader'], v['url'], v['duration_s'], v['role']))
open(os.path.join(OUT, 'VIDEO-REFERENCE-INDEX.csv'), 'w').write('\n'.join(rows) + '\n')
print('wrote', len(videos), 'videos,', len(keyframes), 'keyframes')
