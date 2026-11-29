# Pass 4: motion as if a person is holding the pretzel: twist a piece off, dip with anticipation and settle, bring it toward the
# camera to eat it in several bites, crumbs fall and stay on the ground. Soft shadows, slow push-in, closer framing on two dips.
import numpy as np, json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import build3 as G
B=G.B; W,H,FPS=G.W,G.H,G.FPS; PS=G.PS; PIECES=G.PIECES; state=G.state; owner=G.owner; rotv=G.rotv; sm=G.sm; lerp=G.lerp; spr=G.spr; put=G.put
U="/mnt/user-data/uploads/"; _sheet=Image.open(U+"ab99c48b-image.png").convert("RGBA"); CS=440/588
CUPS=[_sheet.crop(b).resize((440,round(397*CS)),Image.LANCZOS) for b in [(118,66,706,463),(827,66,1415,463),(118,550,706,947),(827,550,1415,947)]]
cupS=CUPS[0]; CX=(W-440)//2; CY=1392
ecx,ecy,erx,ery=CX+296*CS,CY+73*CS,252*CS,52*CS            # the cup's opening (inner rim)
SURFS=[CY+82*CS,CY+107*CS,CY+120*CS]; HALFW=[230*CS,150*CS,84*CS]   # where a dipped end meets the cheese at each level, and how wide the cheese is there
_yy,_xx=np.mgrid[0:cupS.height,0:cupS.width]
_fm=(_yy+CY>ecy+ery*np.sqrt(np.clip(1-((_xx+CX-ecx)/erx)**2,0,1)))|(np.abs(_xx+CX-ecx)>erx)
def _front(c): f=c.copy(); f.putalpha(Image.fromarray((np.asarray(c.getchannel("A"))*_fm).astype(np.uint8))); return f
FRONTS=[_front(c) for c in CUPS]
_ds=Image.open(U+"07234e8c-image.png").convert("RGBA")
DR=[_ds.crop(b) for b in [(126,227,315,469),(555,181,745,530),(1022,110,1148,623),(1475,244,1596,467),(1921,323,2019,416)]]  # blob, bent, string, teardrop, ball
SD=G.SD; pad=G.pad; toS=G.toS; ORDER,MODES=G.ORDER,G.MODES; crumbs=G.crumbs; drip,drop=G.drip,G.drop; CHEESE=G.CHEESE
PK="/home/claude/pack/"
crumbs=[Image.open(PK+"sprites/crumbs/crumb-%02d.png"%i).convert("RGBA") for i in range(1,13)]          # the pack's 12 crumbs
BREAD=np.asarray(Image.open(PK+"materials/bread-crumb/base-color.png").convert("RGB")).astype(float)
CHED=np.asarray(Image.open(PK+"materials/cheddar-sauce/base-color.png").convert("RGB")).astype(float)
BITTEN=Image.open(PK+"sprites/pretzel/bitten.png").convert("RGBA")
# ---- opening dip aimed at the pack's real bite: turn the pretzel so the part that gets bitten is the part that gets dipped ----
_wa=np.asarray(B.whole); _ba=np.asarray(BITTEN); BITE=(_wa[...,3]>128)&(_ba[...,3]<128); _by,_bx=np.nonzero(BITE)
K0=int(np.bincount(owner[_by,_bx],minlength=5).argmax()); assert K0==ORDER[0],(K0,ORDER)
_bc=np.array([_bx.mean(),_by.mean()]); _v=_bc-G.C0; TH0=float(np.degrees(np.arctan2(_v[1],_v[0]))-90); TH0=((TH0+180)%360)-180
DV=np.array(rotv((0.0,1.0),-TH0)); PRn=(G.gx-G.C0[0])*DV[0]+(G.gy-G.C0[1])*DV[1]; QQn=-(G.gx-G.C0[0])*DV[1]+(G.gy-G.C0[1])*DV[0]
PRMAXn=PRn[G.allal].max(); DEPn=64/PS; _low=G.allal&(PRn>=PRMAXn-2); TIPn=np.array([G.gx[_low].mean(),G.gy[_low].mean()])
_zone=PRn>PRMAXn-DEPn+10*np.sin(QQn/31.0)+6*np.sin(QQn/13.0+1); WD0=float(np.ptp(QQn[G.allal&_zone]))*PS
_cm=ndimage.binary_dilation(G.allal&_zone,iterations=6)&_zone
_tex=CHED[G.gy%512,G.gx%512]; _edge=np.clip(1-(PRn-(PRMAXn-DEPn))/18,0,1)[...,None]; _rs=np.clip(ndimage.distance_transform_edt(_cm)[...,None]/14,0.55,1)
COATn=Image.fromarray(np.dstack([np.clip(_tex*(1-0.2*_edge)*(0.8+0.2*_rs),0,255),(ndimage.gaussian_filter(_cm.astype(float),1.5)*255)[...,None]]).astype(np.uint8))
print("opening: bite belongs to piece",K0,"turn %.0f deg, width in cheese %.0f px (cup opening %.0f)"%(TH0,WD0,2*252*CS))
GY=CY+cupS.height-10; MOUTHP=np.array([540.0,800.0]); MOUTHW=np.array([540.0,440.0])   # where the cheese end is held to be eaten (a piece / the pretzel)
def ragged(a,kill_line,proj,q,sel,seed):
    r=np.random.default_rng(seed); nz=ndimage.gaussian_filter1d(r.standard_normal(4000),3)*26
    line=kill_line+nz[(q+2000).astype(int).clip(0,3999)]+8*np.sin(q/11.0)
    a=a.copy(); kill=(proj>line)&sel; a[...,3]=np.where(kill,0,a[...,3]); rim=(proj>line-15)&sel&(a[...,3]>0)
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; bt=BREAD[(yy+seed*37)%512,(xx+seed*91)%512]
    for c in range(3): a[...,c]=np.where(rim,np.clip(bt[...,c]*1.04,0,255),a[...,c])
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
    lv=[0,0,1,1,2][i]
    st=dict(i=i,k=k,mode=mode,c=c,start=t0,lv=lv,surf=SURFS[lv],A0=pad(A0,c),A3=pad(state(rem|{k}),c),th=((p["dip"]+180)%360)-180,tipC=p["tipC"],body=p["mc"],plunge=88,nb=NB[i])
    if mode=="open":
        A1=A0.copy(); A1.alpha_composite(COATn)
        # bite 1 is the pack's photographed bite (any cheese left beside it stays on); bite 2 carries on along the same piece
        b1=BITTEN.copy(); cl=np.asarray(COATn).copy(); cl[...,3]=np.where(np.asarray(BITTEN)[...,3]>128,cl[...,3],0); b1.alpha_composite(Image.fromarray(cl))
        mcK=PIECES[k]["mc"]; ax=mcK-_bc; ax=ax/np.hypot(*ax); pk=((G.gx-_bc[0])*ax[0]+(G.gy-_bc[1])*ax[1]); far_=pk[G.allal&(owner==k)].max()
        b2=bite_canvases(b1,k,_bc,-ax,[-0.5*far_],40)[0]
        st.update(A1=pad(A1,c),AB=[pad(b1,c),pad(b2,c)],th=TH0,tipC=TIPn,body=_bc,plunge=64,first=True)
    elif mode=="whole":
        A1=A0.copy(); A1.alpha_composite(G.laycanvas(k,"CO"))
        cv=bite_canvases(A1,k,p["mc"],p["u"],[p["tip"]-fr*(p["tip"]-p["back"]) for fr in FR[NB[i]]],50+i)
        st.update(A1=pad(A1,c),AB=[pad(x,c) for x in cv])
    else: st["SB"]=bite_sprites(p,FR[NB[i]],60+i)
    # key frames (relative to the step start)
    off=0.0
    if mode!="open":
        depth=int(SURFS[lv]-(ecy-ery)+88)
        if mode=="piece":
            im_=spr(p["P"],PS,st["th"]); co_=rotv((p["cen"][0]*PS,p["cen"][1]*PS),st["th"]); tp=np.array([im_.width/2+co_[0],im_.height/2+co_[1]])+np.array(rotv(tuple(p["u"]*p["tip"]*PS),st["th"]))
        else:
            im_=st["A0"].rotate(st["th"],resample=Image.BICUBIC); tp=np.array([SD/2,SD/2])+np.array(rotv(tuple((st["tipC"]-c)*PS),st["th"]))
        al_=np.asarray(im_.getchannel("A"))[max(0,int(tp[1])-depth):int(tp[1])+1]>128; cols=np.nonzero(al_.any(0))[0]
        if len(cols): off=float(np.clip((cols.min()+cols.max())/2-tp[0],-70,70)); print("step",i,mode,"span in cup %d px, shifted %.0f px"%(cols.max()-cols.min(),-off))
    st["off"]=off
    K={}; K["snap"]=5 if mode=="piece" else 0; K["hov"]=K["snap"]+D(22); K["ant"]=K["hov"]+D(6); K["pl"]=K["ant"]+D(5); K["set"]=K["pl"]+D(7); K["hold"]=K["set"]+D(5)
    K["lift"]=K["hold"]+D(18); K["mouth"]=K["lift"]+D(17); gaps=[D(g) for g in ([13,16,11] if i%2==0 else [11,15,12])]
    K["bites"]=[K["mouth"]+4+sum(gaps[:j]) for j in range(NB[i])]; K["ret"]=K["bites"][-1]+D(9); K["end"]=K["ret"]+(D(15) if mode!="piece" else 2)
    st["K"]=K; STEPS.append(st)
    f=lambda key: t0+key
    if mode=="piece": EV.append((f(K["snap"]),"snap"))
    EV+=[(f(K["pl"]-1),"dip"),(f(K["hold"]+2),"stretch"),(f(K["lift"]+8),"plip")]+[(f(b),"crunch" if j<NB[i]-1 else "crunch2") for j,b in enumerate(K["bites"])]
    t0+=K["end"]
