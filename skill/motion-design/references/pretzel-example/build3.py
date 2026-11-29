# Pass 2: smaller cup, no wiggle, varied pace, and the remaining pretzel itself is dipped whenever the next piece's
# cheese end is exposed; a piece is only broken off first when its cheese end is still buried.
import numpy as np, json, subprocess, os, sys, itertools
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import build as B
W,H,FPS=B.W,B.H,B.FPS; PIECES,layers,state,owner,crumbs,rotv,sm,lerp,spr,put=B.PIECES,B.layers,B.state,B.owner,B.crumbs,B.rotv,B.sm,B.lerp,B.spr,B.put
WW,WH=B.WW,B.WH; drip=B.drip; drop=B.drop; CHEESE=B.CHEESE
PS=0.74; PC=(540,500)
cs=0.42; cupS=B.cup.resize((int(B.cup.width*cs),int(B.cup.height*cs)),Image.LANCZOS); CX=(W-cupS.width)//2; CY=1480
ecx,ecy,erx,ery=CX+cupS.width/2, CY+0.33*cupS.height, 0.445*cupS.width, 0.235*cupS.height; SURF=ecy+0.2*ery
yy,xx=np.mgrid[0:cupS.height,0:cupS.width]
fm=(yy+CY>ecy+ery*np.sqrt(np.clip(1-((xx+CX-ecx)/erx)**2,0,1)))|(np.abs(xx+CX-ecx)>erx)
cupFront=cupS.copy(); cupFront.putalpha(Image.fromarray((np.asarray(cupS.getchannel("A"))*fm).astype(np.uint8)))
alpha=[np.asarray(L)[...,3]>128 for L in layers]
for k,p in enumerate(PIECES):
    p["mc"]=np.array([p["home"][0]+p["cen"][0],p["home"][1]+p["cen"][1]]); p["tipC"]=p["mc"]+p["u"]*p["tip"]
    q=p["tipC"]+p["u"]*34; x,y=int(np.clip(q[0],0,WW-1)),int(np.clip(q[1],0,WH-1))
    near=[j for j in range(5) if j!=k and ndimage.distance_transform_edt(~alpha[j])[y,x]<40]; p["nb"]=near
    pa,ca=np.asarray(p["P"]).astype(int),np.asarray(p["C"]).astype(int)
    chz=(ca[...,3]>128)&(ca[...,0]>200)&(ca[...,1]>130)&(ca[...,1]<215)&(ca[...,2]<110)&((pa[...,3]<128)|(np.abs(pa[...,:3]-ca[...,:3]).sum(-1)>70))
    m=Image.fromarray((ndimage.binary_dilation(ndimage.binary_opening(chz,iterations=2),iterations=5)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    co=p["C"].copy(); co.putalpha(Image.fromarray((np.asarray(co.getchannel("A")).astype(float)*np.asarray(m)/255).astype(np.uint8))); p["CO"]=co
    # torn look for the bitten sprite: pale bread just inside the bite line
    Cc=np.asarray(p["C"]).copy(); cen=(p["cen"][0]+p["C"].width/2,p["cen"][1]+p["C"].height/2); u=p["u"]
    gy,gx=np.mgrid[0:Cc.shape[0],0:Cc.shape[1]]; pr=(gx-cen[0])*u[0]+(gy-cen[1])*u[1]; qq=-(gx-cen[0])*u[1]+(gy-cen[1])*u[0]
    r=np.random.default_rng(k); nz=ndimage.gaussian_filter1d(r.standard_normal(2000),3)*26
    line=0.12*p["tip"]+nz[(qq+1000).astype(int).clip(0,1999)]+9*np.sin(qq/11.0)
    Cc[...,3]=np.where(pr>line,0,Cc[...,3]); rim=(pr>line-15)&(Cc[...,3]>0); tex=ndimage.gaussian_filter(r.standard_normal(Cc.shape[:2]),1.2)*22
    for c,v in enumerate((238,220,176)): Cc[...,c]=np.where(rim,np.clip(v+tex,0,255),Cc[...,c])
    p["B"]=Image.fromarray(Cc)
def laycanvas(k,key):
    p=PIECES[k]; L=Image.new("RGBA",(WW,WH),(0,0,0,0)); s=p[key]; L.alpha_composite(s,(round(p["home"][0]-p["P"].width/2),round(p["home"][1]-p["P"].height/2))); return L
def whole_ok(k,S):
    if any(j in S for j in PIECES[k]["nb"]): return False
    al=np.zeros((WH,WW),bool)
    for j in S: al|=alpha[j]
    ys,xs=np.nonzero(al); c=np.array([xs.mean(),ys.mean()]); th=((PIECES[k]["dip"]+180)%360)-180
    rx,ry=rotv((xs-c[0],ys-c[1]),th); tx,ty=rotv(tuple(PIECES[k]["tipC"]-c),th)
    deep=ry>ty-150
    return bool(np.all(np.abs(rx[deep]-tx)<erx*0.88/PS)) and ry.max()<ty+25
allal=np.asarray(B.whole)[...,3]>128; ays,axs=np.nonzero(allal); C0=np.array([axs.mean(),ays.mean()]); DEPTH=62/PS
def opening():
    # turn the intact pretzel so one piece hangs lowest and narrow enough for the cup
    best=None
    for th in range(-180,180,4):
        rx,ry=rotv((axs-C0[0],ays-C0[1]),th); low=ry.max(); deep=ry>low-DEPTH*1.25
        own=owner[ays[deep],axs[deep]]; k=int(np.bincount(own,minlength=5).argmax()); frac=(own==k).mean(); wd=np.ptp(rx[deep])
        if wd<2*erx*0.95/PS and frac>0.8:
            sc=abs(th)+200*(1-frac)
            if best is None or sc<best[0]: best=(sc,th,k,wd*PS,frac)
    return best
_,TH0,K0,wd0,fr0=opening(); print("opening dip: rotate %d deg, lowest piece %d, width in cheese %.0f px, owned %.2f"%(TH0,K0,wd0,fr0))
best=None
for rest in itertools.permutations([j for j in range(5) if j!=K0]):
    order=(K0,)+rest; modes=["open"]
    for i,k in enumerate(order[1:],1): modes.append("whole" if whole_ok(k,set(order[i:])) else "piece")
    sc=modes.count("whole")*10-sum(1 for a,b in zip(modes,modes[1:]) if a==b=="piece")
    if best is None or sc>best[0]: best=(sc,order,modes)
_,ORDER,MODES=best; print("order",ORDER,"modes",MODES)
# painted cheese coat for the opening dip: real cheese texture from the cup photo, clipped to the dipped end
dvec=np.array(rotv((0.0,1.0),-TH0)); gy,gx=np.mgrid[0:WH,0:WW]; PR=(gx-C0[0])*dvec[0]+(gy-C0[1])*dvec[1]; QQ=-(gx-C0[0])*dvec[1]+(gy-C0[1])*dvec[0]
PRMAX=PR[allal&(owner==K0)].max(); TIP0=np.array([gx[allal&(PR>=PRMAX-2)].mean(),gy[allal&(PR>=PRMAX-2)].mean()])
wav=10*np.sin(QQ/31.0)+6*np.sin(QQ/13.0+1)
zone=(PR>PRMAX-DEPTH+wav)
coatm=ndimage.binary_dilation(allal&zone&(owner==K0),iterations=6)&zone
tex=np.asarray(B.cup.crop((300,150,760,380)).resize((WW,WH),Image.BICUBIC)).astype(float)[...,:3]
edge=np.clip(1-(PR-(PRMAX-DEPTH+wav))/16,0,1)[...,None]          # darker lip where the coat ends
dist_in=ndimage.distance_transform_edt(coatm)[...,None]; rimshade=np.clip(dist_in/14,0.55,1)   # rounder at the silhouette
coat=np.dstack([np.clip(tex*(1-0.22*edge)*(0.8+0.2*rimshade),0,255),(ndimage.gaussian_filter(coatm.astype(float),1.5)*255)[...,None]]).astype(np.uint8); COAT=Image.fromarray(coat)
def open_states():
    A0=state(set()); A1=A0.copy(); A1.alpha_composite(COAT)
    r=np.random.default_rng(9); nz=ndimage.gaussian_filter1d(r.standard_normal(4000),3)*26
    line=PRMAX-DEPTH*1.2+nz[(QQ+2000).astype(int).clip(0,3999)]
    a2=np.asarray(A0).copy(); kill=(PR>line)&(owner==K0); a2[...,3]=np.where(kill,0,a2[...,3])
    rim=(PR>line-15)&(owner==K0)&(a2[...,3]>0); t2=ndimage.gaussian_filter(r.standard_normal((WH,WW)),1.2)*22
    for c,v in enumerate((238,220,176)): a2[...,c]=np.where(rim,np.clip(v+t2,0,255),a2[...,c])
    return A0,A1,Image.fromarray(a2),state({K0})
SD=1560
def pad(canv,c):
    s=canv.resize((round(WW*PS),round(WH*PS)),Image.LANCZOS); o=Image.new("RGBA",(SD,SD),(0,0,0,0)); o.alpha_composite(s,(round(SD/2-c[0]*PS),round(SD/2-c[1]*PS))); return o
STEPS=[]; DUR=[116,100,92,88,84]; t0=40
for i,k in enumerate(ORDER):
    rem=set(ORDER[:i]); A0=state(rem); al=np.asarray(A0)[...,3]>128; ys,xs=np.nonzero(al); c=np.array([xs.mean(),ys.mean()])
    p=PIECES[k]; A3=state(rem|{k}); st=dict(k=k,mode=MODES[i],c=c,start=t0,K=104/DUR[i],A0=pad(A0,c),A3=pad(A3,c),th=((p["dip"]+180)%360)-180,tipC=p["tipC"],body=p["mc"])
    if MODES[i]=="open":
        o0,o1,o2,o3=open_states(); st.update(mode="whole",A1=pad(o1,c),A2=pad(o2,c),th=float(TH0),tipC=TIP0,body=TIP0-dvec*DEPTH*0.4,first=True)
    elif MODES[i]=="whole":
        A1=A0.copy(); A1.alpha_composite(laycanvas(k,"CO")); A2=A3.copy(); A2.alpha_composite(laycanvas(k,"B")); st["A1"]=pad(A1,c); st["A2"]=pad(A2,c)
    STEPS.append(st); t0+=DUR[i]
END=t0; N=END+50
EV=[]
for st in STEPS:
    f=lambda key: int(round(st["start"]+key/st["K"]))
    if st["mode"]=="piece": EV.append((f(0),"snap"))
    EV+=[(f(32),"dip"),(f(48),"stretch"),(f(80),"plip"),(f(86),"crunch"),(f(95),"crunch2")]
json.dump(dict(N=N,FPS=FPS,events=EV),open("events.json","w"))
toS=lambda p: np.array([PC[0]+(p[0]-WW/2)*PS, PC[1]+(p[1]-WH/2)*PS])
def burst(im,t,t0,at,n,seed,size=0.5,speed=1.0):
    t=t-t0
    if not (0<=t<30): return
    r=np.random.default_rng(seed)
    for k in range(n):
        a=r.uniform(-np.pi,0.15*np.pi); v=r.uniform(6,15)*speed; c=crumbs[int(r.integers(0,11))]; s=size*r.uniform(0.6,1.3); spin=r.uniform(-14,14)
        x=at[0]+np.cos(a)*v*t; y=at[1]+np.sin(a)*v*t+0.55*t*t
        if y<H+40: put(im,spr(c,s*PS,spin*t),(x,y))
TOPH,NECK0,NECK1=520,520,1130
def string(im,tx,ty,gap,thin):
    # the drip photo in three slices: the blob on the pretzel and the drop keep their shape, only the neck stretches and thins
    w0=int(lerp(84,150,thin)); k=w0/drip.width; th,dh=int(TOPH*k),int((drip.height-NECK1)*k); nh=int(gap-th-dh)
    if nh<8: d=drip.resize((w0,max(8,int(gap))),Image.LANCZOS); im.alpha_composite(d,(int(tx-d.width*0.48),int(ty-10))); return
    x0=int(tx-w0*0.48); y=int(ty-10)
    im.alpha_composite(drip.crop((0,0,drip.width,TOPH)).resize((w0,th),Image.LANCZOS),(x0,y))
    nw=max(5,int(w0*lerp(0.12,1.0,thin))); neck=drip.crop((0,NECK0,drip.width,NECK1)).resize((nw,nh+4),Image.LANCZOS)
    im.alpha_composite(neck,(int(x0+w0*0.48-nw*0.48),y+th-2))
    im.alpha_composite(drip.crop((0,NECK1,drip.width,drip.height)).resize((w0,dh),Image.LANCZOS),(x0,y+th+nh))
def ripple(im,q,scale):
    if not (0<=q<24): return
    rr=(50+q*8)*scale
    if rr>erx*0.9: return
    o=Image.new("RGBA",(int(2*erx)+40,int(2*ery)+40),(0,0,0,0)); d=ImageDraw.Draw(o); cx,cy=o.width/2,o.height/2+(SURF-ecy)
    d.ellipse((cx-rr,cy-rr*0.42,cx+rr,cy+rr*0.42),outline=(255,226,150,int(120*(1-q/24))),width=7)
    d.ellipse((cx-rr*0.9,cy-rr*0.38+5,cx+rr*0.9,cy+rr*0.38+5),outline=(205,120,10,int(70*(1-q/24))),width=6)
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(3)),(int(ecx-o.width/2),int(ecy-o.height/2)))
def cutbelow(s,py):
    cutr=int(SURF-py)
    if cutr<s.height: al=np.asarray(s.getchannel("A")).copy(); al[max(0,cutr):]=0; s.putalpha(Image.fromarray(al))
    return s
