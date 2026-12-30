import json,math
from PIL import Image,ImageDraw,ImageFont
# ORIGINAL concept "Meridian Basin": a drowned crater city, 3 vertical tiers + 4 districts. Units km. Schematic only.
D=[ # name, x, y, r_km, tier_range_m(min,max height), colour, hook
("Hollow Docks",-2.2,1.6,1.1,(0,60),(230,170,40),"Tidal district: floods/drains every ~20 min, opens sunken routes and closes street routes"),
("Spire Ring",0.0,-0.2,1.3,(0,420),(70,170,230),"Tallest towers in a ring around an open central shaft you can fall/glide down 300 m"),
("Shear Slabs",2.4,-1.8,1.2,(40,260),(220,70,60),"City split along a fault: floating slab blocks drift on rails, platforming gaps change"),
("Ember Foundry",2.1,1.9,1.1,(0,150),(240,120,40),"Heat-vent updrafts launch the player; foundry cranes act as swinging grapple lanes"),
("Cradle Reach",-0.4,-3.0,0.9,(0,200),(120,220,150),"Terraced hillside favela, built so every roof is a path to the next"),
]
BR=[("Hollow Docks","Spire Ring","sea-level causeway"),("Spire Ring","Shear Slabs","elevated expressway"),("Spire Ring","Ember Foundry","rail viaduct"),
    ("Spire Ring","Cradle Reach","cable-car spans"),("Shear Slabs","Ember Foundry","collapsed highway (jump gap)"),("Hollow Docks","Ember Foundry","coastal ring road")]
json.dump(dict(name="Meridian Basin (concept)",units="km",districts=[dict(name=n,x=x,y=y,radius_km=r,height_m=list(h),hook=k) for n,x,y,r,h,c,k in D],
 links=[dict(a=a,b=b,type=t) for a,b,t in BR],
 notes="Original layout informed by reference structure only (archipelago + bridges + tall centre + colour-coded districts). Not a copy of Pacific City."),
 open("design/world_concept_v01.json","w"),indent=1)
S=1000;im=Image.new("RGB",(S,S),(12,24,40));d=ImageDraw.Draw(im)
def P(x,y):return (S/2+x*100,S/2+y*100)
for a,b,t in BR:
    A=[q for q in D if q[0]==a][0];B=[q for q in D if q[0]==b][0];d.line([P(A[1],A[2]),P(B[1],B[2])],fill=(200,200,210),width=5)
for n,x,y,r,h,c,k in D:
    cx,cy=P(x,y);R=r*100;d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=tuple(int(v*.55) for v in c),outline=c,width=4)
    d.text((cx-len(n)*3,cy-6),n,fill=(255,255,255));d.text((cx-30,cy+8),f"{h[0]}-{h[1]} m",fill=(230,230,230))
d.text((20,20),"MERIDIAN BASIN - concept v01 (schematic, ~9 km across)",fill=(255,255,255))
im.save("design/world_concept_v01.png");print("ok")
