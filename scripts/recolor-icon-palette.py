# Recolour of Sofia Montjoy's icon (images/icon.png, left untouched) to the docs/site palette.
# usage: python3 scripts/recolor-icon-palette.py out.png   (needs numpy + Pillow)
# Wing/antenna pixels (the connected blue-grey region, holes filled) are copied through unchanged.
import numpy as np,colorsys,sys
from PIL import Image
SRC='images/icon.png'
def hsl(hh,ss,ll):
    r,g,b=colorsys.hls_to_rgb(hh/360,ll,ss); return np.array([r,g,b])
def tohsl(rgb):
    r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]; mx=rgb.max(2);mn=rgb.min(2);d=mx-mn
    nz=d>1e-6; sd=np.where(nz,d,1)
    h=np.zeros_like(mx)
    h=np.where(nz&(mx==r),((g-b)/sd)%6,h);h=np.where(nz&(mx==g),(b-r)/sd+2,h);h=np.where(nz&(mx==b),(r-g)/sd+4,h);h*=60
    l=(mx+mn)/2; s=np.where(d==0,0,d/(1-abs(2*l-1)+1e-9)); return h,s,l
def hls_vec(h,s,l):
    c=(1-abs(2*l-1))*s; hp=(h%360)/60; x=c*(1-abs(hp%2-1)); z=np.zeros_like(c)
    conds=[(0<=hp)&(hp<1),(1<=hp)&(hp<2),(2<=hp)&(hp<3),(3<=hp)&(hp<4),(4<=hp)&(hp<5),(5<=hp)]
    rs=[c,x,z,z,x,c];gs=[x,c,c,x,z,z];bs=[z,z,x,c,c,x]
    r=np.select(conds,rs);g=np.select(conds,gs);b=np.select(conds,bs); m=l-c/2
    return np.stack([r+m,g+m,b+m],-1)
# site palette (docs/site/style.css, --base-h:21)
H=21
# ring/vine/leaf use the site's --link teal (hsl(192,34%,36%)); fill is --dot
PAL={'dot':(H,.50,.76),'text_brown':(H,.32,.28),'accent':(H+171,.34,.36)}
def run(out,pal=PAL):
    im=np.array(Image.open(SRC).convert('RGBA')); a=im[...,3]; rgb=im[...,:3]/255.
    h,s,l=tohsl(rgb)
    warm=(s>0.12)&(h<75)&(a>0)
    t=np.clip((l-0.42)/(0.62-0.42),0,1)
    br=pal['text_brown']; oc=pal['dot']; ac=pal['accent']
    # ochre/brown ramp: hue/sat from target, lightness follows source shading
    Lb=br[2]+(l-0.40)*0.9; Lo=oc[2]+(l-0.64)*0.9
    Lr=(1-t)*Lb+t*Lo; Hr=H; Sr=(1-t)*br[1]+t*oc[1]
    ramp=hls_vec(np.full_like(l,Hr),Sr,np.clip(Lr,0,1))
    Lg=np.clip(ac[2]+(l-0.54)*0.9,0,1)
    green=hls_vec(np.full_like(l,ac[0]),np.full_like(l,ac[1]),Lg)
    u=np.clip((h-40)/(55-40),0,1)[...,None]
    new=(1-u)*ramp+u*green
    # soft edge to untouched wing pixels
    w=np.clip((s-0.10)/(0.16-0.10),0,1)*np.clip((78-h)/6,0,1)
    w=np.where(warm,1.0,w)[...,None]
    res=rgb*(1-w)+new*w
    nonwarm=(a>0)&~warm&((s<=0.12)|(h>=75))
    def flood(mask,seeds):
        from collections import deque
        H_,W_=mask.shape; seen=np.zeros_like(mask,bool); q=deque()
        for (x,y) in seeds:
            if mask[y,x] and not seen[y,x]: seen[y,x]=True; q.append((y,x))
        while q:
            y,x=q.popleft()
            for yy,xx in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
                if 0<=yy<H_ and 0<=xx<W_ and mask[yy,xx] and not seen[yy,xx]: seen[yy,xx]=True; q.append((yy,xx))
        return seen
    comp=flood(nonwarm,((600,400),(560,220),(740,500),(300,415),(345,440),(430,300)))   # wings + antennae
    outside=flood(~comp,((0,0),))               # reachable from the corner without crossing the wing
    wing=(~outside)&(a>0)                       # wing component with its holes filled
    global WING; WING=wing
    res=np.where(wing[...,None],rgb,res)
    o=im.copy(); o[...,:3]=np.clip(res*255+.5,0,255).astype(np.uint8); Image.fromarray(o).save(out)
    return o
if __name__=='__main__': run(sys.argv[1])
