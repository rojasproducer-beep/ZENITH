import os,sys
base=os.path.dirname(os.path.abspath(__file__))
version=sys.argv[-1]; out=base+'/'+version;os.makedirs(out,exist_ok=True)
src=open(base+'/../build.py').read();exec(src[:src.index('# Cross sections')]);out=base+'/'+version
S=169.;X=lambda x:(x-424)/S;Z=lambda z:(355-z)/S
def pt(x,y,z):return X(x),y/S,Z(z)
def line(n,pts,r,a):return tube(n,[pt(*p) for p in pts],r/S,a)
def skin(n,rs,a,be=0):return loft(n,[[pt(*p) for p in row] for row in rs],a,be/S)
def shell(n,rows,a,be=1):
 rs=[]
 for x,t,w,h,k,d in smooth(rows,5):
  side=[(x,w*.56,d),(x,w*.78,d-(d-k)*.19),(x,w*.96,k),(x,w,h),(x,w*.86,h-(h-t)*.47),(x,w*.61,t+(h-t)*.13),(x,0,t)]
  rs.append(side+[(x,-y,z) for x,y,z in side[-2::-1]])
 return skin(n,rs,a,be)
smoke=mat('Laminated grey',(.029,.035,.042),.09,.32);trim=mat('Seal',(.009,.009,.01),.18,.35)
shell('Rocker',[(91,303,63,306,308,311),(133,273,99,308,323,327),(244,257,120,308,324,327),(382,235,118,302,320,324),(540,212,52,280,309,316),(617,205,32,266,304,309),(641,221,29,262,282,290)],under)
cell=[(181,193,94,213,280,308),(250,186,118,215,296,318),(309,176,133,218,306,318),(382,168,130,210,295,311),(467,153,123,200,260,287),(528,137,118,191,231,265),(570,132,111,185,220,248),(610,135,99,181,209,237),(640,138,86,177,200,228),(665,141,74,174,192,205),(699,143,63,171,181,190),(743,148,51,167,175,183),(778,154,37,163,166,173),(790,157,24,160,162,164)]
shell('Shoulder and undercut',cell,silver,.65)
# sculpted wedge
shell('Nose',[(52,247,69,252,256,258),(56,242,80,254,263,266),(71,231,91,254,271,280),(93,218,103,253,275,281),(132,205,96,251,274,294),(173,192,91,237,270,292),(213,188,90,224,270,298),(251,190,85,227,268,294)],dark,.9)
shell('Lower splitter',[(60,307,88,309,311,314),(70,306,113,310,316,320),(101,304,149,311,320,325),(125,292,137,313,323,329)],under,.84)
shell('Intake throat',[(74,281,72,286,309,313),(88,274,89,286,309,315),(114,270,103,288,311,319)],black,.46)
for side in [-1,1]:
 def path(n,pts,r,a):return line(n,[(x,y*side,z) for x,y,z in pts],r,a)
 def panel(n,rows,a,rad=1):return skin(n,[[(x,y*side,z) for y,z in pairs] for x,pairs in rows],a,rad)
 # variable fender crown, wrapping tightly around tire
 rs=[]
 for x,t,w,j,bot in smooth([(58,244,100,249,256),(76,229,130,246,272),(98,216,150,243,307),(119,207,160,238,300),(145,199,165,228,230),(183,193,167,214,212),(220,193,166,216,218),(251,197,163,232,245),(279,201,157,235,319),(307,208,147,231,275),(320,215,143,232,253),(322,222,141,231,240)],7):
  d=x-191;low=289-sqrt(max(0,76**2-d*d)) if abs(d)<=76 else bot
  if 94<x<115 or 267<x<278:low=319
  if 115<=x<=267:low=289-sqrt(max(0,76**2-d*d))
  low=max(t+6,low);edge=min(low-1,t+min(28,(low-t)*.69));inn=min(68,w-24)
  rs.append((x,[(inn,t+7),(w-(w-inn)*.58,t+1),(w-(w-inn)*.35,t),(w-5,t+(edge-t)*.38),(w,edge),(w-.6,low),(w-12,low),(w-13,edge),(inn,t+25)]))
 panel('Front clamshell',rs,dark,.95)
 # lip
 path('Wheel well',[(191+76*cos(t),min(163,165-max(0,191+76*cos(t)-220)*.14),289-76*sin(t)) for t in [i*m.pi/64 for i in range(65)]],1.8,trim)
 panel('Intake cheek',[(62,[(72,254),(106,251),(106,260),(77,267)]),(80,[(75,259),(136,247),(136,302),(89,306)]),(98,[(74,246),(153,242),(152,314),(91,307)]),(111,[(76,244),(158,239),(158,316),(100,314)])],dark,1.5)
 path('Lamp surround',[(52,68,251),(57,99,250),(70,126,248),(89,149,246),(106,159,245)],3.7,trim)
 path('Running light',[(51,69,251),(56,99,250),(69,126,248),(88,149,246),(105,159,245)],1.82,cyan)
 path('Upper light',[(66,119,244),(78,135,242),(95,151,241),(102,155,241)],1.04,cyan)
 path('Lamp strip blend',[(57,99,250),(70,126,248),(88,149,246)],.92,cyan)
 path('Side repeater',[(284,159,233),(312,148,229)],1.65,trim);path('Marker',[(286,160,233),(312,149,229)],.65,rim)
 path('Tail optic',[(723,59,170),(764,46,165),(786,33,161),(790,0,161)],2.15,red)
 path('Ducktail strip',[(731,48,165),(766,37,161),(788,24,159),(790,0,159)],1.05,red)
 if False:path('Lower rocker',[(262,121,324),(348,122,319),(454,112,310),(540,93,298)],1.6,dark)