def frame(f):
    im=Image.new("RGBA",(W,H),(255,255,255,255)); im.alpha_composite(cupS,(CX,CY)); over=Image.new("RGBA",(W,H),(0,0,0,0))
    bob=4*np.sin(f/13.0); drop_in=sm(f,0,26); oy=lerp(-1000,0,drop_in)+bob
    cur=None
    for st in STEPS:
        if f>=st["start"]: cur=st
    if cur is None: put(im,STEPS[0]["A0"],toS(STEPS[0]["c"])+(0,oy))
    elif f<END:
        st=cur; k=st["k"]; p=PIECES[k]; c=st["c"]; t=(f-st["start"])*st["K"]; hc=toS(c)+(0,oy); th_d=st["th"]
        d=sm(t,30,37)-1.75*sm(t,46,66)
        if st["mode"]=="whole":
            tv=(st["tipC"]-c)*PS; a=sm(t,2,29); ret=sm(t,68,85); rot=th_d*a*(1-ret)
            hv=np.array([ecx,SURF-34])-np.array(rotv(tuple(tv),th_d))
            pos=lerp(hc,hv,a)+np.array([0,d*(64 if st.get('first') else 88)]); pos=lerp(pos,hc,ret)
            A=st["A0"] if t<37 else st["A1"] if t<86 else st["A2"] if t<95 else st["A3"]
            s=A.rotate(rot,resample=Image.BICUBIC) if abs(rot)>0.05 else A.copy()
            px,py=int(round(pos[0]-SD/2)),int(round(pos[1]-SD/2))
            if 30<=t<60: s=cutbelow(s,py)
            im.alpha_composite(s,(px,py)) if 0<=px+SD and px<W else None
            tip=pos+np.array(rotv(tuple(tv),rot)); body=pos+np.array(rotv(tuple((st["body"]-c)*PS),rot))
        else:
            put(im,st["A3"],hc)
            h=toS(p["home"])+(0,oy); tipL=p["tip"]*PS; a=sm(t,6,30); pull=sm(t,0,7); up=sm(t,70,84)
            hov=SURF-tipL-34
            x=lerp(h[0]+(h[0]-hc[0])*0.12*pull,ecx,a); y=lerp(h[1]+(h[1]-hc[1])*0.12*pull+8*pull,hov,a)+d*88
            y=lerp(y,hov-110,up); rot=lerp(0,th_d,a)+lerp(0,-16,up); sc=PS*lerp(1,1.06,up)
            which="P" if t<37 else ("C" if t<86 else ("B" if t<95 else None))
            co=rotv((p["cen"][0]*sc,p["cen"][1]*sc),rot)
            if which:
                s=spr(p[which],sc,rot); px,py=int(round(x-co[0]-s.width/2)),int(round(y-co[1]-s.height/2))
                if 30<=t<60: s=cutbelow(s,py)
                im.alpha_composite(s,(px,py))
            tip=np.array([x,y])+np.array(rotv((p["u"][0]*tipL*sc/PS,p["u"][1]*tipL*sc/PS),rot)); body=np.array([x,y])
            burst(im,t,0,h,5,100+k,0.45,0.6)
        tx,ty=tip
        if 31<=t<62 and ty>SURF-6: ImageDraw.Draw(im).ellipse((tx-(wd0/2+14 if st.get('first') else 56),SURF-11,tx+(wd0/2+14 if st.get('first') else 56),SURF+11),fill=CHEESE)
        ripple(im,t-32,1.0); ripple(im,t-81,0.5)
        if 47<=t<78:
            gap=SURF-ty+14; thin=1-sm(t,56,78)
            if gap>24 and thin>0.03: string(im,tx,ty,gap,thin)
        if 74<=t<86:
            hl=int(lerp(96,54,sm(t,74,84))); dd=drip.crop((0,0,drip.width,900)).resize((int(hl*0.7),hl),Image.LANCZOS); im.alpha_composite(dd,(int(tx-dd.width*0.48),int(ty-10)))
        if 72<=t<82:
            q=t-72; dy=lerp(ty+60,SURF-6,(q/10)**2); put(im,spr(drop,0.2,0),(tx,dy))
        burst(over,t,86,(tx,ty-10),9,200+k,0.6,1.0); burst(over,t,95,body,12,300+k,0.7,1.15)
    im.alpha_composite(cupFront,(CX,CY)); im.alpha_composite(over)
    if f>=END:
        st=STEPS[-1]; p=PIECES[st["k"]]; t=(END-st["start"])*st["K"]+(f-END)
        body=toS(p["home"]) if st["mode"]=="piece" else toS(p["mc"])
        if st["mode"]=="piece": body=np.array([ecx,SURF-p["tip"]*PS-34-110])
        burst(im,t,95,body,12,300+st["k"],0.7,1.15)
    return im.convert("RGB")
if __name__=="__main__":
    sel=[int(a) for a in sys.argv[1:]]
    if sel:
        sh=Image.new("RGB",(len(sel)*270,480),"white")
        for i,f in enumerate(sel): sh.paste(frame(f).resize((270,480),Image.LANCZOS),(i*270,0))
        sh.save("sheet3.jpg",quality=86)
    else:
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","video.tmp.mp4"],stdin=subprocess.PIPE)
        for f in range(N): ff.stdin.write(frame(f).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace("video.tmp.mp4","video.mp4"); print("frames",N)
