import bpy,os,math
from mathutils import Vector
ROOT=os.path.dirname(os.path.abspath(__file__))
def clear():bpy.ops.wm.read_factory_settings(use_empty=True)
def box(n,x,y,z,sx,sy,sz,g=.6,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.name=n;o.scale=(sx,sy,sz)
    m=bpy.data.materials.new(n);m.diffuse_color=(g,g,g,1);o.data.materials.append(m);return o
def cyl(n,x,y,z,r,d,g=.6):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=(x,y,z),vertices=16);o=bpy.context.object;o.name=n
    m=bpy.data.materials.new(n);m.diffuse_color=(g,g,g,1);o.data.materials.append(m);return o
def sph(n,x,y,z,r,g=.6):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=16,ring_count=8);o=bpy.context.object;o.name=n
    m=bpy.data.materials.new(n);m.diffuse_color=(g,g,g,1);o.data.materials.append(m);return o
# provisional proportions (level 1 -> 10): height m, bulk multiplier. Replace with measured values from reference sheets.
H=[1.80,1.80,1.82,1.84,1.86,1.88,1.90,1.92,1.95,2.00];B=[1.0,1.05,1.1,1.15,1.2,1.25,1.3,1.35,1.4,1.5]
def char(L):
    h=H[L-1];b=B[L-1];s=h/1.8
    box('pelvis',0,0,.95*s,.36*b*s,.22*s,.20*s);box('torso',0,0,1.3*s,.44*b*s,.26*s,.50*s);box('shoulders',0,0,1.52*s,.62*b*s,.24*s,.16*s)
    sph('head',0,0,1.68*s,.12*s);cyl('neck',0,0,1.58*s,.06*s,.1*s)
    for sd in(-1,1):
        box(f'thigh_{sd}',sd*.11*b*s,0,.72*s,.15*b*s,.17*s,.42*s);box(f'shin_{sd}',sd*.11*b*s,0,.30*s,.12*b*s,.14*s,.42*s);box(f'foot_{sd}',sd*.11*b*s,.05*s,.05*s,.12*s,.28*s,.10*s)
        box(f'uarm_{sd}',sd*.38*b*s,0,1.40*s,.12*b*s,.13*s,.30*s);box(f'farm_{sd}',sd*.40*b*s,0,1.10*s,.10*b*s,.11*s,.30*s);box(f'hand_{sd}',sd*.41*b*s,0,.92*s,.09*s,.10*s,.12*s)
def props():
    items=[('cover_low',lambda:box('cover_low',0,0,.8,2,.5,1.6)),('cover_half',lambda:box('cover_half',0,0,.55,2,.5,1.1)),
     ('crate',lambda:box('crate',0,0,.5,1,1,1)),('barrier_road',lambda:box('barrier_road',0,0,.45,3,.6,.9)),
     ('pillar',lambda:cyl('pillar',0,0,3,.5,6)),('ramp_15deg',lambda:box('ramp',0,0,.5,6,3,.4,rot=(0,math.radians(-15),0))),
     ('wall_4m',lambda:box('wall_4m',0,0,2,6,.4,4)),('orb',lambda:sph('orb',0,0,.5,.3,.9)),
     ('door_frame',lambda:box('door_frame',0,0,1.1,1.2,.3,2.2)),('platform_1m',lambda:box('platform',0,0,.5,4,4,1))]
    return items
def shoot(dst,ctr,size,view='front'):
    sc=bpy.context.scene;sc.render.engine='BLENDER_WORKBENCH';sc.render.resolution_x=sc.render.resolution_y=512
    sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL'
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=size;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o)
    off=Vector((0,-30,0));o.location=ctr+off;o.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler();sc.camera=o
    sc.render.filepath=dst;bpy.ops.render.render(write_still=True)
for L in range(1,11):
    clear();char(L);bpy.ops.export_scene.gltf(filepath=f'{ROOT}/greybox/characters/char_L{L:02d}.glb');shoot(f'{ROOT}/greybox/characters/char_L{L:02d}.png',Vector((0,0,1)),2.6)
for n,f in props():
    clear();f();bpy.ops.export_scene.gltf(filepath=f'{ROOT}/greybox/props/{n}.glb');shoot(f'{ROOT}/greybox/props/{n}.png',Vector((0,0,1)),7)
print('KIT DONE')
