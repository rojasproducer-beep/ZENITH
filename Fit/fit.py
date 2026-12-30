import os,sys
base=os.path.dirname(os.path.abspath(__file__))
version=sys.argv[-1]; V=int(version[-1]); out=base+'/'+version;os.makedirs(out,exist_ok=True)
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
smoke=mat('Laminated grey',(.078,.073,.072),.23,.28);trim=mat('Seal',(.009,.009,.01),.18,.35)
shell('Rocker',[(59,299,91,311,315,318),(111,268,109,308,323,327),(244,257,120,308,324,327),(382,235,118,302,320,324),(540,212,96,280,309,316),(617,205,62,266,304,309),(643,220,48,262,282,290)],under)
cell=[(181,182,94,213,280,308),(250,179,118,215,296,318),(309,176,133,218,280,314),(382,168,130,210,280,308),(467,153,123,200,260,287),(528,137,118,191,231,265),(570,132,111,185,220,248),(610,135,99,181,209,237),(640,138,86,177,200,228),(665,141,74,174,192,205),(699,143,63,171,181,190),(743,148,51,167,175,183),(778,154,37,163,166,173),(790,157,24,160,162,164)]
shell('Shoulder and undercut',cell,silver,.65)
# sculpted wedge
shell('Nose',[(52,247,69,252,256,258),(56,242,80,254,263,266),(71,231,91,256,278,288),(93,218,103,256,280,289),(132,201,106,251,274,294),(173,188,110,237,270,292),(213,180,107,224,270,298),(251,181,103,227,268,294)],dark,.9)
shell('Lower splitter',[(53,305,96,308,309,310),(62,302,124,309,313,315),(99,298,143,310,316,319),(121,291,131,311,319,321)],under,.8)
for side in [-1,1]:
 def path(n,pts,r,a):return line(n,[(x,y*side,z) for x,y,z in pts],r,a)
 def panel(n,rows,a,rad=1):return skin(n,[[(x,y*side,z) for y,z in pairs] for x,pairs in rows],a,rad)
 # variable fender crown, wrapping tightly around tire
 rs=[]
 for x,t,w,j,bot in smooth([(58,244,102,249,256),(76,229,133,246,272),(98,216,153,243,307),(119,207,162,238,300),(145,199,167,228,230),(183,193,169,214,212),(220,193,168,216,218),(251,197,165,232,245),(279,201,159,235,319),(307,208,149,231,275),(320,215,145,232,253),(322,222,143,231,240)],5):
  d=x-191;low=289-sqrt(max(0,76**2-d*d)) if abs(d)<=76 else bot
  if 94<x<115 or 267<x<278:low=320
  low=max(t+6,low);edge=min(low-1,t+min(30,(low-t)*.73));inn=min(108,w-21)
  rs.append((x,[(inn,t+8),(w-(w-inn)*.62,t+1),(w-(w-inn)*.4,t),(w-6,t+(edge-t)*.42),(w,edge),(w-1,low),(w-9,low),(w-11,edge),(inn,t+15)]))
 panel('Front clamshell',rs,dark,.75)
 # lip
 path('Wheel well',[(191+76*cos(t),min(166,168-max(0,191+76*cos(t)-220)*.14),289-76*sin(t)) for t in [i*m.pi/64 for i in range(65)]],1.8,trim)
 panel('Intake cheek',[(62,[(72,254),(106,251),(106,257),(77,267)]),(80,[(75,259),(136,247),(136,302),(89,306)]),(98,[(74,246),(153,242),(152,314),(91,307)]),(111,[(76,244),(158,239),(158,316),(100,314)])],dark,1.5)
 path('Lamp surround',[(53,68,251),(58,99,250),(71,126,248),(90,149,246),(106,158,245)],4.1,trim)
 path('Running light',[(51,70,251),(55,99,250),(68,126,248),(87,149,246),(104,158,245)],1.63,cyan)
 path('Upper light',[(67,120,244),(78,135,242),(95,151,241),(101,154,241)],1,cyan)
 path('Side repeater',[(284,159,233),(312,148,229)],1.65,trim);path('Marker',[(286,160,233),(312,149,229)],.65,rim)
 path('Tail optic',[(723,59,172),(764,46,167),(786,33,163),(790,0,163)],2,red)
 path('Lower rocker',[(262,121,324),(348,122,319),(454,112,310),(540,93,298)],1.6,dark)