END=t0; N=END+66
LVCH=[(STEPS[1]['start']+STEPS[1]['K']['hold']+4,1),(STEPS[3]['start']+STEPS[3]['K']['hold']+4,2),(STEPS[4]['start']+STEPS[4]['K']['hold']+4,3)]
def cup_at(f):
    lv,mixv=0,0.0
    for f0,l in LVCH:
        if f>=f0+14: lv=l
        elif f>=f0: mixv=(f-f0)/14.0; break
    if mixv>0: return Image.blend(CUPS[lv],CUPS[lv+1],mixv),Image.blend(FRONTS[lv],FRONTS[lv+1],mixv)
    return CUPS[lv],FRONTS[lv]
json.dump(dict(N=N,FPS=FPS,events=EV),open("events.json","w")); print("frames",N,"steps",[(s["mode"],s["nb"],s["K"]["end"]) for s in STEPS])
easeback=lambda t: 1+2.2*(t-1)**3+1.2*(t-1)**2
def crumbs_draw(far,near,f):
    for (f0,at,n,seed,size,speed) in BURSTS_F:
        t=f-f0
        if t<0: continue
        r=np.random.default_rng(seed)
        for j in range(n):
            a=r.uniform(-0.9*np.pi,-0.1*np.pi); v=r.uniform(4,12)*speed; ci=int(r.integers(0,12)); s=size*r.uniform(0.6,1.3); spin=r.uniform(-14,14); d=r.uniform(-1,1); slide=r.uniform(-1,1)
            k=lerp(0.5,1.0,d+1) if d<0 else lerp(1.0,1.9,d)        # far crumbs small, near ones big
            gy=GY+(22*d if d<0 else 150*d*d+8)                      # and they land further up / further down the floor
            vx,vy=np.cos(a)*v*k*1.25,np.sin(a)*v*k; g=1.1*k
            tl=(-vy+np.sqrt(max(0,vy*vy+2*g*max(1,gy-at[1]))))/g; tt_=min(t,tl)
            x=at[0]+vx*tt_; y=at[1]+vy*tt_+0.5*g*tt_*tt_; layer=far if d<0 else near
            sp=spr(crumbs[ci],s*PS*k*1.15,spin*tt_)
            if d>0.55: sp=sp.filter(ImageFilter.GaussianBlur(0.6+3.2*(d-0.55)))   # the nearest are a little out of focus
            if t>=tl:
                y=gy; x+=slide*6*(1-np.exp(-(t-tl)/5)); w=sp.width*0.55
                sh=Image.new("RGBA",(int(w*2+24),26),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((12,8,12+2*w,18),fill=(60,40,20,60)); layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)),(int(x-sh.width/2),int(y+sp.height*0.32-13))) if 0<x-sh.width/2<W-sh.width and y<H-40 else None
            if -60<x<W+60 and y<H+60: put(layer,sp,(x,y)) if 0<=x-sp.width/2 and x+sp.width/2<W and y+sp.height/2<H and y-sp.height/2>=0 else None
