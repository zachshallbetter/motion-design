# Full pretzel short from the supplied cut-outs: the whole pretzel is taken apart piece by piece; each piece is turned so its
# cheese end points down, dipped, lifted with a cheese string, and eaten in two bites with crumb bursts.
import numpy as np, json, subprocess, os, sys
from PIL import Image, ImageDraw
from scipy import ndimage
U="/mnt/user-data/uploads/"; L=lambda f: Image.open(U+f).convert("RGBA")
W,H,FPS=1080,1920,30
whole=L("f3b680ab-image.png"); cup=L("1c0b90ad-image.png").crop((236,123,1284,922)); drip=L("e2af616b-image.png").crop((165,63,859,1497))
drop=drip.crop((170,1130,500,1434))
def parts(f):
    im=L(f); a=np.array(im)[...,3]; lab,k=ndimage.label(a>40); out=[]
    for i,s in enumerate(ndimage.find_objects(lab)):
        area=(lab[s]==i+1).sum()
        if area>400: out.append((area,i+1,(s[1].start,s[0].start,s[1].stop,s[0].stop)))
    out.sort(key=lambda o:-o[0]); return im,lab,out
pim,plab,pl=parts("57b8f84d-image.png"); cim,clab,cl=parts("c4839724-image.png")
def cut(im,lab,idx,box):
    c=im.crop(box); m=Image.fromarray(((lab[box[1]:box[3],box[0]:box[2]]==idx)*255).astype(np.uint8)); c.putalpha(Image.composite(c.getchannel("A"),Image.new("L",c.size,0),m)); return c
crumbs=[cut(pim,plab,i,b) for _,i,b in pl[5:16]]
fits=json.load(open("fits.json")); owner=np.load("owner.npy"); WW,WH=whole.size
rotv=lambda v,th: (v[0]*np.cos(np.radians(th))+v[1]*np.sin(np.radians(th)), -v[0]*np.sin(np.radians(th))+v[1]*np.cos(np.radians(th)))
PIECES=[]; layers=[]
for k in range(5):
    (_,pi,pb),(_,ci,cb),f=pl[k],cl[k],fits[k]
    ub=(min(pb[0],cb[0])-4,min(pb[1],cb[1])-4,max(pb[2],cb[2])+4,max(pb[3],cb[3])+4)
    P=cut(pim,plab,pi,ub); C=cut(cim,clab,ci,ub)
    d=(((ub[0]+ub[2])-(pb[0]+pb[2]))/2*f["scale"],((ub[1]+ub[3])-(pb[1]+pb[3]))/2*f["scale"]); d=rotv(d,f["rot"])
    cx,cy=f["cx"]+d[0],f["cy"]+d[1]
    tf=lambda im: im.resize((round(im.width*f["scale"]),round(im.height*f["scale"])),Image.LANCZOS).rotate(f["rot"],expand=True,resample=Image.BICUBIC)
    P,C=tf(P),tf(C)
    lay=Image.new("RGBA",(WW,WH),(0,0,0,0)); lay.alpha_composite(P,(round(cx-P.width/2),round(cy-P.height/2))); layers.append(lay)
    pa,ca=np.asarray(P).astype(int),np.asarray(C).astype(int)
    chz=(ca[...,3]>128)&(ca[...,0]>200)&(ca[...,1]>130)&(ca[...,1]<215)&(ca[...,2]<110)&((pa[...,3]<128)|(np.abs(pa[...,:3]-ca[...,:3]).sum(-1)>70))
    chz=ndimage.binary_opening(chz,iterations=2); ys,xs=np.nonzero(chz); bys,bxs=np.nonzero(ca[...,3]>128)
    cen=(bxs.mean(),bys.mean()); v=np.array([xs.mean()-cen[0],ys.mean()-cen[1]]); u=v/np.hypot(*v)
    proj=(bxs-cen[0])*u[0]+(bys-cen[1])*u[1]; tip=proj.max(); back=proj.min()
    # bitten version of the cheesy sprite: the cheese half is gone, with a jagged edge
    yy,xx=np.mgrid[0:C.height,0:C.width]; p=(xx-cen[0])*u[0]+(yy-cen[1])*u[1]; q=-(xx-cen[0])*u[1]+(yy-cen[1])*u[0]
    B=np.asarray(C).copy(); B[...,3]=np.where(p>0.12*tip+16*np.abs(np.sin(q/19.0))+7*np.sin(q/7.0),0,B[...,3]); B=Image.fromarray(B)
    PIECES.append(dict(P=P,C=C,B=B,home=(cx,cy),cen=(cen[0]-P.width/2,cen[1]-P.height/2),u=u,tip=tip,back=back,dip=float(np.degrees(np.arctan2(u[1],u[0]))-90),cheese=int(chz.sum())))
    print(k,"cheese px",int(chz.sum()),"dir",np.round(u,2),"dip rot %.0f"%PIECES[-1]["dip"],"tip",round(tip))
