# Register each broken piece onto the whole-pretzel photo (scale, rotation, position), so the pieces assemble into the whole.
import numpy as np, json
from PIL import Image
from scipy import ndimage
from scipy.signal import fftconvolve
U="/mnt/user-data/uploads/"; L=lambda f: Image.open(U+f).convert("RGBA")
whole=L("f3b680ab-image.png")
def parts(f):
    im=L(f); a=np.array(im)[...,3]; lab,k=ndimage.label(a>40); out=[]
    for i,s in enumerate(ndimage.find_objects(lab)):
        area=(lab[s]==i+1).sum()
        if area>400:
            m=Image.fromarray(((lab[s]==i+1)*255).astype(np.uint8)); c=im.crop((s[1].start,s[0].start,s[1].stop,s[0].stop)); c.putalpha(Image.composite(c.getchannel("A"),Image.new("L",c.size,0),m))
            out.append((area,c))
    out.sort(key=lambda o:-o[0]); return [c for _,c in out]
plain=parts("57b8f84d-image.png")[:5]
def prep(im,ds,bg):
    im=im.resize((max(2,round(im.width*ds)),max(2,round(im.height*ds))),Image.LANCZOS); a=np.asarray(im).astype(np.float32)/255
    m=a[...,3:4]; return a[...,:3]*m+np.array(bg,np.float32)*(1-m), m[...,0]
def score_map(I,T,M):
    # masked sum of squared differences of T against every position of I (valid positions only)
    Mf=M[::-1,::-1]; out=0
    for c in range(3):
        Tc=(T[...,c]*M)[::-1,::-1]
        out=out+fftconvolve(I[...,c]**2,Mf,mode="valid")-2*fftconvolve(I[...,c],Tc,mode="valid")+(T[...,c]**2*M).sum()
    return out/ (3*M.sum())
def search(piece,ds,scales,rots,win=None):
    I,_=prep(whole,ds,(0.1,0.2,1.0)); best=(1e9,)
    for s in scales:
        for r in rots:
            p=piece.resize((round(piece.width*s),round(piece.height*s)),Image.LANCZOS).rotate(r,expand=True,resample=Image.BICUBIC)
            T,M=prep(p,ds,(0,0,0)); M=(M>0.9).astype(np.float32)
            M=ndimage.binary_erosion(M>0,iterations=2).astype(np.float32)
            if T.shape[0]>=I.shape[0] or T.shape[1]>=I.shape[1] or M.sum()<50: continue
            sm=score_map(I,T,M)
            if win is not None:
                cx,cy,rad=win; yy,xx=np.mgrid[0:sm.shape[0],0:sm.shape[1]]
                sm=np.where((np.abs(xx+T.shape[1]/2-cx*ds)<rad*ds)&(np.abs(yy+T.shape[0]/2-cy*ds)<rad*ds),sm,1e9)
            y,x=np.unravel_index(np.argmin(sm),sm.shape)
            if sm[y,x]<best[0]: best=(float(sm[y,x]),s,r,(x+T.shape[1]/2)/ds,(y+T.shape[0]/2)/ds)
    return best
fits=[]
for i,p in enumerate(plain):
    b=search(p,0.2,np.arange(0.8,1.31,0.05),range(-40,41,5))
    b=search(p,0.4,[b[1]+d for d in (-0.03,-0.015,0,0.015,0.03)],[b[2]+d for d in (-3,-1.5,0,1.5,3)],win=(b[3],b[4],40))
    b=search(p,0.6,[b[1]+d for d in (-0.008,0,0.008)],[b[2]+d for d in (-0.8,0,0.8)],win=(b[3],b[4],12))
    print(i,"err %.4f scale %.3f rot %.1f centre (%.0f, %.0f)"%b); fits.append(dict(scale=b[1],rot=b[2],cx=b[3],cy=b[4],err=b[0]))
json.dump(fits,open("fits.json","w"),indent=1)
asm=Image.new("RGBA",whole.size,(0,0,0,0))
for p,f in zip(plain,fits):
    q=p.resize((round(p.width*f["scale"]),round(p.height*f["scale"])),Image.LANCZOS).rotate(f["rot"],expand=True,resample=Image.BICUBIC)
    asm.alpha_composite(q,(max(0,round(f["cx"]-q.width/2)),max(0,round(f["cy"]-q.height/2))))
asm.save("assembled.png")
sheet=Image.new("RGB",(whole.width*3,whole.height),"white")
for k,im in enumerate([whole,asm]): sheet.paste(Image.alpha_composite(Image.new("RGBA",whole.size,"white"),im).convert("RGB"),(k*whole.width,0))
d=np.abs(np.asarray(whole).astype(int)-np.asarray(asm).astype(int)); cov=(np.asarray(whole)[...,3]>128); got=(np.asarray(asm)[...,3]>128)
vis=np.full((*cov.shape,3),255,np.uint8); vis[cov&got]=(190,190,190); vis[cov&~got]=(230,40,40); vis[~cov&got]=(40,90,230)
sheet.paste(Image.fromarray(vis),(2*whole.width,0)); sheet.resize((sheet.width//2,sheet.height//2)).save("fit_check.jpg",quality=85)
print("whole covered by pieces: %.1f%%  pieces outside whole: %.1f%%"%(100*(cov&got).sum()/cov.sum(),100*(~cov&got).sum()/got.sum()))
