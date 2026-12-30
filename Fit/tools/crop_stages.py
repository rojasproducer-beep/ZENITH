import json,os
from PIL import Image
import numpy as np
R='C:/Users/TYG3R/Pictures/GAME TWO CRACKDOWN LIKE GAME/IMAGES REF/'
V={'urban_interceptor':'Gemini_Generated_Image_f16b196369a661d5.jpeg','european_coupe':'Gemini_Generated_Image_f16b196369a661d5 (1).jpeg',
   'offroad_suv':'Gemini_Generated_Image_f16b196369a661d5 (2).jpeg','sports_car':'Gemini_Generated_Image_f16b196369a661d5 (3).jpeg'}
out={}
for v,f in V.items():
    im=Image.open(R+f).convert('RGB');W,H=im.size;a=np.asarray(im).astype(int)
    bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),axis=0)
    mask=(np.abs(a-bg).sum(2)>90)
    mask[int(H*0.80):]=False   # drop caption text row
    cols=np.where(mask.sum(0)>2)[0]
    # split into 3 clusters by largest column gaps
    segs=[]
    for k in range(3):
        lo,hi=k*W//3,(k+1)*W//3;cc=cols[(cols>=lo)&(cols<hi)];segs.append((cc[0],cc[-1]))
    os.makedirs(f'Fit/stages/{v}',exist_ok=True);out[v]={'source':f,'size':[W,H],'stages':{}}
    for s,(x0,x1) in zip(('stage0','stage5','stage10'),segs):
        rr=mask[:,x0:x1+1].sum(1)>25;best=(0,0,0);st=None
        for y in range(len(rr)+1):
            on=y<len(rr) and rr[y]
            if on and st is None:st=y
            if not on and st is not None:
                if y-st>best[0]:best=(y-st,st,y-1)
                st=None
        y0,y1=best[1],best[2]
        cc=np.where(mask[y0:y1+1].sum(0)>10)[0];cc=cc[(cc>=x0)&(cc<=x1)];x0,x1=cc[0],cc[-1]
        pad=12;box=tuple(int(t) for t in (max(0,x0-pad),max(0,y0-pad),min(W,x1+pad),min(H,y1+pad)))
        c=im.crop(box);c.save(f'Fit/stages/{v}/{s}.png')
        edge=mask[box[1]:box[3],box[0]:box[2]];ncols=edge.shape[1]
        out[v]['stages'][s]=dict(box=box,w=c.width,h=c.height,aspect=round(c.width/c.height,3),
          edge_bleed=bool(edge[:,:3].any() or edge[:,-3:].any()))
json.dump(out,open('Fit/evidence/STAGE-CROPS-VERIFY.json','w'),indent=1)
for v in out:print(v,{k:(d['w'],d['h'],d['aspect'],d['edge_bleed']) for k,d in out[v]['stages'].items()})
# contact sheet
ims=[Image.open(f'Fit/stages/{v}/{s}.png') for v in out for s in('stage0','stage5','stage10')]
cw,ch=520,260;S=Image.new('RGB',(cw*3,ch*4),(20,20,20))
for k,i in enumerate(ims):
    i.thumbnail((cw-10,ch-10));S.paste(i,((k%3)*cw+5,(k//3)*ch+5))
S.save('Fit/evidence/STAGE-CROPS-SHEET.png')