wa=np.asarray(whole).copy(); cov=wa[...,3]>128
def state(removed):
    out=Image.new("RGBA",(WW,WH),(0,0,0,0))
    for i,Lr in enumerate(layers):
        if i not in removed: out.alpha_composite(Lr)
    if len(removed)<5:
        keep=~np.isin(owner,list(removed))
        if removed: gone=np.isin(owner,list(removed))&cov; w=np.clip((ndimage.distance_transform_edt(~gone)-26)/22,0,1)*keep
        else: w=keep.astype(float)
        ph=wa.copy(); ph[...,3]=(ph[...,3]*w).astype(np.uint8); out.alpha_composite(Image.fromarray(ph))
    return out
ORDER=[1,3,2,0,4]
PS=0.74; PC=(540,480)   # pretzel scale on screen and where its canvas centre sits
toS=lambda x,y: (PC[0]+(x-WW/2)*PS, PC[1]+(y-WH/2)*PS)
STATES=[]
for k in range(6):
    s=state(set(ORDER[:k])); STATES.append(s.resize((round(WW*PS),round(WH*PS)),Image.LANCZOS))
cs=0.74; cupS=cup.resize((int(cup.width*cs),int(cup.height*cs)),Image.LANCZOS); CX=(W-cupS.width)//2; CY=1300
ecx,ecy,erx,ery=CX+cupS.width/2, CY+0.33*cupS.height, 0.445*cupS.width, 0.235*cupS.height
SURF=ecy+0.2*ery
yy,xx=np.mgrid[0:cupS.height,0:cupS.width]
fm=(yy+CY>ecy+ery*np.sqrt(np.clip(1-((xx+CX-ecx)/erx)**2,0,1)))|(np.abs(xx+CX-ecx)>erx)
cupFront=cupS.copy(); cupFront.putalpha(Image.fromarray((np.asarray(cupS.getchannel("A"))*fm).astype(np.uint8)))
CHEESE=(246,160,22)
sm=lambda f,a,b: (lambda t: t*t*(3-2*t))(min(1.0,max(0.0,(f-a)/(b-a))))
lerp=lambda a,b,t: a+(b-a)*t
def spr(im,s,rot):
    im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS); return im.rotate(rot,expand=True,resample=Image.BICUBIC) if abs(rot)>0.05 else im
def put(f,im,c): f.alpha_composite(im,(int(round(c[0]-im.width/2)),int(round(c[1]-im.height/2))))
INTRO,PER,OUT=36,104,54; N=INTRO+5*PER+OUT
EV=[]  # (frame, kind) for the sound
for n in range(5):
    t=INTRO+n*PER; EV+= [(t,"snap"),(t+36,"dip"),(t+50,"stretch"),(t+84,"plip"),(t+86,"crunch"),(t+95,"crunch2")]
json.dump(dict(N=N,FPS=FPS,events=EV),open("events.json","w"))
def burst(im,f,f0,at,n,seed,size=0.5,speed=1.0):
    t=f-f0
    if not (0<=t<30): return
    r=np.random.default_rng(seed)
    for k in range(n):
        a=r.uniform(-np.pi,0.15*np.pi); v=r.uniform(6,15)*speed; c=crumbs[int(r.integers(0,11))]; s=size*r.uniform(0.6,1.3); spin=r.uniform(-14,14)
        x=at[0]+np.cos(a)*v*t; y=at[1]+np.sin(a)*v*t+0.55*t*t
        if y<H+40: put(im,spr(c,s*PS,spin*t),(x,y))