BURSTS_F=[]
def shadow(im,x,wid,height):
    k=float(np.clip(1-height/1400,0.25,1)); w=int(wid*0.55*(0.6+0.4*k)); o=Image.new("RGBA",(w*2+120,150),(0,0,0,0))
    ImageDraw.Draw(o).ellipse((60,50,60+2*w,100),fill=(60,40,20,int(34*k))); im.alpha_composite(o.filter(ImageFilter.GaussianBlur(18)),(int(x-o.width/2),int(GY-60)))
BG=Image.new("RGBA",(W,H),(255,255,255,255)); o=Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(o).ellipse((ecx-250,GY-20,ecx+250,GY+34),fill=(70,50,30,95)); BG.alpha_composite(o.filter(ImageFilter.GaussianBlur(16)))
def cutbelow(s,py,surf):
    cutr=int(surf-py)
    if cutr<s.height: al=np.asarray(s.getchannel("A")).copy(); al[max(0,cutr):]=0; s.putalpha(Image.fromarray(al))
    return s
def ripple(im,q,scale,surf,hw):
    if not (0<=q<24): return
    rr=(40+q*7)*scale
    if rr>hw*0.92: return
    o=Image.new("RGBA",(int(2*erx)+40,int(2*ery)+60),(0,0,0,0)); d=ImageDraw.Draw(o); cx,cy=o.width/2,o.height/2+(surf-ecy)
    d.ellipse((cx-rr,cy-rr*0.2,cx+rr,cy+rr*0.2),outline=(255,226,150,int(120*(1-q/24))),width=6)
    d.ellipse((cx-rr*0.9,cy-rr*0.18+4,cx+rr*0.9,cy+rr*0.18+4),outline=(205,120,10,int(70*(1-q/24))),width=5)
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(2.5)),(int(ecx-o.width/2),int(ecy-o.height/2)))
def drips(im,tx,ty,t,K,surf):
    # the supplied drip stages: blob -> bent -> long string -> lets go (teardrop, then a ball) while a blob shrinks on the pretzel
    gap=surf-ty; snapf=K["lift"]+1
    def hang(spr_i,hgt,wk=1.0,op=1.0):
        d=DR[spr_i]; w=max(8,int(d.width*hgt/d.height*wk)); dd=d.resize((w,max(8,int(hgt))),Image.LANCZOS)
        if op<0.999: dd.putalpha(dd.getchannel("A").point(lambda v: int(v*op)))
        im.alpha_composite(dd,(int(tx-w/2),int(ty-14))) if 0<=tx-w/2 and tx+w/2<W and ty-14>=0 and ty-14+dd.height<H else None
    if K["hold"]<=t<snapf and gap>10:
        wC=min(1.6,330/max(gap,1))*lerp(1.0,0.55,sm(t,K["hold"]+8,snapf)); a01=sm(gap,56,92); a12=sm(gap,128,176)
        if a01<1: hang(0,gap+22,0.9,1-a01)
        if a01>0 and a12<1: hang(1,gap+20,0.8,min(a01,1-a12) if a12>0 else a01)
        if a12>0: hang(2,gap+22,wC,a12)
    elif snapf<=t<K["bites"][0]:
        m=sm(t,K["lift"],K["mouth"])
        if m<0.1: hang(0,lerp(96,40,sm(t,snapf,snapf+12)),0.8,(1-10*m)*(1-0.5*sm(t,snapf+6,snapf+16)))
        q=(t-snapf)/11.0
        if q<1:
            y0=ty+90; yd=lerp(y0,surf-8,q*q); d=DR[3] if q<0.6 else DR[4]; hgt=54 if q<0.6 else 30; dd=d.resize((int(d.width*hgt/d.height),hgt),Image.LANCZOS)
            sx=lerp(tx,ecx,0.5); im.alpha_composite(dd,(int(sx-dd.width/2),int(yd-hgt))) if 0<=sx-dd.width/2<W-dd.width and 0<=yd-hgt<H-hgt else None
