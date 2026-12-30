# Free greybox builder: lofts each traced side profile into a body + wheels, exports GLB, renders 5 ortho views.
import bpy,json,os,math,bmesh
from mathutils import Vector
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P=json.load(open(ROOT+'/Fit/stages/profiles.json'))
OUT=ROOT+'/Assets/greybox/vehicles'
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,g):
    m=bpy.data.materials.new(n);m.diffuse_color=(g,g,g,1);return m
def body(d,name,stage):
    prof=d['prof'];W=d['width'];bm=bmesh.new();rings=[];K=16
    n=len(prof)
    for i,(x,top,bot) in enumerate(prof):
        t=i/(n-1);taper=min(1,math.sin(math.pi*max(t,0.02))**0.35)
        z0=max(bot,0.22);z1=max(top,z0+0.05)
        if z1-z0<0.06:z1=z0+0.06
        r=[]
        for k in range(K):
            a=2*math.pi*k/K;cy=math.cos(a);sz=math.sin(a)
            e=0.35  # superellipse -> boxy greybox section
            y=math.copysign(abs(cy)**e,cy)*W/2*taper*0.96
            z=(z0+z1)/2+math.copysign(abs(sz)**e,sz)*(z1-z0)/2
            r.append(bm.verts.new((x,y,z)))
        rings.append(r)
    for a,b in zip(rings,rings[1:]):
        for k in range(K):bm.faces.new((a[k],a[(k+1)%K],b[(k+1)%K],b[k]))
    bm.faces.new(rings[0][::-1]);bm.faces.new(rings[-1])
    me=bpy.data.meshes.new(name);bm.to_mesh(me);o=bpy.data.objects.new(name+'_body',me);bpy.context.collection.objects.link(o)
    o.data.materials.append(mat('body',.62));return o
def wheels(d,v,stage):
    L=d['length'];W=d['width'];H=d['height']
    r={'offroad_suv':0.46 if stage=='stage0' else 0.55}.get(v,0.36)
    xs=[-L/2+L*0.19,L/2-L*0.19]
    spots=[(xs[0],W/2-0.18),(xs[0],-W/2+0.18)]
    spots+= [(xs[1],0)] if v=='urban_interceptor' else [(xs[1],W/2-0.18),(xs[1],-W/2+0.18)]
    m=mat('tyre',.18)
    for i,(x,y) in enumerate(spots):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=0.30,location=(x,y,r),rotation=(math.pi/2,0,0),vertices=24)
        o=bpy.context.object;o.name=f'wheel_{i}';o.data.materials.append(m)
def shots(dst,size,ctr):
    sc=bpy.context.scene;sc.render.engine='BLENDER_WORKBENCH';sc.render.resolution_x=sc.render.resolution_y=1024
    sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True
    D=40
    for n,off in {'front':(-D,0,0),'back':(D,0,0),'left':(0,-D,0),'right':(0,D,0),'top':(0,0,D)}.items():
        c=bpy.data.cameras.new(n);c.type='ORTHO';c.ortho_scale=size;o=bpy.data.objects.new(n,c);sc.collection.objects.link(o)
        o.location=ctr+Vector(off);o.rotation_euler=(-Vector(off)).to_track_quat('-Z','Y').to_euler()
        sc.camera=o;sc.render.filepath=f'{dst}/{n}.png';bpy.ops.render.render(write_still=True)
for key,d in P.items():
    v,s=key.split('/');clear();body(d,v,s);wheels(d,v,s)
    dst=f'{OUT}/{v}/{s}';os.makedirs(dst,exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=f'{dst}/{v}_{s}.glb')
    shots(dst,max(d['length'],d['height'])*1.15,Vector((0,0,d['height']/2)))
    print('BUILT',key)
