# Pass 4: motion as if a person is holding the pretzel: twist a piece off, dip with anticipation and settle, bring it toward the
# camera to eat it in several bites, crumbs fall and stay on the ground. Soft shadows, slow push-in, closer framing on two dips.
import numpy as np, json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import build3 as G
B=G.B; W,H,FPS=G.W,G.H,G.FPS; PS=G.PS; PIECES=G.PIECES; state=G.state; owner=G.owner; rotv=G.rotv; sm=G.sm; lerp=G.lerp; spr=G.spr; put=G.put
cupS,cupFront,CX,CY,ecx,ecy,erx,ery,SURF=G.cupS,G.cupFront,G.CX,G.CY,G.ecx,G.ecy,G.erx,G.ery,G.SURF
SD=G.SD; pad=G.pad; toS=G.toS; ORDER,MODES=G.ORDER,G.MODES; crumbs=G.crumbs; drip,drop=G.drip,G.drop; CHEESE=G.CHEESE
GY=CY+cupS.height-12; MOUTHP=np.array([540.0,800.0]); MOUTHW=np.array([540.0,440.0])   # where the cheese end is held to be eaten (a piece / the pretzel)
def ragged(a,kill_line,proj,q,sel,seed):
    r=np.random.default_rng(seed); nz=ndimage.gaussian_filter1d(r.standard_normal(4000),3)*26
    line=kill_line+nz[(q+2000).astype(int).clip(0,3999)]+8*np.sin(q/11.0)
    a=a.copy(); kill=(proj>line)&sel; a[...,3]=np.where(kill,0,a[...,3]); rim=(proj>line-15)&sel&(a[...,3]>0)
    tex=ndimage.gaussian_filter(r.standard_normal(a.shape[:2]),1.2)*22
    for c,v in enumerate((238,220,176)): a[...,c]=np.where(rim,np.clip(v+tex,0,255),a[...,c])
    return a
def bite_sprites(p,fracs,seed):
    C=np.asarray(p["C"]); cen=(p["cen"][0]+p["C"].width/2,p["cen"][1]+p["C"].height/2); u=p["u"]
    gy,gx=np.mgrid[0:C.shape[0],0:C.shape[1]]; pr=(gx-cen[0])*u[0]+(gy-cen[1])*u[1]; q=-(gx-cen[0])*u[1]+(gy-cen[1])*u[0]
    return [Image.fromarray(ragged(C,p["tip"]-fr*(p["tip"]-p["back"]),pr,q,np.ones(C.shape[:2],bool),seed+i)) for i,fr in enumerate(fracs)]
def bite_canvases(A1,k,origin,dirv,lines,seed):
    a=np.asarray(A1); pr=(G.gx-origin[0])*dirv[0]+(G.gy-origin[1])*dirv[1]; q=-(G.gx-origin[0])*dirv[1]+(G.gy-origin[1])*dirv[0]
    return [Image.fromarray(ragged(a,ln,pr,q,owner==k,seed+i)) for i,ln in enumerate(lines)]
