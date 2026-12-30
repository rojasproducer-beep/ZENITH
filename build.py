import bpy as b, math as m, os, sys
from mathutils import Vector
from math import sin,cos,pi,sqrt
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
out=os.path.dirname(os.path.abspath(__file__))
s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.max_bounces=4;s.cycles.use_denoising=True;s.render.resolution_x=1440;s.render.resolution_y=900;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.use_persistent_data=True
s.world=b.data.worlds.new('Pearl');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.56,.61,.7,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.46
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
def mat(name,c,metal=0,r=.4,glow=0):
 a=b.data.materials.new(name);a.use_nodes=True;a.diffuse_color=(*c,1);p=a.node_tree.nodes.get('Principled BSDF').inputs;p['Base Color'].default_value=(*c,1);p['Metallic'].default_value=metal;p['Roughness'].default_value=r
 if glow:p['Emission Color'].default_value=(*c,1);p['Emission Strength'].default_value=glow
 return a
silver=mat('Satin aluminium',(.55,.56,.56),.78,.34); dark=mat('Graphite composite',(.067,.073,.08),.48,.34);under=mat('Undershield',(.021,.024,.03),.32,.38);black=mat('Recess',(.004,.005,.006),.05,.54);rub=mat('Road rubber',(.014,.015,.017),0,.6);steel=mat('Work steel',(.32,.29,.24),.85,.38);rim=mat('Machined lip',(.48,.46,.42),.87,.26);iron=mat('Oxide',(.088,.079,.066),.68,.45);glass=mat('Smoked canopy',(.026,.045,.06),.38,.145);cyan=mat('Ice LED',(.32,.83,1),.12,.18,6);red=mat('Tail LED',(.8,.013,.006),.15,.21,3);floor=mat('Seamless',(.54,.55,.575),0,.59)
def group(n,loc=(0,0,0),par=None):
 o=b.data.objects.new(n,None);s.collection.objects.link(o);o.parent=par;o.location=loc;o.empty_display_size=.12;return o
root=group('ZENITH | UI-001 | Stage 00');P=group('01 | Body',par=root)
def obj(n,v,f,a,be=0,sm=True):
 d=b.data.meshes.new(n);d.from_pydata(v,[],f);d.update();o=b.data.objects.new(n,d);s.collection.objects.link(o);o.parent=P;d.materials.append(a)
 if sm:d.polygons.foreach_set('use_smooth',[True]*len(f))
 if be:
  mod=o.modifiers.new('Edge radii','BEVEL');mod.width=be;mod.segments=3;mod.limit_method='ANGLE';mod.angle_limit=.41;mod.harden_normals=True;o.modifiers.new('Normals','WEIGHTED_NORMAL')
 return o
def loft(n,rings,a,be=0,closed=True,caps=True):
 k=len(rings[0]);v=sum(rings,[]);l=len(rings);f=[]
 for i in range(l-1):
  for j in range(k if closed else k-1):
   q=i*k+j;t=i*k+(j+1)%k;f.append((q,t,t+k,q+k))
 if caps:f += [tuple(reversed(range(k))),tuple(range(len(v)-k,len(v)))]
 return obj(n,v,f,a,be)
def tube(n,pts,rad,a,cyc=False):
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=rad;d.bevel_resolution=2;d.use_fill_caps=True;sp=d.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,q in zip(sp.points,pts):p.co=(*q,1)
 sp.use_cyclic_u=cyc;o=b.data.objects.new(n,d);s.collection.objects.link(o);o.parent=P;d.materials.append(a);return o
def cyl(n,loc,r,w,a,axis='Y',N=48,be=.002):
 x,y,z=loc
 def point(t,h):
  u=r*cos(t);v=r*sin(t);return (x+u,y+h,z-v) if axis=='Y' else (x+u,y+v,z+h) if axis=='Z' else (x+h,y+u,z+v)
 return loft(n,[[point(i*2*pi/N,h) for i in range(N)] for h in [-w/2,w/2]],a,be)
def plate(n,pts,y,w,a,be=.006):
 return loft(n,[[(x,h,z) for x,z in pts] for h in [y-w/2,y+w/2]],a,be)
def smooth(rows,N=4):
 ret=[]
 for j in range(len(rows)-1):
  a,c,d,e=[rows[max(0,min(len(rows)-1,i))] for i in (j-1,j,j+1,j+2)]
  for i in range(N):
   t=i/N;ret.append([v+(w-u)*.5*t+(2*u-5*v+4*w-x)*.5*t*t+(-u+3*v-3*w+x)*.5*t**3 for u,v,w,x in zip(a,c,d,e)])
 return ret+[rows[-1]]
