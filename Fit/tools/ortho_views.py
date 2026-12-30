import bpy,sys,os
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:];blend,out=a[0],a[1]
bpy.ops.wm.open_mainfile(filepath=blend)
sc=bpy.context.scene;sc.render.engine='BLENDER_WORKBENCH';sc.render.resolution_x=sc.render.resolution_y=1600
sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL'
sc.render.film_transparent=False;bpy.context.scene.world=bpy.context.scene.world or bpy.data.worlds.new('w')
ms=[o for o in sc.objects if o.type=='MESH' and max(o.dimensions)<20]
for o in sc.objects:
    if o.type=='MESH' and max(o.dimensions)>=20:o.hide_render=True
pts=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box]
mn=Vector((min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts)));mx=Vector((max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)))
ctr=(mn+mx)/2;size=max(mx-mn)*1.15;print("BBOX",tuple(mn),tuple(mx))
D=60
views={'front':(-D,0,0),'back':(D,0,0),'left':(0,-D,0),'right':(0,D,0),'top':(0,0,D)}
for n,off in views.items():
    c=bpy.data.cameras.new(n);c.type='ORTHO';c.ortho_scale=size;c.clip_end=500
    o=bpy.data.objects.new(n,c);sc.collection.objects.link(o);o.location=ctr+Vector(off)
    o.rotation_euler=(-Vector(off)).to_track_quat('-Z','Y' if n!='top' else 'Y').to_euler()
    sc.camera=o;sc.render.filepath=os.path.join(out,n+'.png');bpy.ops.render.render(write_still=True)