NB=[3,2,3,2,3]; FR={2:[0.5],3:[0.34,0.68]}; SPEED=[1.0,0.95,0.9,0.86,0.82]
STEPS=[]; t0=44; EV=[]; BURSTS=[]
for i,k in enumerate(ORDER):
    rem=set(ORDER[:i]); p=PIECES[k]; A0=state(rem); al=np.asarray(A0)[...,3]>128; ys,xs=np.nonzero(al); c=np.array([xs.mean(),ys.mean()])
    mode=MODES[i]; s=SPEED[i]; D=lambda n: max(2,int(round(n*s)))
    st=dict(i=i,k=k,mode=mode,c=c,start=t0,A0=pad(A0,c),A3=pad(state(rem|{k}),c),th=((p["dip"]+180)%360)-180,tipC=p["tipC"],body=p["mc"],plunge=88,nb=NB[i])
    if mode=="open":
        A1=A0.copy(); A1.alpha_composite(G.COAT); prmin=G.PR[G.allal&(owner==k)].min()
        cv=bite_canvases(A1,k,G.C0,G.dvec,[G.PRMAX-G.DEPTH*1.25,lerp(G.PRMAX,prmin,0.55)],40)
        st.update(A1=pad(A1,c),AB=[pad(x,c) for x in cv],th=float(G.TH0),tipC=G.TIP0,body=G.TIP0-G.dvec*G.DEPTH*0.5,plunge=64,first=True)
    elif mode=="whole":
        A1=A0.copy(); A1.alpha_composite(G.laycanvas(k,"CO"))
        cv=bite_canvases(A1,k,p["mc"],p["u"],[p["tip"]-fr*(p["tip"]-p["back"]) for fr in FR[NB[i]]],50+i)
        st.update(A1=pad(A1,c),AB=[pad(x,c) for x in cv])
    else: st["SB"]=bite_sprites(p,FR[NB[i]],60+i)
    # key frames (relative to the step start)
    K={}; K["snap"]=5 if mode=="piece" else 0; K["hov"]=K["snap"]+D(22); K["ant"]=K["hov"]+D(6); K["pl"]=K["ant"]+D(5); K["set"]=K["pl"]+D(7); K["hold"]=K["set"]+D(5)
    K["lift"]=K["hold"]+D(18); K["mouth"]=K["lift"]+D(17); gaps=[D(g) for g in ([13,16,11] if i%2==0 else [11,15,12])]
    K["bites"]=[K["mouth"]+4+sum(gaps[:j]) for j in range(NB[i])]; K["ret"]=K["bites"][-1]+D(9); K["end"]=K["ret"]+(D(15) if mode!="piece" else 2)
    st["K"]=K; STEPS.append(st)
    f=lambda key: t0+key
    if mode=="piece": EV.append((f(K["snap"]),"snap"))
    EV+=[(f(K["pl"]-1),"dip"),(f(K["hold"]+2),"stretch"),(f(K["lift"]+8),"plip")]+[(f(b),"crunch" if j<NB[i]-1 else "crunch2") for j,b in enumerate(K["bites"])]
    t0+=K["end"]
END=t0; N=END+66
json.dump(dict(N=N,FPS=FPS,events=EV),open("events.json","w")); print("frames",N,"steps",[(s["mode"],s["nb"],s["K"]["end"]) for s in STEPS])
easeback=lambda t: 1+2.2*(t-1)**3+1.2*(t-1)**2
def crumbs_draw(im,f):
    for (f0,at,n,seed,size,speed) in BURSTS_F:
        t=f-f0
        if t<0: continue
        r=np.random.default_rng(seed)
        for j in range(n):
            a=r.uniform(-0.9*np.pi,-0.1*np.pi); v=r.uniform(4,12)*speed; ci=int(r.integers(0,11)); s=size*r.uniform(0.6,1.3); spin=r.uniform(-14,14); gy=GY+r.uniform(-4,44); slide=r.uniform(-1,1)
            vx,vy=np.cos(a)*v,np.sin(a)*v; g=1.1
            tl=(-vy+np.sqrt(max(0,vy*vy+2*g*max(1,gy-at[1]))))/g; tt_=min(t,tl)
            x=at[0]+vx*tt_; y=at[1]+vy*tt_+0.5*g*tt_*tt_
            if t>=tl:
                y=gy; x+=slide*6*(1-np.exp(-(t-tl)/5))
                if abs(x-ecx)<cupS.width/2+6 and y<GY+10: y=GY+14+abs(slide)*20
            put(im,spr(crumbs[ci],s*PS,spin*tt_),(x,y))
BURSTS_F=[]
def shadow(im,x,wid,height):
    k=float(np.clip(1-height/1400,0.25,1)); w=int(wid*0.55*(0.6+0.4*k)); o=Image.new("RGBA",(w*2+120,150),(0,0,0,0))
    ImageDraw.Draw(o).ellipse((60,50,60+2*w,100),fill=(60,40,20,int(34*k))); im.alpha_composite(o.filter(ImageFilter.GaussianBlur(18)),(int(x-o.width/2),int(GY-60)))
BG=Image.new("RGBA",(W,H),(255,255,255,255)); o=Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(o).ellipse((ecx-cupS.width*0.5,GY-22,ecx+cupS.width*0.5,GY+30),fill=(70,50,30,90)); BG.alpha_composite(o.filter(ImageFilter.GaussianBlur(16))); BG.alpha_composite(cupS,(CX,CY))
def hold(f):   # the small drift of a hand-held thing
    return np.array([2.5*np.sin(f/23.0)+1.5*np.sin(f/9.1+1),3.0*np.sin(f/17.0+2)]), 0.7*np.sin(f/29.0)