# Cross sections: longitudinal station, half breadth, keel, belt, crown
body=[(-1.32,.565,.22,.68,.79),(-1.04,.666,.2,.72,.855),(-.74,.792,.196,.758,.906),(-.22,.811,.226,.802,.96),(.32,.765,.316,.852,1.035),(.72,.67,.498,.904,1.095),(1.03,.553,.705,.935,1.12),(1.32,.462,.878,.97,1.103),(1.6,.37,.953,.996,1.07),(1.91,.24,1.0,1.019,1.043),(2,.18,1.017,1.025,1.034)]
def hull(row):
 x,w,belt0,h,t=row
 return [(x,k*w,z) for k,z in [(0,belt0),(.65,belt0),(.81,belt0+(h-belt0)*.15),(.965,h-(h-belt0)*.16),(1,h),(.96,h+.15*(t-h)),(.64,t-.008),(0,t),(-.64,t-.008),(-.96,h+.15*(t-h)),(-1,h),(-.965,h-(h-belt0)*.16),(-.81,belt0+(h-belt0)*.15),(-.65,belt0)]]
loft('Tapered aluminium safety cell',[hull(r) for r in smooth(body)],silver,.008)
loft('Belly pan',[hull(r) for r in [(-2.23,.55,.151,.24,.31),(-1.2,.615,.14,.24,.54),(-1,.74,.14,.26,.56),(-.5,.745,.14,.23,.54),(.2,.677,.15,.28,.58),(.65,.54,.19,.4,.65),(.975,.34,.245,.48,.7),(1.09,.215,.3,.44,.55)]],under,.025)
# Front shell and recessed duct
loft('Graphite nose',[hull(r) for r in smooth([(-2.4,.324,.418,.55,.567),(-2.36,.48,.381,.564,.589),(-2.23,.555,.31,.584,.639),(-1.98,.587,.24,.633,.716),(-1.63,.61,.24,.69,.79),(-1.27,.61,.258,.736,.845),(-1.08,.584,.37,.705,.84)])],dark,.012)
loft('Intake',[[ (x,-w,.194),(x,w,.194),(x,.34,.404),(x,-.34,.404)] for x,w in [(-2.293,.52),(-2.12,.495)]],black,.012)
for i in range(5):tube('Radiator',[(-2.302,-.46+i*.03,.23+i*.031),(-2.302,.46-i*.03,.23+i*.031)],.006,under)
loft('Chin splitter',[hull(r) for r in [(-2.394,.49,.159,.179,.187),(-2.28,.775,.144,.203,.221),(-2.05,.878,.14,.225,.26),(-1.99,.697,.144,.227,.26)]],under,.009)
for side in [-1,1]:
 def ring(x,w0,w1,bot,top):
  return [(x,side*y,z) for y,z in [(w0,bot),(w1,bot+.015),(w1,top-.04),(w1-.055,top),(w0,top-.015)]]
 loft('Cheek',[ring(*p) for p in [(-2.367,.30,.57,.413,.571),(-2.285,.39,.803,.205,.594),(-2.13,.431,.96,.182,.718),(-2.032,.449,.972,.18,.793)]],dark,.014)
 # fender arch with lower closed ends
 rr=[]
 for i in range(53):
  t=pi+.45-(pi+.92)*i/52;rr.append([(-1.58+R*cos(t),side*y,.41+R*sin(t)) for R,y in [(.449,.524),(.449,.992),(.469,1),(.503,.971),(.521,.862),(.508,.688),(.473,.524)]])
 loft('Rolled arch',rr,dark,.005)
 cyl('Arch liner',(-1.58,side*.59,.41),.397,.104,under,be=.006)
 loft('Rear of front pod',[ring(*p) for p in [(-1.153,.534,.966,.168,.61),(-1.069,.529,.932,.156,.736),(-.92,.55,.846,.163,.761),(-.81,.56,.807,.201,.735)]],dark,.011)
 # lamp strip on a swept stalk
 for rad,ma,off in [(.035,black,0),(.012,cyan,-.036)]:
  tube('Blade light',[(x+off,side*y,z) for x,y,z in [(-2.372,.361,.544),(-2.37,.505,.542),(-2.317,.699,.541),(-2.266,.817,.538)]],rad,ma)
 tube('Fender seam',[(-2.374,.328*side,.58),(-2.254,.455*side,.635),(-1.94,.543*side,.725),(-1.64,.563*side,.797),(-1.27,.535*side,.845)],.004,black)
 tube('Sill edge',[(-1.02,side*.79,.16),(-.62,side*.762,.16),(-.13,side*.733,.17),(.3,side*.654,.23),(.64,side*.526,.346)],.017,dark)
 tube('Side marker',[(-1.053,.935*side,.62),(-.927,.857*side,.624)],.009,steel)
