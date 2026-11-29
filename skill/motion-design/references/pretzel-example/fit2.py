import numpy as np, json
from PIL import Image, ImageFilter
from scipy import ndimage
import fit as F   # reruns the first fit (cheap enough) and gives helpers
fits=json.load(open("fits.json")); plain=F.plain; whole=F.whole
# piece 4 belongs on the uncovered left lobe: search only there
b=F.search(plain[4],0.2,np.arange(0.95,1.26,0.05),range(-25,26,5),win=(300,430,220))
b=F.search(plain[4],0.4,[b[1]+d for d in (-0.03,-0.015,0,0.015,0.03)],[b[2]+d for d in (-3,-1.5,0,1.5,3)],win=(b[3],b[4],40))
b=F.search(plain[4],0.6,[b[1]+d for d in (-0.008,0,0.008)],[b[2]+d for d in (-0.8,0,0.8)],win=(b[3],b[4],12))
print("piece 4 refit: err %.4f scale %.3f rot %.1f centre (%.0f, %.0f)"%b); fits[4]=dict(scale=b[1],rot=b[2],cx=b[3],cy=b[4],err=b[0])
json.dump(fits,open("fits.json","w"),indent=1)
W,H=whole.size; layers=[]
for p,f in zip(plain,fits):
    q=p.resize((round(p.width*f["scale"]),round(p.height*f["scale"])),Image.LANCZOS).rotate(f["rot"],expand=True,resample=Image.BICUBIC)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); L.alpha_composite(q,(round(f["cx"]-q.width/2),round(f["cy"]-q.height/2))); layers.append(L)
# every pixel of the whole photo is owned by the nearest fitted piece
dist=np.stack([ndimage.distance_transform_edt(np.asarray(L)[...,3]<128) for L in layers]); owner=dist.argmin(0)
wa=np.asarray(whole).copy(); cov=wa[...,3]>128; got=np.any(dist==0,axis=0)
print("whole covered by pieces: %.1f%%"%(100*(cov&got).sum()/cov.sum()))
np.save("owner.npy",owner.astype(np.uint8)); [L.save(f"piece{i}.png") for i,L in enumerate(layers)]
def state(removed):
    out=Image.new("RGBA",(W,H),(0,0,0,0))
    for i,L in enumerate(layers):
        if i not in removed: out.alpha_composite(L)
    if len(removed)<5:
        keep=~np.isin(owner,list(removed))
        if removed:
            gone=np.isin(owner,list(removed))&cov; far=ndimage.distance_transform_edt(~gone)
            w=np.clip((far-26)/22,0,1)*keep
        else: w=keep.astype(float)
        ph=wa.copy(); ph[...,3]=(ph[...,3]*w).astype(np.uint8); out.alpha_composite(Image.fromarray(ph))
    return out
ORDER=[1,3,2,0,4]
sheet=Image.new("RGB",(6*W//2,H//2),"white")
for k in range(6):
    s=Image.alpha_composite(Image.new("RGBA",(W,H),"white"),state(set(ORDER[:k]))).convert("RGB").resize((W//2,H//2),Image.LANCZOS); sheet.paste(s,(k*W//2,0))
sheet.save("disassembly.jpg",quality=86)
