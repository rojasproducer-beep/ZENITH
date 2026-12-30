# Meridian Basin macro greybox (v01). Run from the Zenith root:
#   D:/blender.exe -b -P World/tools/build_meridian_blockout.py
# Reads World/design/world_concept_v01.json (km) -> metres (x1000).
# Boxes are accumulated with bmesh into a few merged meshes per district.
import bpy, bmesh, json, math, os, random
from mathutils import Vector, Matrix
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = json.load(open(ROOT + "/World/design/world_concept_v01.json"))
D = {d["name"]: d for d in C["districts"]}
for d in D.values():
    d["cx"], d["cy"], d["r"] = d["x"]*1000, d["y"]*1000, d["radius_km"]*1000
    d["h0"], d["h1"] = d["height_m"]
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

COL = {"Hollow Docks": (.20,.45,.60), "Spire Ring": (.75,.78,.85), "Shear Slabs": (.70,.40,.75),
       "Ember Foundry": (.90,.40,.15), "Cradle Reach": (.80,.65,.35)}
GROUND = (.30,.30,.30); WATER = (.10,.30,.55); LINK = (.95,.90,.30)
def mat(name, c):
    m = bpy.data.materials.new(name); m.diffuse_color = tuple(c) + (1,); return m

class Mesh:
    """Accumulates primitives into one object."""
    def __init__(s, name, color): s.name, s.color, s.bm, s.n = name, color, bmesh.new(), 0
    def box(s, x, y, z0, sx, sy, sz, yaw=0.0, pitch=0.0):
        """Box centred on x,y with base at z0; sx along yaw direction."""
        r = bmesh.ops.create_cube(s.bm, size=1.0)
        M = (Matrix.Translation((x, y, z0 + sz/2)) @ Matrix.Rotation(yaw, 4, 'Z') @
             Matrix.Rotation(pitch, 4, 'Y') @ Matrix.Diagonal((sx, sy, sz, 1)))
        bmesh.ops.transform(s.bm, matrix=M, verts=r["verts"]); s.n += 1
    def disc(s, x, y, z0, rad, h, seg=64, caps=True):
        r = bmesh.ops.create_cone(s.bm, cap_ends=caps, segments=seg, radius1=rad, radius2=rad, depth=h)
        bmesh.ops.transform(s.bm, matrix=Matrix.Translation((x, y, z0 + h/2)), verts=r["verts"]); s.n += 1
    def ring(s, cx, cy, ri, ro, z0, h, seg=72):
        """Flat annulus slab (ground around an open hole)."""
        for k in range(seg):
            a0, a1 = 2*math.pi*k/seg, 2*math.pi*(k+1)/seg
            vs = []
            for z in (z0, z0+h):
                for rr, a in ((ri, a0), (ro, a0), (ro, a1), (ri, a1)):
                    vs.append(s.bm.verts.new((cx+rr*math.cos(a), cy+rr*math.sin(a), z)))
            s.bm.faces.new(vs[3::-1]); s.bm.faces.new(vs[4:8])
            for q in range(4):
                s.bm.faces.new((vs[q], vs[(q+1)%4], vs[4+(q+1)%4], vs[4+q]))
        s.n += 1
    def build(s):
        if not s.n: s.bm.free(); return None
        me = bpy.data.meshes.new(s.name); s.bm.to_mesh(me); s.bm.free()
        o = bpy.data.objects.new(s.name, me); sc.collection.objects.link(o)
        o.data.materials.append(mat(s.name, s.color)); return o

meshes = []
def M(name, color):
    m = Mesh(name, color); meshes.append(m); return m

def scatter(d, rmin, rmax, cell, fn):
    """Jittered grid inside annulus rmin..rmax around district centre; fn(x, y, r_from_centre, cell)."""
    n = int(rmax/cell) + 1
    for i in range(-n, n+1):
        for j in range(-n, n+1):
            x = (i + random.uniform(-.1, .1))*cell; y = (j + random.uniform(-.1, .1))*cell
            rr = math.hypot(x, y)
            if rmin <= rr <= rmax - cell*.4: fn(d["cx"]+x, d["cy"]+y, rr, cell)

# ---------------- Hollow Docks: low (0-60 m), water plane, piers ----------------
d = D["Hollow Docks"]
M("Docks_Water", WATER).disc(d["cx"], d["cy"], -1.5, d["r"], 1.5)          # water top at z=0
pier = M("Docks_Piers", GROUND); bld = M("Docks_Buildings", COL["Hollow Docks"])
PX = d["cx"] - d["r"]*.1
rows = []
for k in range(7):                                   # E-W piers, deck +3 m
    yy = d["cy"] - 750 + k*250
    hw = math.sqrt(max(d["r"]**2 - (yy-d["cy"])**2, 0))*.8
    if hw > 80: pier.box(PX, yy, 0, hw*2, 50, 3); rows.append((yy, hw))