# cockpit
P=group('02 | Lift and slide canopy',par=root)
roof=[(-1.436,.519,.78,.797),(-1.22,.568,.816,.879),(-.89,.604,.858,1.055),(-.51,.631,.889,1.258),(-.16,.642,.921,1.386),(.15,.624,.956,1.441),(.435,.594,1.002,1.448),(.7,.539,1.035,1.412),(1.01,.454,1.068,1.317),(1.365,.328,1.082,1.18),(1.77,.203,1.044,1.054)]
def dome(row,scale=1):
 x,w,z,h=row;return [(x,w*scale*cos(t),z+(h-z)*scale*sin(t)**.69) for t in [i*pi/36 for i in range(37)]]
rr=smooth(roof,7);loft('Panoramic glass',[dome(r) for r in rr],glass,.003)
for j in (0,-1):tube('Window seals',[dome(r)[j] for r in rr],.013,under)
for i in (5,43,50):tube('Canopy bow',dome(rr[i],1.005),.012,under)
for side in (-1,1):
 tube('Windscreen pillar',[dome(rr[i],1.004)[j if side==1 else -j-1] for i,j in [(6,0),(9,2),(13,4),(17,6),(21,8),(26,10),(31,12),(34,14),(35,18)]],.021,under)
loft('Roof spine',[dome(row,1.003)[11:26] for row in rr[30:]],under,0,False,False)
P=group('03 | Tail and undercarriage',par=root)
tube('Rear light surround',[(1.798,-.298,1.003),(1.982,-.19,1.018),(1.99,.19,1.018),(1.798,.298,1.003)],.022,under)
tube('Tail blade',[(1.798,-.321,1.003),(2.004,-.209,1.018),(2.004,.209,1.018),(1.798,.321,1.003)],.011,red)
for side in [-1,1]:
 tube('Body joint',[(x,side*y,z) for x,y,z in [(.92,.456,1.099),(.989,.53,.994),(.96,.587,.919),(.786,.621,.756),(.592,.642,.541),(.312,.64,.37)]],.004,under)
P=group('04 | Swingarm pivot',(.68,0,.395),root)
cyl('Drive pivot',(0,0,0),.119,.665,iron)
for side in (-1,1):
 y=side*.274
 plate('Pivot link',[(.12,.042),(.25,.142),(.42,.106),(.39,-.095),(.14,-.092)],side*.299,.095,silver,.018)
 plate('Upper wishbone',[(-.1,.009),(.045,.111),(.253,.171),(.462,.151),(.924,.079),(.934,.004),(.802,.032),(.354,.081),(.193,.049),(.13,-.017)],y,.11,silver,.018)
 plate('Lower wishbone',[(-.097,.023),(.137,-.01),(.324,-.054),(.665,-.056),(.871,-.018),(.927,.022),(.937,-.055),(.79,-.095),(.305,-.123),(.082,-.089),(-.08,-.028)],y,.11,silver,.018)
 for x,z,r in [(0,0,.102),(.9,.025,.082)]:
  cyl('Bearing housing',(x,y,z),r,.144,silver);cyl('Bearing',(x,side*.351,z),r*.69,.019,under);cyl('Lock nut',(x,side*.364,z),r*.42,.018,steel,N=8)