def frame(f):
    im=Image.new("RGBA",(W,H),(255,255,255,255)); im.alpha_composite(cupS,(CX,CY))
    n=min(4,max(0,(f-INTRO)//PER)) if f>=INTRO else -1; t=f-INTRO-n*PER if n>=0 else -1
    done=5 if f>=INTRO+5*PER else n
    bob=7*np.sin(f/11.0); jolt=0
    if n>=0 and 0<=t<7 and f<INTRO+5*PER: jolt=(1-t/7)*((-1)**t)*5
    intro=sm(f,0,24); py=lerp(-420,PC[1],intro)+bob
    removed=0 if n<0 else (n+1 if f<INTRO+5*PER else 5)
    if removed<5: put(im,STATES[removed],(PC[0]+jolt,py))
    over=Image.new("RGBA",(W,H),(0,0,0,0))  # things drawn in front of the cup rim
    if 0<=n<5 and f<INTRO+5*PER:
        pc=PIECES[ORDER[n]]; hx,hy=toS(*pc["home"]); hy+=py-PC[1]
        tipL=pc["tip"]*PS; th_d=((pc["dip"]+180)%360)-180
        a=sm(t,6,30); pull=sm(t,0,7)
        d=sm(t,30,38)-1.7*sm(t,50,70); up=sm(t,72,84)
        wig=3*np.sin(t*0.9)*(sm(t,36,40)-sm(t,48,52))
        cyHover=SURF-tipL-34
        x=lerp(hx+ (hx-PC[0])*0.10*pull, ecx, a); y=lerp(hy+(hy-py)*0.10*pull+10*pull, cyHover, a)+d*(34+70); 
        y=lerp(y,cyHover-125,up); rot=lerp(0,th_d,a)+wig+lerp(0,-18,up); sc=PS*lerp(1,1.08,up)
        which="P" if t<38 else ("C" if t<86 else ("B" if t<95 else None))
        # screen position of the sprite centre: keep the piece's own centre (cen) on the path
        co=rotv((pc["cen"][0]*sc,pc["cen"][1]*sc),rot)
        if which:
            s=spr(pc[which],sc,rot); px,py2=int(round(x-co[0]-s.width/2)),int(round(y-co[1]-s.height/2))
            if 30<=t<62:
                cutr=int(SURF-py2)
                if cutr<s.height: al=np.asarray(s.getchannel("A")).copy(); al[max(0,cutr):]=0; s.putalpha(Image.fromarray(al))
            im.alpha_composite(s,(px,py2))
        tv=rotv((pc["u"][0]*tipL*sc/PS,pc["u"][1]*tipL*sc/PS),rot); tx,ty=x+tv[0],y+tv[1]   # the cheese tip on screen
        dr=ImageDraw.Draw(im)
        if 31<=t<66 and ty>SURF-6:   # where the piece enters the cheese
            wv=70+10*np.sin(t*0.8); dr.ellipse((tx-wv,SURF-13,tx+wv,SURF+13),fill=CHEESE)
        for k in range(2):           # ripples spreading from the plunge and from the falling drop
            t0=(32,84)[k]; q=t-t0
            if 0<=q<22:
                rr=(60+q*9)*(1 if k==0 else 0.5); al=int(110*(1-q/22)); o=ImageDraw.Draw(over)
                if rr<erx*0.93: ImageDraw.Draw(im).ellipse((ecx-rr,SURF-rr*0.42+8,ecx+rr,SURF+rr*0.42+8),outline=(255,205,105,255) if al>60 else (250,180,60,255),width=4)
        if 50<=t<77:  # the cheese string: stretches, necks, lets go
            gap=SURF-ty+16; thin=1-sm(t,60,77)
            if gap>20 and thin>0.04:
                dd=drip.resize((max(12,int(120*thin+14)),int(gap)),Image.LANCZOS); im.alpha_composite(dd,(int(tx-dd.width/2),int(ty-12)))
        if 72<=t<86:  # what is left hangs from the tip, swings, and sheds one drop
            hl=int(lerp(90,46,sm(t,72,82))+10*np.sin(t*0.5)); sway=6*np.sin(t*0.6)
            dd=spr(drip.resize((int(hl*0.62),hl),Image.LANCZOS),1,sway); im.alpha_composite(dd,(int(tx-dd.width/2),int(ty-10)))
        if 74<=t<88:
            q=t-74; dy=SURF-230+2.0*q*q
            if dy<SURF-10: put(im,spr(drop,0.2,0),(ecx+6,dy))
        if t==0 or 0<t<30: burst(im,t,0,(hx,hy),5,100+n,0.45,0.6)
        burst(over,t,86,(tx,ty-10),9,200+n,0.6,1.0); burst(over,t,95,(x,y),12,300+n,0.7,1.15)
    im.alpha_composite(cupFront,(CX,CY)); im.alpha_composite(over)
    if f>=INTRO+5*PER:   # last crumbs settle
        t=f-(INTRO+5*PER); pc=PIECES[ORDER[4]]; burst(im,t+9,95-86,(ecx,SURF-320),12,304,0.7,1.15)
    return im.convert("RGB")
if __name__=="__main__":
    sel=[int(a) for a in sys.argv[1:]]
    if sel:
        sh=Image.new("RGB",(len(sel)*270,480),"white")
        for i,f in enumerate(sel): sh.paste(frame(f).resize((270,480),Image.LANCZOS),(i*270,0))
        sh.save("sheet.jpg",quality=86)
    else:
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","video.tmp.mp4"],stdin=subprocess.PIPE)
        for f in range(N): ff.stdin.write(frame(f).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace("video.tmp.mp4","video.mp4"); print("frames",N)