QX = d["cx"] + d["r"]*.6
pier.box(QX, d["cy"], 0, 160, d["r"]*1.3, 3)          # quay spine on the east side
for yy, hw in rows:
    x = PX - hw + 30
    while x < PX + hw - 30:
        if random.random() < .08: bld.box(x, yy, 3, 6, 6, random.uniform(40, d["h1"]-3)); x += 30  # dock crane
        else:
            w = random.uniform(30, 60); bld.box(x + w/2, yy, 3, w*.85, random.uniform(24, 34), random.uniform(8, 25)); x += w
for k in range(12):
    bld.box(QX + random.uniform(-40, 40), d["cy"] + random.uniform(-.55, .55)*d["r"], 3,
            random.uniform(35, 55), random.uniform(35, 55), random.uniform(20, d["h1"]-3))

# ---------------- Spire Ring: open central shaft ringed by towers up to 420 m ----------------
d = D["Spire Ring"]; SH = 330.0; DEPTH = 300.0
g = M("Spire_Ground", GROUND)
g.ring(d["cx"], d["cy"], SH, d["r"], -4, 4)
g.disc(d["cx"], d["cy"], -DEPTH-4, SH, 4)                                    # shaft floor 300 m down
M("Spire_ShaftWall", (.45,.47,.52)).disc(d["cx"], d["cy"], -DEPTH, SH, DEPTH, 72, caps=False)
twr = M("Spire_Towers", COL["Spire Ring"])
def spire_b(x, y, rr, cell):
    if rr < SH + 90: return                           # keep rim ring clear for hero towers
    t = (rr - SH) / (d["r"] - SH)                     # 0 at rim, 1 at edge
    hmax = d["h1"] * (1 - .8*t)
    h = max(25, random.uniform(.4, 1.0) * hmax)
    s = cell * random.uniform(.45, .7)
    twr.box(x, y, 0, s, s, h, yaw=math.atan2(y-d["cy"], x-d["cx"]))
scatter(d, SH, d["r"], 85, spire_b)
for k in range(12):                                   # hero towers hugging the shaft lip
    a = 2*math.pi*k/12 + .13; rr = SH + 45
    twr.box(d["cx"]+rr*math.cos(a), d["cy"]+rr*math.sin(a), 0, 55, 55, 420 if k % 2 == 0 else 370, yaw=a)

# ---------------- Shear Slabs: floating slabs either side of a fault ----------------
d = D["Shear Slabs"]; fault = math.radians(35)
M("Slab_Ground", GROUND).disc(d["cx"], d["cy"], -4, d["r"], 4)
M("Slab_FaultTrench", (.12,.12,.12)).box(d["cx"], d["cy"], 0, 2*d["r"]*.95, 70, 1, yaw=fault)
nslab = 0
for side in (-1, 1):
    for i in range(-5, 6):
        for j in range(6):
            u = i*190 + random.uniform(-15, 15); v = side*(75 + j*150)
            x, y = u*math.cos(fault) - v*math.sin(fault), u*math.sin(fault) + v*math.cos(fault)
            if math.hypot(x, y) > d["r"] - 90: continue
            top = random.uniform(d["h0"] + 40, d["h1"] - 40) + (30 if side > 0 else 0)
            thick = random.uniform(20, 40)
            sx, sy = random.uniform(110, 150), random.uniform(70, 100)   # pitch 190/150 -> 40-80 m gaps
            m = M("Slab_%02d" % nslab, COL["Shear Slabs"]); nslab += 1
            m.box(d["cx"]+x, d["cy"]+y, top-thick, sx, sy, thick, yaw=fault)
            m.box(d["cx"]+x, d["cy"]+y, top, sx*.4, sy*.5, random.uniform(8, min(40, d["h1"]-top)), yaw=fault)

# ---------------- Ember Foundry: sheds, stacks, cranes ----------------
d = D["Ember Foundry"]
M("Foundry_Ground", GROUND).disc(d["cx"], d["cy"], -4, d["r"], 4)
fb = M("Foundry_Sheds", COL["Ember Foundry"]); cr = M("Foundry_Cranes", (.95,.75,.20))
def foundry_b(x, y, rr, cell):
    p = random.random()
    if p < .10: fb.box(x, y, 0, 14, 14, random.uniform(70, d["h1"]))           # stack / heat vent
    elif p < .24:                                                               # crane: mast + jib + counterweight
        h = random.uniform(100, d["h1"]-6); a = random.uniform(0, math.pi)
        cr.box(x, y, 0, 6, 6, h)
        cr.box(x+math.cos(a)*30, y+math.sin(a)*30, h, 120, 3, 3, yaw=a)
        cr.box(x-math.cos(a)*35, y-math.sin(a)*35, h-6, 10, 6, 6, yaw=a)
    else:
        fb.box(x, y, 0, cell*random.uniform(.5, .85), cell*random.uniform(.4, .7), random.uniform(10, 45),
               yaw=random.choice([0, math.pi/2]))