# air dam and worn alloys (silver flank kept clean/satin)
for a,strength,scale,detail in [(silver,.05,185,3),(dark,.08,140,4),(steel,.24,95,5),(rim,.19,90,5),(under,.12,88,5)]:
 tree=a.node_tree;nodes=tree.nodes;link=tree.links.new;bs=nodes.get('Principled BSDF');col=tuple(bs.inputs[0].default_value)
 tex=nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=detail
 coord=nodes.new('ShaderNodeTexCoord');link(coord.outputs['Object'],tex.inputs['Vector'])
 ramp=nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.34;ramp.color_ramp.elements[1].position=.69
 ramp.color_ramp.elements[0].color=tuple(v*(1-strength) for v in col[:3])+(1,);ramp.color_ramp.elements[1].color=col
 link(tex.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs[0]);bs.inputs['Roughness'].default_value=.37 if a==silver else .42
for nm,c,r in [('Seat',(.016,.015,.014),.58)]:
 leather=mat(nm,c,0,r)
 for x,y,z,sc in [(456,0,148,(.078,.238,.28)),(480,0,138,(.062,.128,.127)),(431,28,154,(.065,.084,.168)),(431,-28,154,(.065,.084,.168)),(339,0,181,(.18,.37,.072))]:
  b.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=pt(x,y,z));o=b.context.object;o.name=nm;o.parent=P;o.scale=sc;o.data.materials.append(leather)
bs=smoke.node_tree.nodes['Principled BSDF'];bs.inputs['Transmission Weight'].default_value=.74;bs.inputs['IOR'].default_value=1.36;bs.inputs[0].default_value=(.22,.23,.235,1);bs.inputs['Metallic'].default_value=0;bs.inputs['Roughness'].default_value=.14
for side in [-1,1]:
 path('Window base',[(278,99,192),(346,101,185),(446,95,175),(478,91,170)],3.5,trim)
 path('Service cover',[(568,85,141),(588,79,141),(596,80,152),(575,88,152),(568,85,141)],.53,iron)
 for r,w,a in [(.094,.016,iron),(.074,.022,steel),(.059,.027,under),(.044,.032,iron)]:cyl('Hub rings',pt(191,side*162,288),r,w,a)
 for i in range(10):
  t=i*pi/5;cyl('Hub screws',pt(191+14*cos(t),side*164,288+14*sin(t)),.008,.016,black,N=8)