def scene(f, record=None):
    im=BG.copy(); over=Image.new("RGBA",(W,H),(0,0,0,0)); dr,drot=hold(f)
    e=sm(f,0,30); oy=lerp(-1050,0,min(1,easeback(e))) if f<30 else 0
    cur=None
    for st in STEPS:
        if f>=st["start"]: cur=st
    cam=dict(z=1.0,c=np.array([540.0,1000.0])); focus=None
    if cur is None:
        st=STEPS[0]; pos=toS(st["c"])+dr+(0,oy); s=st["A0"].rotate(drot,resample=Image.BICUBIC); shadow(im,pos[0],860,GY-pos[1]); put(im,s,pos)
    elif f<END:
        st=cur; K=st["K"]; k=st["k"]; p=PIECES[k]; c=st["c"]; t=f-st["start"]; hc=toS(c)+dr; th=st["th"]; PL=st["plunge"]; up=th-180 if th>0 else th+180   # turned back round: cheese end up, toward the eater
        # shared vertical dip curve: anticipation up, fast plunge, a little settle, hold, lift with overshoot
        def dipy(t):
            if t<K["hov"]: return 0
            if t<K["ant"]: return -14*sm(t,K["hov"],K["ant"])
            if t<K["pl"]: q=(t-K["ant"])/(K["pl"]-K["ant"]); return -14+(PL+14)*q*q
            if t<K["set"]: q=(t-K["pl"])/(K["set"]-K["pl"]); return PL+9*np.sin(np.pi*q)*(1-q)
            if t<K["hold"]: return PL
            q=min(1,(t-K["hold"])/(K["lift"]-K["hold"])); return lerp(PL,-78,min(1.03,easeback(q)))
        nb=sum(1 for b in K["bites"] if t>=b); a=sm(t,K["snap"],K["hov"]); m=sm(t,K["lift"],K["mouth"])
        pulse=0
        for b in K["bites"]:
            if b-3<=t<b: pulse=(t-(b-3)+1)/3
            elif b<=t<b+5: pulse=-0.5*(1-(t-b)/5)
        if st["mode"]!="piece":
            tv=(st["tipC"]-c)*PS; ret=sm(t,K["ret"],K["end"]); rot=lerp(lerp(th*sm(t,0,K["hov"]),up,m),0,ret)+drot
            hv=np.array([ecx,SURF-34])-np.array(rotv(tuple(tv),th))
            pos=lerp(hc,hv,sm(t,0,K["hov"]))+np.array([0,dipy(t)])
            sc=lerp(1,1.14,m)*(1+0.035*pulse)
            mp=MOUTHW-np.array(rotv(tuple(tv*sc),up)); mp[0]=float(np.clip(mp[0],380,700)); arc=np.array([0,-40*np.sin(np.pi*m)])
            pos=lerp(pos,mp,m)+arc+np.array([0,10*pulse]); pos=lerp(pos,hc,ret); sc=lerp(sc,1,ret)
            A=st["A0"] if t<K["pl"]+2 else (st["A1"] if nb==0 else (st["AB"][nb-1] if nb<st["nb"] else st["A3"]))
            s=A if abs(sc-1)<0.004 else A.resize((int(SD*sc),int(SD*sc)),Image.BICUBIC)
            s=s.rotate(rot,resample=Image.BICUBIC); px,py=int(round(pos[0]-s.width/2)),int(round(pos[1]-s.height/2))
            if K["ant"]<=t<K["hold"]+14: s=G.cutbelow(s.copy(),py)
            shadow(im,pos[0],760-120*st["i"],GY-pos[1]); im.alpha_composite(s,(px,py))
            tip=pos+np.array(rotv(tuple(tv*sc),rot)); body=pos+np.array(rotv(tuple((st["body"]-c)*PS*sc),rot))
        else:
            react=np.exp(-t/7.0)*np.cos(t/2.4) if t>=K["snap"] else 0
            ps=hc+np.array([0,-9*react]); s=st["A3"].rotate(drot+4*react,resample=Image.BICUBIC); shadow(im,ps[0],760-120*st["i"],GY-ps[1])
            if t<K["snap"]:   # still attached: the piece is the pretzel; show the unbroken state while it is twisted
                s0=st["A0"].rotate(drot+1.5*sm(t,0,K["snap"]),resample=Image.BICUBIC); put(im,s0,hc)
            else: put(im,s,ps)
            h=toS(p["home"])+dr; tipL=p["tip"]*PS; hov=np.array([ecx,SURF-tipL-34])
            rot=lerp(lerp(12*sm(t,K["snap"]-1,K["snap"]+3),th,a),up,m); sc=PS*lerp(1,1.34,m)*(1+0.04*pulse)
            pos=lerp(h+np.array([0,10])*sm(t,K["snap"],K["snap"]+4),hov,a)+np.array([0,-46*np.sin(np.pi*a)])+np.array([0,dipy(t)])
            mp=MOUTHP-np.array(rotv((p["u"][0]*tipL*sc/PS,p["u"][1]*tipL*sc/PS),up))
            pos=lerp(pos,mp,m)+np.array([0,-40*np.sin(np.pi*m)+12*pulse])
            spr_src=None if t<K["snap"] else (p["P"] if t<K["pl"]+2 else (p["C"] if nb==0 else (st["SB"][nb-1] if nb<st["nb"] else None)))
            co=rotv((p["cen"][0]*sc,p["cen"][1]*sc),rot)
            if spr_src is not None:
                s=spr(spr_src,sc,rot); px,py=int(round(pos[0]-co[0]-s.width/2)),int(round(pos[1]-co[1]-s.height/2))
                if K["ant"]<=t<K["hold"]+14: s=G.cutbelow(s,py)
                shadow(im,pos[0],260,GY-pos[1]); im.alpha_composite(s,(px,py))
            tip=pos+np.array(rotv((p["u"][0]*tipL*sc/PS,p["u"][1]*tipL*sc/PS),rot)); body=pos
            if record is not None and t==K["snap"]: record.append((f,tuple(h),4,100+k,0.4,0.5))
        tx,ty=tip
        if K["pl"]-1<=t<K["hold"]+10 and ty>SURF-6:
            hw=min(erx*0.8,(G.wd0/2+6) if st.get("first") else 54); ImageDraw.Draw(im).ellipse((tx-hw,SURF-11,tx+hw,SURF+11),fill=CHEESE)
        G.ripple(im,t-(K["pl"]-1),1.0); G.ripple(im,t-(K["lift"]+9),0.5)
        if K["hold"]<=t<K["lift"]+10:
            gap=SURF-ty+14; thin=1-sm(t,K["hold"]+8,K["lift"]+10)
            if gap>24 and thin>0.03: G.string(im,tx,ty,gap,thin)
        if K["lift"]+4<=t<K["bites"][0] and m<0.3:
            hl=int(lerp(104,50,sm(t,K["lift"]+4,K["mouth"]))*(1-3*m)); dd=drip.crop((0,0,drip.width,900)).resize((int(hl*0.7),hl),Image.LANCZOS); im.alpha_composite(dd,(int(tx-dd.width*0.48),int(ty-10)))
        if K["lift"]<=t<K["lift"]+10:
            q=(t-K["lift"])/10; put(im,spr(drop,0.2,0),(ecx+4,lerp(SURF-170,SURF-6,q*q)))
        if record is not None:
            for j,b in enumerate(K["bites"]):
                if t==b: record.append((f,tuple(lerp(tip,body,0.5*j/max(1,st["nb"]-1))),8 if j<st["nb"]-1 else 12,200+k*10+j,0.6,1.0))
        # closer framing on two of the dips
        if st["i"] in (1,3): zz=sm(t,K["hov"]-10,K["ant"])-sm(t,K["lift"]-4,K["mouth"]-2); cam["z"]+=0.24*zz; cam["c"]=lerp(cam["c"],np.array([ecx,SURF-250.0]),zz)
        cam["z"]*=1+0.012*max(0,pulse)
    im.alpha_composite(cupFront,(CX,CY)); crumbs_draw(over,f); im.alpha_composite(over)
    z=cam["z"]*(1+0.07*f/N); cx,cy=cam["c"]; w,h=W/z,H/z; x0=float(np.clip(cx-w/2,0,W-w)); y0=float(np.clip(cy-h/2,0,H-h))
    return im.convert("RGB").resize((W,H),Image.BICUBIC,box=(x0,y0,x0+w,y0+h))
# first pass over the timeline only to learn where each burst starts (positions depend on the motion)
rec=[]
def collect():
    global BURSTS_F
    real=G.put
    for st in STEPS:
        K=st["K"]
        for t in [K["snap"]]+K["bites"]: scene_light(st["start"]+t)
def scene_light(f):
    global put
    scene(f,rec)
if __name__=="__main__":
    collect(); BURSTS_F=sorted(set(rec)); print("bursts",len(BURSTS_F))
    sel=[int(a) for a in sys.argv[1:]]
    if sel:
        sh=Image.new("RGB",(len(sel)*270,480),"white")
        for i,f in enumerate(sel): sh.paste(scene(f).resize((270,480),Image.LANCZOS),(i*270,0))
        sh.save("sheet5.jpg",quality=86)
    else:
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","video.tmp.mp4"],stdin=subprocess.PIPE)
        for f in range(N): ff.stdin.write(scene(f).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace("video.tmp.mp4","video.mp4"); print("rendered",N)