scatter(d, 0, d["r"], 100, foundry_b)

# ---------------- Cradle Reach: stepped terraces rising away from Spire ----------------
d = D["Cradle Reach"]
tr = M("Cradle_Terraces", (.55,.45,.30)); hs = M("Cradle_Houses", COL["Cradle Reach"])
STEPS = 8; rowd = 2*d["r"]/STEPS
for i in range(STEPS):
    yc = d["cy"] + d["r"] - rowd*(i+.5)               # i=0 north (Spire side), lowest
    top = (d["h1"] - 12)*(i+1)/STEPS
    half = math.sqrt(max(d["r"]**2 - (yc-d["cy"])**2, 0))*.95
    if half < 60: half = 60
    tr.box(d["cx"], yc, 0, half*2, rowd, top)
    x = d["cx"] - half + 10
    while x < d["cx"] + half - 20:                    # roofs one step down from the next terrace = path
        w = random.uniform(14, 24)
        hs.box(x + w/2, yc - rowd*.1, top, w*.85, rowd*.55, random.uniform(4, min(12, d["h1"]/STEPS)))
        x += w

# ---------------- Links (long thin boxes) ----------------
LK = {"sea-level causeway": (2, 30), "elevated expressway": (70, 26), "rail viaduct": (45, 14),
      "cable-car spans": (160, 3), "collapsed highway": (90, 26), "coastal ring road": (2, 24)}
lk = M("Links", LINK); lp = M("Link_Piers", (.5,.5,.5))
for l in C["links"]:
    a, b = D[l["a"]], D[l["b"]]
    A = Vector((a["cx"], a["cy"])); B = Vector((b["cx"], b["cy"])); u = (B-A).normalized()
    p0, p1 = A + u*a["r"]*.8, B - u*b["r"]*.8
    key = [k for k in LK if l["type"].startswith(k)][0]; z, w = LK[key]
    perp = Vector((-u.y, u.x)); yaw = math.atan2(u.y, u.x)
    L = (p1-p0).length; mid = (p0+p1)/2
    if key == "collapsed highway":                    # two stubs + 160 m jump gap
        seg = (L-160)/2
        for sgn in (-1, 1):
            c = mid + u*sgn*(80+seg/2); lk.box(c.x, c.y, z, seg, w, 4, yaw=yaw)
    elif key == "cable-car spans":                    # 3 parallel cables between towers
        for q in (-1, 0, 1):
            c = mid + perp*q*40; lk.box(c.x, c.y, z, L, w, w, yaw=yaw)
            for e in (p0, p1): t = e + perp*q*40; lp.box(t.x, t.y, 0, 12, 12, z+10)
    else:
        lk.box(mid.x, mid.y, z, L, w, 4, yaw=yaw)
    if z > 10 and key != "cable-car spans":           # piers every ~250 m (not under the gap)
        for k in range(1, int(L//250)+1):
            if k*250 > L-50: continue
            if key == "collapsed highway" and abs(k*250 - L/2) < 110: continue
            pp = p0 + u*k*250; lp.box(pp.x, pp.y, 0, 10, 10, z)
# basin floor / sea under everything
M("Basin_Sea", (.12,.22,.32)).box(0, -400, -8, 40000, 40000, 2)

# ---------------- build, export ----------------
for m in meshes: m.build()
nb = sum(m.n for m in meshes)
print("MERIDIAN objects=%d primitives=%d slabs=%d" % (len(bpy.data.objects), nb, nslab))
os.makedirs(ROOT + "/World/blockout", exist_ok=True); os.makedirs(ROOT + "/World/renders", exist_ok=True)
bpy.ops.export_scene.gltf(filepath=ROOT + "/World/blockout/meridian_macro_v01.glb")

# ---------------- render (Workbench) ----------------
sc.render.resolution_x, sc.render.resolution_y = 1800, 1200
sc.render.engine = 'BLENDER_WORKBENCH'
sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'MATERIAL'
sc.display.shading.show_shadows = True; sc.display.shading.show_cavity = True
sc.world = bpy.data.worlds.new("w"); sc.world.color = (.55,.62,.7)
def shot(name, loc, tgt, ortho=None, lens=35):
    c = bpy.data.cameras.new(name); co = bpy.data.objects.new(name, c); sc.collection.objects.link(co)
    co.location = loc; co.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    c.clip_start = 10; c.clip_end = 60000; c.lens = lens
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    sc.camera = co; sc.render.filepath = ROOT + "/World/renders/%s.png" % name
    bpy.ops.render.render(write_still=True)
shot("meridian_top", (150, -450, 12000), (150, -450, 0), ortho=10800)
shot("meridian_oblique", (-1200, -10000, 5200), (200, -300, 0), lens=40)