# Lower panel road film and local abrasion, object-space coordinates
for a,bump_s in ((silver,.06),(steel,.11),(rim,.1),(dark,.08),(under,.09)):
 tree=a.node_tree;nodes=tree.nodes;wire=tree.links.new;bs=nodes.get('Principled BSDF');previous=bs.inputs[0].links[0].from_socket
 def node(name):return nodes.new('ShaderNode'+name)
 co=node('TexCoord');sep=node('SeparateXYZ');wire(co.outputs['Object'],sep.inputs[0]);dirt=node('TexNoise');wire(co.outputs['Object'],dirt.inputs[0]);dirt.inputs['Scale'].default_value=10;dirt.inputs['Detail'].default_value=5;dirt.inputs['Roughness'].default_value=.63
 factor=node('MapRange');wire(sep.outputs['Z'],factor.inputs[0]);factor.inputs[1].default_value=.21;factor.inputs[2].default_value=1.05;factor.inputs[3].default_value=.9;factor.inputs[4].default_value=.12
 ra=node('ValToRGB');wire(dirt.outputs[0],ra.inputs[0]);r=ra.color_ramp;r.elements[0].position=.42;r.elements[0].color=(.055,.043,.034,1);r.elements[1].position=.68;r.elements[1].color=(1,1,1,1)
 mul=node('MixRGB');mul.blend_type='MULTIPLY';wire(factor.outputs[0],mul.inputs[0]);wire(previous,mul.inputs[1]);wire(ra.outputs[0],mul.inputs[2]);wire(mul.outputs[0],bs.inputs[0]);bump=node('Bump');bump.inputs['Strength'].default_value=bump_s;bump.inputs['Distance'].default_value=.0008;wire(dirt.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],bs.inputs['Normal'])
for side in [-1,1]:
 path('DRL blade',[(52,70,250),(56,99,250),(68,126,248),(87,150,246),(102,159,245)],1.6,cyan)
 for rad,dep in [(46,162),(49,161),(33,159),(24,160)]:
  path('Pressed bead',[(191+rad*cos(t),dep,288+rad*sin(t)) for t in [i*pi/45 for i in range(91)]],1.15,steel)
 path('Hood crease',[(57,72,245),(96,88,220),(136,87,203),(181,78,191),(221,77,186)],.65,trim)
# Cockpit recess
shell('Instrument binnacle',[(237,191,69,193,195,197),(315,173,83,184,191,195),(386,166,87,177,189,193),(469,156,76,165,173,175),(505,144,69,153,159,163)],trim,.5)
for side in (-1,1):
 path('Wheel return',[(192+69*cos(t),151,289-69*sin(t)) for t in [pi*i/80 for i in range(81)]],5,trim)
 path('Panel reveal',[(320,136,221),(360,135,217),(392,131,213)],.45,steel)
 for i in range(8):path('Serial',[(335+i*5,134-i*.4,229-i*.6),(338+i*5,134-i*.4,229-i*.6)],.57,iron)
 path('Bumper blade',[(53,68,250),(55,101,249),(69,127,247),(87,150,245),(100,159,243)],1.22,cyan)
# upper greenhouse
P=group('02 | Canopy',par=root)
roof=[(141,201,55,170),(202,177,80,159),(260,149,99,154),(322,112,101,150),(375,96,99,145),(427,92,96,145),(478,92,91,141),(517,95,87,132),(552,99,82,124),(590,106,74,122),(651,128,60,131),(701,140,49,142),(736,147,41,149)]
rs=smooth(roof,6)
def arc(row,u):
 x,t,w,h=row;return (x,w*sin(u),t+(h-t)*(1-cos(u)**2)**1.39)
rings=[[arc(r,j*pi/60) for j in range(30,-31,-1)] for r in rs];skin('Glazing',rings,smoke,.55)
shell('Intake throat',[(74,281,72,286,309,313),(88,274,89,286,309,315),(114,270,103,288,311,319)],black,.46)
for side in [-1,1]:
 path('Canopy gasket',[(x,w,h) for x,t,w,h in rs],2.02,trim)
 path('A pillar',[arc(rs[i],u) for i,u in [(14,1.57),(16,1.22),(19,1.08),(21,.95),(23,.8),(25,.6),(26,.4),(26,0)]],3.1,trim)
 # Surface-tracked seam below
 if False:path('Tail seam',[(532,75,107),(551,84,134),(566,102,163),(575,111,186),(564,108,204),(534,112,234),(489,102,278)],.65,under)
 path('Door shutline',[(535,72,121),(551,82,134),(565,98,158),(575,111.2,184),(570,111,197),(556,113.5,214),(544,114,227),(527,111.5,243),(489,101,271)],.55,under)
 path('Canopy reveal',[(535,70,116),(551,80,131),(565,96,155),(574,108.5,181),(569,108.2,194),(555,111,212),(543,111.2,224),(525,108.5,240),(489,98,268)],.42,trim)