# wheels, axial profiles and pierced stamped discs
for label,x,y,z,R,W in [('FL',-1.58,-.83,.41,.41,.28),('FR',-1.58,.83,.41,.41,.28),('Rear',1.58,0,.42,.42,.38)]:
 P=group('Wheel | '+label,(x,y,z),root);H=W/2
 def turn(n,profile,ma,N=96):
  return loft(n,[[(r*cos(i*2*pi/N),h,r*sin(i*2*pi/N)) for i in range(N)] for r,h in profile],ma,0,True,False)
 q=[(.292,1),(.324,1),(.36,.964),(R-.019,.837),(R-.003,.672),(R,.51),(R,.421),(R-.007,.401),(R-.007,.37),(R,.35),(R,.128),(R-.008,.11),(R-.008,.078),(R,.058)]
 turn('Grooved road tire',[(r,h*H) for r,h in q]+[(r,-h*H) for r,h in reversed(q)]+[(.292,H)],rub)
 for sign in [-1,1]:
  h=sign*H
  turn('Steel hoop',[(r,h*scale) for r,scale in [(.294,.62),(.303,.95),(.302,1.024),(.29,1.026),(.278,.965),(.267,.67),(.294,.62)]],rim)
  turn('Bead',[(.316,h),(.318,h*1.008),(.321,h)],rub)
  for i in range(56):
   t=i*2*pi/56
   tube('Shoulder siping',[(r*cos(t+k),h*u,r*sin(t+k)) for r,u,k in [(R,.46,0),(R-.002,.665,.024),(R-.018,.835,.052),(R-.042,.94,.063)]],.002,black)
  cyl('Brake rotor',(0,h*.47,0),.263,.019,iron)
  v=[];f=[];n=14 if y else 16;step=2*pi/n
  for i in range(n):
   t=i*step;start=len(v)
   for j in range(32):
    u=2*pi*j/32;dr=.027*cos(u);dt=.027*sin(u);k=max(abs(cos(u)),abs(sin(u)));a=t+step*.5*sin(u)/k;r=.21+.065*cos(u)/k
    v.extend([((.21+dr)*cos(t)-dt*sin(t),h*scale,(.21+dr)*sin(t)+dt*cos(t)) for scale in [.72,.835]]+[(r*cos(a),h*.835,r*sin(a))])
   for j in range(32):
    p=start+j*3;q=start+((j+1)%32)*3;f.extend([(p,p+1,q+1,q),(p+1,p+2,q+2,q+1)])
  obj('Perforated stamped wheel',v,f,steel if y else iron,0,False)
  turn('Dish',[(r,h*scale) for r,scale in [(.15,.835),(.132,.93),(.102,.975),(.076,.868)]],steel)
  cyl('Hub',(0,h*.826,0),.087,.035,iron);cyl('Centre cap',(0,h*.979,0),.051,.024,under)
  for i in range(8):
   t=i*pi/4;cyl('Lug',(.111*cos(t),h,.111*sin(t)),.012,.014,rim,N=6)
# Recalculate connected surface normals, bake tubes and consolidate per module and material
b.ops.object.select_all(action='DESELECT')
for o in list(s.objects):
 if o.type=='CURVE':o.select_set(True);b.context.view_layer.objects.active=o
b.ops.object.convert(target='MESH');b.ops.object.select_all(action='DESELECT')
for o in s.objects:
 if o.type=='MESH':o.select_set(True);b.context.view_layer.objects.active=o
b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');b.ops.object.select_all(action='DESELECT')
for p in root.children:
 for a in list(b.data.materials):
  items=[o for o in p.children if o.type=='MESH' and o.active_material==a and not o.modifiers]
  if len(items)>1:
   for o in items:o.select_set(True)
   b.context.view_layer.objects.active=items[0];b.ops.object.join();items[0].name=p.name+' | '+a.name;b.ops.object.select_all(action='DESELECT')
b.ops.object.select_all(action='SELECT');b.ops.export_scene.gltf(filepath=out+'/Interceptor.glb',export_format='GLB',use_selection=True,export_apply=True);b.ops.object.select_all(action='DESELECT')
P=group('STUDIO | excluded from GLB');obj('Cyclorama',[(-100,-100,-.002),(100,-100,-.002),(100,100,-.002),(-100,100,-.002)],[(0,1,2,3)],floor,0,False)
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,w,h,power in [((-3,-4,5),5,2,440),((1,3,4),5,1.8,580),((3,-2,3),3,1,240),((-4,2,2),3,2,180)]:
 d=b.data.lights.new('Softbox','AREA');d.shape='RECTANGLE';d.size=w;d.size_y=h;d.energy=power;o=b.data.objects.new('Softbox',d);s.collection.objects.link(o);o.parent=P;o.location=pos;aim(o,(0,0,.6))
for name,pos,target,lens in [('Rear',(5,-5,2.35),(-.08,0,.65),54),('Profile',(-.2,-10,.725),(-.2,0,.725),0),('Front',(-5.8,-4.9,2.05),(-.69,0,.66),57)]:
 d=b.data.cameras.new(name);o=b.data.objects.new(name,d);s.collection.objects.link(o);o.parent=P;o.location=pos;aim(o,target);s.camera=o
 if lens:d.lens=lens
 else:d.type='ORTHO';d.ortho_scale=5.05
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False;area.spaces.active.shading.color_type='MATERIAL'
s.render.filepath='//Front.png';s.render.use_persistent_data=False;b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=out+'/Interceptor.blend')
for name in ['Front','Profile','Rear']:
 s.camera=b.data.objects[name];s.render.filepath=out+'/'+name+'.png';b.ops.render.render(write_still=True)