def hold(f):   # the small drift of a hand-held thing
    return np.array([2.5*np.sin(f/23.0)+1.5*np.sin(f/9.1+1),3.0*np.sin(f/17.0+2)]), 0.7*np.sin(f/29.0)
def scene(f, record=None):
    im=BG.copy(); over=Image.new("RGBA",(W,H),(0,0,0,0)); far=Image.new("RGBA",(W,H),(0,0,0,0)); dr,drot=hold(f)
    crumbs_draw(far,over,f); im.alpha_composite(far); cupL,frontL=cup_at(f); im.alpha_composite(cupL,(CX,CY)); SURF=SURFS[0]
    e=sm(f,0,30); oy=lerp(-1050,0,min(1,easeback(e))) if f<30 else 0
    cur=None
    for st in STEPS:
        if f>=st["start"]: cur=st
    cam=dict(z=1.0,c=np.array([540.0,1000.0])); focus=None
    if cur is None:
        st=STEPS[0]; pos=toS(st["c"])+dr+(0,oy); s=st["A0"].rotate(drot,resample=Image.BICUBIC); shadow(im,pos[0],860,GY-pos[1]); put(im,s,pos)
    elif f<END:
        st=cur; K=st["K"]; k=st["k"]; p=PIECES[k]; c=st["c"]; t=f-st["start"]; hc=toS(c)+dr; th=st["th"]; PL=st["plunge"]; SURF=st["surf"]; up=th-180 if th>0 else th+180   # turned back round: cheese end up, toward the eater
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
            hv=np.array([ecx-st["off"],SURF-34])-np.array(rotv(tuple(tv),th))
            pos=lerp(hc,hv,sm(t,0,K["hov"]))+np.array([0,dipy(t)])
            sc=lerp(1,1.05,m)*(1+0.03*pulse)
            mp=MOUTHW-np.array(rotv(tuple(tv*sc),up)); mp[0]=float(np.clip(mp[0],480,600)); mp[1]=max(mp[1],470.0); arc=np.array([0,-40*np.sin(np.pi*m)])
            pos=lerp(pos,mp,m)+arc+np.array([0,10*pulse]); pos=lerp(pos,hc,ret); sc=lerp(sc,1,ret)
            A=st["A0"] if t<K["pl"]+2 else (st["A1"] if nb==0 else (st["AB"][nb-1] if nb<st["nb"] else st["A3"]))
            s=A if abs(sc-1)<0.004 else A.resize((int(SD*sc),int(SD*sc)),Image.BICUBIC)
            s=s.rotate(rot,resample=Image.BICUBIC); px,py=int(round(pos[0]-s.width/2)),int(round(pos[1]-s.height/2))
            if K["ant"]<=t<K["hold"]+14: s=cutbelow(s.copy(),py,SURF)
            tip=pos+np.array(rotv(tuple(tv*sc),rot)); body=pos+np.array(rotv(tuple((st["body"]-c)*PS*sc),rot))
            shadow(im,pos[0],760-120*st["i"],GY-pos[1]); drips(im,tip[0],tip[1],t,K,SURF); im.alpha_composite(s,(px,py))
        else:
            react=np.exp(-t/7.0)*np.cos(t/2.4) if t>=K["snap"] else 0
            ps=hc+np.array([0,-9*react]); s=st["A3"].rotate(drot+4*react,resample=Image.BICUBIC); shadow(im,ps[0],760-120*st["i"],GY-ps[1])
            if t<K["snap"]:   # still attached: the piece is the pretzel; show the unbroken state while it is twisted
                s0=st["A0"].rotate(drot+1.5*sm(t,0,K["snap"]),resample=Image.BICUBIC); put(im,s0,hc)
            else: put(im,s,ps)
            h=toS(p["home"])+dr; tipL=p["tip"]*PS; hov=np.array([ecx-st["off"],SURF-tipL-34])
            rot=lerp(lerp(12*sm(t,K["snap"]-1,K["snap"]+3),th,a),up,m); sc=PS*lerp(1,1.34,m)*(1+0.04*pulse)
            pos=lerp(h+np.array([0,10])*sm(t,K["snap"],K["snap"]+4),hov,a)+np.array([0,-46*np.sin(np.pi*a)])+np.array([0,dipy(t)])
            mp=MOUTHP-np.array(rotv((p["u"][0]*tipL*sc/PS,p["u"][1]*tipL*sc/PS),up))
            pos=lerp(pos,mp,m)+np.array([0,-40*np.sin(np.pi*m)+12*pulse])
            spr_src=None if t<K["snap"] else (p["P"] if t<K["pl"]+2 else (p["C"] if nb==0 else (st["SB"][nb-1] if nb<st["nb"] else None)))
            co=rotv((p["cen"][0]*sc,p["cen"][1]*sc),rot)
            tip=pos+np.array(rotv((p["u"][0]*tipL*sc/PS,p["u"][1]*tipL*sc/PS),rot)); body=pos
            if spr_src is not None:
                s=spr(spr_src,sc,rot); px,py=int(round(pos[0]-co[0]-s.width/2)),int(round(pos[1]-co[1]-s.height/2))
                if K["ant"]<=t<K["hold"]+14: s=cutbelow(s,py,SURF)
                shadow(im,pos[0],260,GY-pos[1]); drips(im,tip[0],tip[1],t,K,SURF); im.alpha_composite(s,(px,py))
            if record is not None and t==K["snap"]: record.append((f,tuple(h),3,100+k,0.4,0.5))
        tx,ty=tip
        hwL=HALFW[st["lv"]]
        if K["pl"]-1<=t<K["hold"]+10 and ty>SURF-6:
            hw=min(hwL*0.8,(WD0/2+6) if st.get("first") else 50); ImageDraw.Draw(im).ellipse((tx-hw,SURF-6,tx+hw,SURF+6),fill=CHEESE)
        ripple(im,t-(K["pl"]-1),1.0,SURF,hwL); ripple(im,t-(K["lift"]+11),0.5,SURF,hwL)
        if record is not None:
            for j,b in enumerate(K["bites"]):
                if t==b: record.append((f,tuple(lerp(tip,body,0.5*j/max(1,st["nb"]-1))),5 if j<st["nb"]-1 else 8,200+k*10+j,0.6,1.0))
        # closer framing on two of the dips
        if st["i"] in (1,3): zz=sm(t,K["hov"]-10,K["ant"])-sm(t,K["lift"]-4,K["mouth"]-2); cam["z"]+=0.24*zz; cam["c"]=lerp(cam["c"],np.array([ecx,SURF-250.0]),zz)
        cam["z"]*=1+0.012*max(0,pulse)
    im.alpha_composite(frontL,(CX,CY)); im.alpha_composite(over)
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
        sh.save("sheet8.jpg",quality=86)
    else:
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","video.tmp.mp4"],stdin=subprocess.PIPE)
        for f in range(N): ff.stdin.write(scene(f).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace("video.tmp.mp4","video.mp4"); print("rendered",N)