# upper greenhouse
P=group('02 | Canopy',par=root)
roof=[(144,199,73,202),(202,179,92,196),(260,149,99,191),(322,123,101,185),(375,108,99,180),(427,101,96,175),(478,101,91,169),(517,104,87,149),(552,109,82,134),(590,116,74,134),(651,128,60,139),(701,140,49,144),(736,147,41,149)]
rs=smooth(roof,6)
def arc(row,u):
 x,t,w,h=row;return (x,w*sin(u),t+(h-t)*(1-cos(u)**2)**2.3)
rings=[[arc(r,j*pi/60) for j in range(30,-31,-1)] for r in rs];skin('Glazing',rings,smoke,.55)
for side in [-1,1]:
 path('Canopy gasket',[(x,w,h) for x,t,w,h in rs],2.6,trim)
 path('A pillar',[arc(rs[i],u) for i,u in [(14,1.57),(17,1.18),(20,1.02),(23,.90),(25,.66),(26,.36),(26,0)]],3.2,trim)
 path('Tail seam',[(532,75,107),(551,84,134),(566,102,163),(575,111,186),(564,108,204),(534,112,234),(489,102,278)],.65,under)
loft('Roof shell',[[pt(*arc(r,j*pi/60)) for j in range(17,-18,-1)] for r in rs[25:]],dark,0,False,False)
P=group('04 | Swingarm pivot',pt(548,0,280),root)
for side in (-1,1):
 def arm(n,arr,w,a):plate(n,[((x-548)/S,(280-z)/S) for x,z in arr],side*.284,w,a,.018)
 arm('Forged upper',[(545,281),(562,263),(592,251),(636,244),(665,245),(732,261),(741,273),(721,275),(657,264),(611,264),(587,279)],.12,silver)
 arm('Forged lower',[(545,279),(608,280),(646,285),(721,282),(739,276),(738,290),(654,303),(623,302),(569,293)],.12,silver)
 arm('Heel',[(577,262),(654,256),(640,270),(646,288),(575,288)],.108,silver)
 arm('Inset',[(557,279),(568,267),(596,264),(601,275),(596,282)],.131,steel)
 for r,w,a in [(.086,.134,silver),(.064,.144,iron),(.039,.15,under),(.02,.157,steel)]:cyl('Axle',((723-548)/S,side*.284,6/S),r,w,a)
exec(src[src.index('# wheels,'):src.index('# Recalculate')].replace('-1.58,-.83,.41,.41,.28','X(191),-.809,Z(289),.397,.282').replace('-1.58,.83,.41,.41,.28','X(191),.809,Z(289),.397,.282').replace('1.58,0,.42,.42,.38','X(723),0,Z(274),.432,.38').replace('dr=.027','dr=.020').replace('dt=.027','dt=.020'))
for p in root.children:
 if p.name.startswith('Wheel'):
  for o in p.children:
   if o.name.startswith(('Grooved','Shoulder')):o.scale.x=o.scale.z=1.02 if 'Rear' in p.name else .97
exec(src[src.index('# Recalculate'):src.index("s.render.filepath='//Front.png'")].replace('(-5.8,-4.9,2.05)','(-8.9,-7.35,1.95)').replace('(-.69,0,.66),57','(-.34,0,.67),94').replace('(-.2,-10,.725)','(0,-10,.725)').replace('(-.2,0,.725)','(0,0,.725)').replace('5.05','5.03'))
s.render.resolution_x=1280;s.render.resolution_y=720;s.cycles.samples=5;b.context.preferences.filepaths.save_version=0;s.render.filepath='//Front.png';b.ops.wm.save_as_mainfile(filepath=out+'/Interceptor.blend')
for name in ['Profile','Front','Rear']:
 s.camera=b.data.objects[name];s.render.filepath=out+'/'+name+'.png';b.ops.render.render(write_still=True)