loft('Roof shell' ,[[pt(*arc((r[0],r[1]-.8,r[2]+.22,r[3]-.5),j*pi/60)) for j in range(14,-15,-1)] for r in rs[26:]],dark,0,False,False)
P=group('04 | Swingarm pivot',pt(548,0,280),root)
for side in (-1,1):
 def arm(n,arr,w,a):plate(n,[((x-548)/S,(280-z)/S) for x,z in arr],side*.311,w,a,.018)
 arm('Forged upper',[(544,281),(560,262),(590,251),(634,244),(664,245),(731,264),(741,275),(724,274),(661,263),(613,264),(586,279)],.11,silver)
 arm('Forged lower',[(545,279),(607,277),(646,284),(721,281),(739,280),(737,292),(654,301),(623,300),(569,292)],.105,silver)
 arm('Heel',[(546,280),(567,263),(652,257),(641,270),(646,287),(576,287)],.122,silver)
 arm('Inset',[(557,279),(568,267),(596,264),(601,274),(596,281)],.136,steel)
 cyl('Pivot boss',((550-548)/S,side*.311,(280-276)/S),.05,.07,steel)
 cyl('Pivot boss core',((550-548)/S,side*.311,(280-276)/S),.03,.076,under)
 cyl('Axle connection',((723-548)/S,0,1/S),.068,.67,under)
 for r,w,a in [(.086,.144,silver),(.064,.151,iron),(.039,.155,under),(.02,.16,steel)]:cyl('Axle',((723-548)/S,side*.311,1/S),r,w,a)
exec(src[src.index('# wheels,'):src.index('# Recalculate')].replace('-1.58,-.83,.41,.41,.28','X(191),-.809,Z(288),.397,.282').replace('-1.58,.83,.41,.41,.28','X(191),.809,Z(288),.397,.282').replace('1.58,0,.42,.42,.38','X(723),0,Z(279),.432,.38') .replace('steel if y else iron','iron if y else under').replace('dr=.027','dr=.020').replace('dt=.027','dt=.020'))
for p in root.children:
 if p.name.startswith('Wheel'):
  for o in p.children:
   if o.name.startswith(('Grooved','Shoulder')):o.scale.x=o.scale.z=1.02 if 'Rear' in p.name else .986
exec(src[src.index('# Recalculate'):src.index("s.render.filepath='//Front.png'")].replace('(-5.8,-4.9,2.05)','(-14.7,-11.65,2.51)').replace('(-.69,0,.66),57','(-.52,0,.59),163').replace('(-.2,-10,.725)','(0,-10,.725)').replace('(-.2,0,.725)','(0,0,.725)').replace('5.05','5.03'))
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.89,.89,.89,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.81
for o in s.objects:
 if o.type=='LIGHT':o.data.energy*=.61
b.data.objects['Profile'].location.z=.684
for ob in s.objects:
 if ob.type=='LIGHT':ob.data.size_y*=1.8
b.data.objects['Cyclorama'].scale=(15,15,1)
s.render.resolution_x=1600;s.render.resolution_y=900;s.cycles.samples=18;b.context.preferences.filepaths.save_version=0;s.render.filepath='//Front.png';s.render.film_transparent=False;b.ops.wm.save_as_mainfile(filepath=out+'/Interceptor.blend')
# V26 ground-line fix: front wheels +18mm (up), rear -6mm (down)
import math as _m
for o in root.children:
 if o.name.startswith('Wheel | FL') or o.name.startswith('Wheel | FR'): o.location.z-=.012
 if o.name.startswith('Wheel | Rear'): o.location.z+=.006
for name in ['Profile','Front','Rear']:
 s.camera=b.data.objects[name];s.render.filepath=out+'/'+name+'.png';b.ops.render.render(write_still=True)
