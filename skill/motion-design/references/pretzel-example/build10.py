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
SURFS=[CY+82*CS,CY+131*CS,CY+160*CS]; HALFW=[230*CS,150*CS,84*CS]   # where a dipped end meets the cheese at each level, and how wide the cheese is there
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
GY=CY+cupS.height-31; MOUTHP=np.array([540.0,800.0]); MOUTHW=np.array([540.0,440.0])   # where the cheese end is held to be eaten (a piece / the pretzel)
def ragged(a,kill_line,proj,q,sel,seed):
    # one concave bite: an arc across the piece with two shallow scallops and a little roughness, soft bread behind it
    r=np.random.default_rng(seed); a=a.copy(); solid=sel&(a[...,3]>128); near=solid&(np.abs(proj-kill_line)<40)
    if near.sum()<50: near=solid
    qc=float(q[near].mean()); hw=max(30.0,float(np.ptp(q[near]))/2)
    nz=ndimage.gaussian_filter1d(r.standard_normal(4000),9)*14; u=np.clip((q-qc)/hw,-1.3,1.3)
    line=kill_line-0.42*hw*(1-u*u)-5*np.cos(u*np.pi*2.0+r.uniform(0,6))+nz[(q+2000).astype(int).clip(0,3999)]
    kill=(proj>line)&sel; a[...,3]=np.where(kill,0,a[...,3])
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; bt=BREAD[(yy+seed*37)%512,(xx+seed*91)%512]
    w=np.clip(1-(line-proj)/24.0,0,1)*sel*(a[...,3]>0); w=w*w*(3-2*w)
    shade=(0.86+0.14*np.clip((line-proj)/24.0,0,1))[...,None]
    a[...,:3]=(a[...,:3]*(1-w[...,None])+bt*shade*w[...,None]).astype(np.uint8)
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
MOUTHP=np.array([540.0,800.0]); MOUTHW=np.array([540.0,440.0])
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
        hug=ndimage.binary_dilation(np.asarray(A0.getchannel("A"))>128,iterations=7); co=np.asarray(G.laycanvas(k,"CO")).copy(); co[...,3]=np.where(hug,co[...,3],0)
        A1u=A0.copy(); A1u.alpha_composite(Image.fromarray(co)); st["A1u"]=pad(A1u,c)
        cv=bite_canvases(A1u,k,p["mc"],p["u"],[p["tip"]-fr*(p["tip"]-p["back"]) for fr in FR[NB[i]]],50+i)
        st.update(A1=pad(A1,c),AB=[pad(x,c) for x in cv])
    else:
        if "CU" not in p:
            hug=ndimage.binary_dilation(np.asarray(p["P"].getchannel("A"))>128,iterations=7); cu=np.asarray(p["C"]).copy(); cu[...,3]=np.where(hug,cu[...,3],0); p["CU"]=Image.fromarray(cu)
        keepC=p["C"]; p["C"]=p["CU"]; st["SB"]=bite_sprites(p,FR[NB[i]],60+i); p["C"]=keepC
    # key frames (relative to the step start)
    def fit(dth):
        rot=st["th"]+dth
        if mode=="piece":
            im_=spr(p["P"],PS,rot); co_=rotv((p["cen"][0]*PS,p["cen"][1]*PS),rot); ref=np.array([im_.width/2+co_[0],im_.height/2+co_[1]])
        else:
            im_=st["A0"].rotate(rot,resample=Image.BICUBIC); ref=np.array([SD/2,SD/2])
        al_=np.asarray(im_.getchannel("A"))>128; rows=np.nonzero(al_.any(1))[0]; low=rows.max(); lx=np.nonzero(al_[max(0,low-6):low+1].any(0))[0]; lowp=np.array([lx.mean(),float(low)])
        want=min(SURFS[lv]+[72,46,30][lv],CY+(397-34)*CS)-ecy                      # how far below the rim plane the end must go
        best=None
        for depth in [want,want*0.8,want*0.6,max(16.0,want*0.4)]:
            band=al_[max(0,int(low-depth)):low+1]; cols=np.nonzero(band.any(0))[0]; span=cols.max()-cols.min()
            if span<=2*(RIN_-14): best=(depth,span,(cols.min()+cols.max())/2); break
        return rot,ref,lowp,best,want
    RIN_=252*CS; cand=None
    for dth in [0,-8,8,-16,16,-24,24,-34,34,-46,46]:
        rot,ref,lowp,best,want=fit(dth)
        if best and (cand is None or best[0]>cand[3][0]+1): cand=(rot,ref,lowp,best,want)
        if best and best[0]>=want-0.5: break
    rot,ref,lowp,best,want=cand if cand else fit(0)
    depth,span,mid_=best if best else (16.0,0,lowp[0])
    st["drot"]=float(rot); st["tipS"]=np.array(rotv(tuple(lowp-ref),-rot)); st["dipx"]=float(ecx-(mid_-lowp[0])); st["hovy"]=float(ecy-ery-44); st["PL"]=float(ecy+depth-st["hovy"]); st["wsurf"]=float(span)
    print("step",i,mode,"turn %.0f (asked %.0f), goes %.0f px below the rim plane of %.0f wanted, %d px wide in a %d px opening"%(rot,st["th"],depth,want,span,2*RIN_))
    K={}; K["snap"]=5 if mode=="piece" else 0; K["hov"]=K["snap"]+D(22); K["ant"]=K["hov"]+D(6); K["pl"]=K["ant"]+D(5); K["set"]=K["pl"]+D(7); K["hold"]=K["set"]+D(5)
    K["lift"]=K["hold"]+D(18); K["mouth"]=K["lift"]+D(17); gaps=[D(g) for g in ([13,16,11] if i%2==0 else [11,15,12])]
    K["bites"]=[K["mouth"]+4+sum(gaps[:j]) for j in range(NB[i])]; K["ret"]=K["bites"][-1]+D(9); K["end"]=K["ret"]+(D(15) if mode!="piece" else 2)
    st["K"]=K; STEPS.append(st)
    f=lambda key: t0+key
    if mode=="piece": EV.append((f(K["snap"]),"snap"))
    EV+=[(f(K["pl"]+7),"plip"),(f(K["pl"]+11),"plip"),(f(K["pl"]-1),"dip"),(f(K["hold"]+2),"stretch"),(f(K["lift"]+8),"plip")]+[(f(b),"crunch" if j<NB[i]-1 else "crunch2") for j,b in enumerate(K["bites"])]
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
# ================= the space as a volume =================
# World: X right, Y up, Z toward the camera, origin on the floor under the cup. The camera looks slightly down (the angle is
# read off the cup photo: its round opening appears 0.206 as tall as it is wide), so the floor recedes upward on screen.
SINP=52/252.0; COSP=float(np.sqrt(1-SINP**2)); DCAM=2600.0; RB=150.0; RIN=erx; YRIM=(GY-ecy)/COSP
def kz(Z): return DCAM/(DCAM-Z)
def P3(X,Y,Z): k=kz(Z); return np.array([ecx+X*k, GY-k*(Y*COSP-Z*SINP)]),k
def to_world(sx,sy): return sx-ecx,(GY-sy)/COSP          # a flat screen position read as a point in the Z=0 plane
LX,LZ=0.03,-0.07                                          # the light: shadows fall a little right and away from the camera
def ground_shadow(im,X,Y,Z,width,strength=1.0):
    X,Y,Z,width=float(X),float(Y),float(Z),float(width)
    (sx,sy),k=P3(X+Y*LX,0,Z+Y*LZ); fade=float(np.clip(1-Y/1500.0,0.18,1)); rx=width*0.5*k*(0.8+0.2*fade); ry=max(5,rx*SINP*1.2); bl=12+Y/28.0
    w,h=int(rx*2+6*bl+8),int(ry*2+6*bl+8); o=Image.new("RGBA",(w,h),(0,0,0,0)); ImageDraw.Draw(o).ellipse((w/2-rx,h/2-ry,w/2+rx,h/2+ry),fill=(70,52,34,int(46*fade*strength)))
    o=o.filter(ImageFilter.GaussianBlur(float(bl))); x0,y0=int(sx-w/2),int(sy-h/2)
    if x0<W and y0<H and x0+w>0 and y0+h>0: im.alpha_composite(o.crop((max(0,-x0),max(0,-y0),min(w,W-x0),min(h,H-y0))),(max(0,x0),max(0,y0)))
BG=Image.new("RGBA",(W,H),(255,255,255,255))
def _ell(im,X,Z,rx,alpha,blur):
    (sx,sy),k=P3(X,0,Z); rx*=k; ry=rx*SINP; w,h=int(2*rx+8*blur+8),int(2*ry+8*blur+8); o=Image.new("RGBA",(w,h),(0,0,0,0))
    ImageDraw.Draw(o).ellipse((w/2-rx,h/2-ry,w/2+rx,h/2+ry),fill=(66,48,30,alpha)); im.alpha_composite(o.filter(ImageFilter.GaussianBlur(blur)),(int(sx-w/2),int(sy-h/2)))
_ell(BG,8,-10,RB*1.75,40,30); _ell(BG,3,-3,RB*1.22,70,12); _ell(BG,0,0,RB*1.04,170,4)   # the cup rests on the floor: soft spread, closer shade, dark contact line
def paste(im,sp,cx,cy):
    x0,y0=int(round(cx-sp.width/2)),int(round(cy-sp.height/2))
    if x0>=W or y0>=H or x0+sp.width<=0 or y0+sp.height<=0: return
    im.alpha_composite(sp.crop((max(0,-x0),max(0,-y0),min(sp.width,W-x0),min(sp.height,H-y0))),(max(0,x0),max(0,y0)))
BURSTS_F=[]
_CRV={}
def crumb_variant(ci,fh,fv):
    key=(ci,fh,fv)
    if key not in _CRV:
        c=crumbs[ci]
        if fh: c=c.transpose(Image.FLIP_LEFT_RIGHT)
        if fv: c=c.transpose(Image.FLIP_TOP_BOTTOM)
        _CRV[key]=c
    return _CRV[key]
def crumbs_draw(ground,far,near,f):
    # every crumb is a small body in the volume: thrown from where the bite happened, tumbles, and comes to rest on the floor
    for (f0,o,n,seed,size) in BURSTS_F:
        t=f-f0
        if t<0: continue
        r=np.random.default_rng(seed); X0,Y0=to_world(o[0],o[1]); Z0=o[2]
        for j in range(n):
            vx,vy,vz=r.uniform(-7,7),r.uniform(1,8),r.uniform(-11,3.5); ci=int(r.integers(0,12)); sz=size*float(np.exp(r.uniform(np.log(0.32),np.log(1.5)))); spin=r.uniform(-22,22); g=0.95
            fh,fv,rest=bool(r.integers(0,2)),bool(r.integers(0,2)),r.uniform(0,360)
            tl=(vy+np.sqrt(vy*vy+2*g*max(Y0,1)))/g
            if Y0>YRIM:
                tr=(vy+np.sqrt(vy*vy+2*g*(Y0-YRIM)))/g; xr,zr=X0+vx*tr,Z0+vz*tr
                if xr*xr+zr*zr<(RIN-6)**2:
                    if t>=tr: continue
                    tl=tr
            tt_=min(t,tl); X,Z=X0+vx*tt_,Z0+vz*tt_; Y=max(0.0,Y0+vy*tt_-0.5*g*tt_*tt_)
            landed=t>=tl
            if landed:
                Y=0.0; d=np.hypot(X,Z)
                if d<RB+16: X,Z=X*(RB+16)/max(d,1),Z*(RB+16)/max(d,1)
            (sx,sy),k=P3(X,Y,Z); ang=rest+spin*(tl-tt_); base=crumb_variant(ci,fh,fv); sp=spr(relit(base,ang),sz*PS*k,ang)
            bb=sp.getbbox()
            if bb is None: continue
            sp=sp.crop(bb)                                  # trim empty margins so the crumb's real underside meets the floor
            if landed:
                rx=sp.width*0.36; ry=max(1.5,rx*0.24); o2=Image.new("RGBA",(int(rx*2+14),int(ry*2+14)),(0,0,0,0)); ImageDraw.Draw(o2).ellipse((7,7,7+2*rx,7+2*ry),fill=(66,48,30,120))
                paste(ground,o2.filter(ImageFilter.GaussianBlur(1.5)),sx+1,sy+sp.height*0.02)
            paste(far if Z<0 else near,sp,sx,sy-sp.height*0.46)             # rests on the floor at its contact point
# ---- cheese that moves: splash droplets with strings, drops that land as splats ----
CHZ_F=[]; CHEESE2=(238,150,22,255)
def cheese_draw(ground,mid,near,f):
    for (f0,o,n,seed,kind) in CHZ_F:
        t=f-f0
        if t<0: continue
        r=np.random.default_rng(seed); X0,Y0=to_world(o[0],o[1]); Z0=o[2]
        for j in range(n):
            if kind=="splash": vx,vy,vz=r.uniform(-5.5,5.5),r.uniform(6,12.5),r.uniform(-3.5,5.5)
            else: vx,vy,vz=r.uniform(-1.2,1.2),r.uniform(-1,1.5),r.uniform(-1,1.5)
            size=r.uniform(20,40)*(1.0 if kind=="splash" else 1.2); g=0.95; sq=r.uniform(0.8,1.25)
            tl=(vy+np.sqrt(vy*vy+2*g*max(Y0,1)))/g; incup=False
            if Y0>YRIM-12:
                tr=(vy+np.sqrt(max(0,vy*vy+2*g*(Y0-YRIM+12))))/g; xr,zr=X0+vx*tr,Z0+vz*tr
                if xr*xr+zr*zr<(RIN-4)**2: tl=tr; incup=True
            if t>=tl and incup: continue
            tt_=min(t,tl); X,Z=X0+vx*tt_,Z0+vz*tt_; Y=max(0.0,Y0+vy*tt_-0.5*g*tt_*tt_); (sx,sy),k=P3(X,Y,Z)
            layer=near if Z>RIN*0.5 or (kind!="splash") else mid
            if t<tl:
                vyn=vy-g*tt_; ang=float(np.degrees(np.arctan2(vx,-vyn)))    # the round end leads, the tail trails
                d=DR[3]; hgt=size*k*(1+0.02*abs(vyn)); dd=d.resize((max(4,int(d.width*hgt/d.height)),max(6,int(hgt))),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC)
                if kind=="splash" and t<9:                  # a string still joins it to the surface for a moment
                    (ox,oy),_=P3(X0,Y0,Z0); pts=[]
                    for u in np.linspace(0,1,9): pts.append((lerp(ox,sx,u),lerp(oy,sy,u)+14*np.sin(np.pi*u)*(t/9.0)))
                    lyr=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(lyr).line(pts,fill=CHEESE2[:3]+(int(255*(1-t/9.0)),),width=max(2,int(6*(1-t/10.0))),joint="curve"); layer.alpha_composite(lyr)
                paste(layer,dd,sx,sy)
            else:
                d=np.hypot(X,Z)
                if d<RB+18: X,Z=X*(RB+18)/max(d,1),Z*(RB+18)/max(d,1); (sx,sy),k=P3(X,0,Z)
                grow=min(1.0,(t-tl)/4.0); w=size*1.15*k*sq*(0.6+0.4*grow); h=max(3,w*0.34)
                sp_=DR[4].resize((max(4,int(w)),max(3,int(h))),Image.LANCZOS)
                o2=Image.new("RGBA",(int(w+12),int(h+10)),(0,0,0,0)); ImageDraw.Draw(o2).ellipse((6,5,6+w,5+h),fill=(66,48,30,90)); paste(ground,o2.filter(ImageFilter.GaussianBlur(1.6)),sx+1,sy+1.5)
                paste(ground,sp_,sx,sy)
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
    gap=surf-ty; snapf=K["lift"]+1; tx0=tx; nonlocal_tx=[tx]
    surf_vis=min(surf,ecy+ery*0.6)
    def hang(spr_i,hgt,wk=1.0,op=1.0,xo=0.0):
        d=DR[spr_i]; w=max(6,int(d.width*hgt/d.height*wk)); dd=d.resize((w,max(8,int(hgt))),Image.LANCZOS); nonlocal_tx[0]=tx0+xo
        if op<0.999: dd.putalpha(dd.getchannel("A").point(lambda v: int(v*op)))
        paste(im,dd,nonlocal_tx[0],ty-14+dd.height/2)
    if K["hold"]<=t<snapf and gap>10:
        wC=min(1.6,330/max(gap,1))*lerp(1.0,0.55,sm(t,K["hold"]+8,snapf)); a01=sm(gap,56,92); a12=sm(gap,128,176)
        if a01<1: hang(0,gap+22,0.9,1-a01)
        if a01>0 and a12<1: hang(1,gap+20,0.8,min(a01,1-a12) if a12>0 else a01)
        if a12>0: hang(2,gap+22,wC,a12)
        for jx,(xo,g0,g1) in enumerate([(-26,34,150),(30,50,215),(-9,90,250)]):      # thinner strands that let go one after another
            if g0<gap<g1: hang(2,gap+18,0.5*min(1.5,300/max(gap,1)),0.95*(1-sm(gap,g1-26,g1)),xo+5*np.sin(t*0.7+jx*2))
    elif snapf<=t<K["bites"][0]:
        m=sm(t,K["lift"],K["mouth"])
        if m<0.1: hang(0,lerp(96,40,sm(t,snapf,snapf+12)),0.8,(1-10*m)*(1-0.5*sm(t,snapf+6,snapf+16)))
        q=(t-snapf)/11.0
        if q<1:
            y0=ty+90; yd=lerp(y0,surf-8,q*q); d=DR[3] if q<0.6 else DR[4]; hgt=54 if q<0.6 else 30; dd=d.resize((int(d.width*hgt/d.height),hgt),Image.LANCZOS)
            sx=lerp(tx,ecx,0.5); im.alpha_composite(dd,(int(sx-dd.width/2),int(yd-hgt))) if 0<=sx-dd.width/2<W-dd.width and 0<=yd-hgt<H-hgt else None
def hold(f):   # the small drift of a hand-held thing
    return np.array([2.5*np.sin(f/23.0)+1.5*np.sin(f/9.1+1),3.0*np.sin(f/17.0+2)]), 0.7*np.sin(f/29.0)
_CRR=np.asarray(Image.open(PK+"materials/pretzel-crust/roughness.png").convert("L")).astype(np.float32)/255.0
_CRN=np.asarray(Image.open(PK+"materials/pretzel-crust/normal-opengl.png").convert("RGB")).astype(np.float32)/127.5-1.0
LW=np.array([-0.20,-0.74,0.64]); LW=LW/np.linalg.norm(LW)        # the light: upper left, in front (the same one the floor shadows use)
_NC={}
def normals(img):
    # shape normals by inflating the silhouette into a rounded body, plus the pack's crust normal map for surface grain
    key=id(img)
    if key in _NC: return _NC[key]
    al=np.asarray(img.getchannel("A"))>128; ys,xs=np.nonzero(al)
    if len(ys)==0: _NC[key]=None; return None
    y0,y1,x0,x1=max(0,ys.min()-3),ys.max()+4,max(0,xs.min()-3),xs.max()+4; m=al[y0:y1,x0:x1]
    d=ndimage.distance_transform_edt(m); R=max(8.0,float(d.max())*0.95); u=np.clip(d/R,0,1); hgt=ndimage.gaussian_filter(np.sqrt(np.clip(1-(1-u)**2,0,1))*R,2.0)
    gy,gx=np.gradient(hgt); yy,xx=np.mgrid[y0:y1,x0:x1]; dn=_CRN[yy%512,xx%512]
    nx=-gx*0.9+0.16*dn[...,0]; ny=-gy*0.9-0.16*dn[...,1]; nz=np.ones_like(nx); l=np.sqrt(nx*nx+ny*ny+nz*nz)
    _NC[key]=((y0,y1,x0,x1),(nx/l).astype(np.float32),(ny/l).astype(np.float32),(nz/l).astype(np.float32),(1.6*(1-_CRR[yy%512,xx%512])).astype(np.float32)); return _NC[key]
def relit(img,rot):
    # the photos carry their own light from the upper left; divide that out for the turned sprite and put the world light back
    N=normals(img)
    if N is None or abs(rot)<1.0: return img
    (y0,y1,x0,x1),nx,ny,nz,gloss=N; lx,ly=rotv((LW[0],LW[1]),-rot); A_,KD=0.7,0.45
    new=np.maximum(0,nx*lx+ny*ly+nz*LW[2]); old=np.maximum(0,nx*LW[0]+ny*LW[1]+nz*LW[2])
    fct=np.clip((A_+KD*new)/(A_+KD*old),0.74,1.2)
    hx,hy,hz=lx,ly,LW[2]+1.0; hl=np.sqrt(hx*hx+hy*hy+hz*hz); spec=np.maximum(0,(nx*hx+ny*hy+nz*hz)/hl)**36*9.0*gloss
    a=np.asarray(img).copy(); reg=a[y0:y1,x0:x1,:3].astype(np.float32)*fct[...,None]+spec[...,None]; a[y0:y1,x0:x1,:3]=np.clip(reg,0,255).astype(np.uint8)
    return Image.fromarray(a)
PLF=[st["start"]+st["K"]["pl"] for st in STEPS]
_wy0,_wy1,_wx0,_wx1=int(21*CS)-2,int(125*CS)+2,int(44*CS)-2,int(548*CS)+2
_wm=Image.new("L",(_wx1-_wx0,_wy1-_wy0),0); ImageDraw.Draw(_wm).ellipse((ecx-CX-erx-_wx0+3,ecy-CY-ery-_wy0+3,ecx-CX+erx-_wx0-3,ecy-CY+ery-_wy0-3),fill=255); _wm=_wm.filter(ImageFilter.GaussianBlur(1.5))
def wobble(cup,f):
    # the cheese surface heaves after each plunge and settles
    q=min([f-p_ for p_ in PLF if f>=p_],default=99)
    if q>34: return cup
    a=0.09*np.exp(-q/9.0)*np.sin(q*0.8); cup=cup.copy(); reg=cup.crop((_wx0,_wy0,_wx1,_wy1)); h2=max(4,int(round(reg.height*(1+a)))); sh_=int(4*np.exp(-q/9.0)*np.sin(q*0.55))
    r2=reg.resize((reg.width,h2),Image.BICUBIC); canvas=reg.copy(); canvas.paste(r2.crop((0,max(0,h2-reg.height),reg.width,h2)) if h2>=reg.height else r2,(sh_,0 if h2>=reg.height else reg.height-h2))
    cup.paste(canvas,(_wx0,_wy0),_wm); return cup
rec2=[]
ZEAT=360.0   # how far toward the camera food is brought to be eaten
def scene(f, record=None):
    im=BG.copy(); grd=Image.new("RGBA",(W,H),(0,0,0,0)); far=Image.new("RGBA",(W,H),(0,0,0,0)); mid=Image.new("RGBA",(W,H),(0,0,0,0)); near=Image.new("RGBA",(W,H),(0,0,0,0)); dr,drot=hold(f)
    crumbs_draw(grd,far,near,f); cheese_draw(grd,mid,near,f); cupL,frontL=cup_at(f); cupL=wobble(cupL,f)
    e=sm(f,0,30); oy=lerp(-1050,0,min(1,easeback(e))) if f<30 else 0
    cur=None
    for st in STEPS:
        if f>=st["start"]: cur=st
    cam=dict(z=1.0,c=np.array([540.0,1000.0]))
    def place(layer,img,flat,Z,width):
        X,Y=to_world(flat[0],flat[1]); (sx,sy),k=P3(X,Y,Z); ground_shadow(grd,X,Y,Z,width*k)
        return (sx,sy),k
    if cur is None:
        st=STEPS[0]; flat=toS(st["c"])+dr+(0,oy); (sx,sy),k=place(mid,None,flat,0,820); paste(mid,st["A0"].rotate(drot,resample=Image.BICUBIC),sx,sy)
    elif f<END:
        st=cur; K=st["K"]; k_=st["k"]; p=PIECES[k_]; c=st["c"]; t=f-st["start"]; hc=toS(c)+dr; th=st["drot"]; SURF=st["surf"]; PL=st["PL"]
        up=th-180 if th>0 else th+180
        def dipy(t):
            if t<K["hov"]: return 0
            if t<K["ant"]: return -14*sm(t,K["hov"],K["ant"])
            if t<K["pl"]: q=(t-K["ant"])/(K["pl"]-K["ant"]); return -14+(PL+14)*q*q
            if t<K["set"]: q=(t-K["pl"])/(K["set"]-K["pl"]); return PL+7*np.sin(np.pi*q)*(1-q)
            if t<K["hold"]: return PL
            q=min(1,(t-K["hold"])/(K["lift"]-K["hold"])); return lerp(PL,-70,min(1.03,easeback(q)))
        nb=sum(1 for b in K["bites"] if t>=b); a=sm(t,K["snap"],K["hov"]); m=sm(t,K["lift"],K["mouth"])
        pulse=0
        for b in K["bites"]:
            if b-3<=t<b: pulse=(t-(b-3)+1)/3
            elif b<=t<b+5: pulse=-0.5*(1-(t-b)/5)
        tipS=st["tipS"]; inside=K["ant"]<=t<K["hold"]+14
        if st["mode"]!="piece":
            ret=sm(t,K["ret"],K["end"]); a0=sm(t,0,K["hov"]); rot=lerp(lerp(th*a0,up,m),0,ret)+drot
            hv=np.array([st["dipx"],st["hovy"]])-np.array(rotv(tuple(tipS),th))
            flat=lerp(hc,hv,a0)+np.array([0,dipy(t)])
            mp=MOUTHW-np.array(rotv(tuple(tipS),up)); mp[0]=float(np.clip(mp[0],470,610)); mp[1]=max(mp[1],500.0)
            flat=lerp(flat,mp,m)+np.array([0,-40*np.sin(np.pi*m)]); flat=lerp(flat,hc,ret); Z=(ZEAT*0.55*m+45*max(0,pulse))*(1-ret)
            A=st["A0"] if t<K["pl"]+2 else ((st["A1"] if (m<0.45 or "A1u" not in st) else st["A1u"]) if nb==0 else (st["AB"][nb-1] if nb<st["nb"] else st["A3"]))
            (sx,sy),k=place(mid,None,flat,Z,(760-120*st["i"]))
            A=relit(A,rot); s=A if abs(k-1)<0.004 else A.resize((int(SD*k),int(SD*k)),Image.BICUBIC)
            s=s.rotate(rot,resample=Image.BICUBIC)
            if inside: s=cutbelow(s.copy(),int(round(sy-s.height/2)),SURF)
            tipv=np.array(rotv(tuple(tipS),rot)); tipflat=flat+tipv; tip=np.array([sx,sy])+tipv*k
            layer=mid if Z<RIN else near
            drips(layer,tip[0],tip[1],t,K,SURF); paste(layer,s,sx,sy); bodyflat=flat+np.array(rotv(tuple((st["body"]-c)*PS),rot)); Zobj=Z
        else:
            react=np.exp(-t/7.0)*np.cos(t/2.4) if t>=K["snap"] else 0
            if t<K["snap"]:
                (sx,sy),k=place(mid,None,hc,0,760-120*st["i"]); paste(mid,st["A0"].rotate(drot+1.5*sm(t,0,K["snap"]),resample=Image.BICUBIC),sx,sy)
            else:
                ps=hc+np.array([0,-9*react]); (sx,sy),k=place(mid,None,ps,0,760-120*st["i"]); paste(mid,st["A3"].rotate(drot+4*react,resample=Image.BICUBIC),sx,sy)
            h=toS(p["mc"])+dr; hov=np.array([st["dipx"],st["hovy"]])-np.array(rotv(tuple(tipS),th))
            rot=lerp(lerp(12*sm(t,K["snap"]-1,K["snap"]+3),th,a),up,m)
            flat=lerp(h+np.array([0,10])*sm(t,K["snap"],K["snap"]+4),hov,a)+np.array([0,-46*np.sin(np.pi*a)])+np.array([0,dipy(t)])
            mp=MOUTHP-np.array(rotv(tuple(tipS),up))
            flat=lerp(flat,mp,m)+np.array([0,-40*np.sin(np.pi*m)]); Z=ZEAT*m+50*max(0,pulse)
            spr_src=None if t<K["snap"] else (p["P"] if t<K["pl"]+2 else ((p["C"] if m<0.45 else p["CU"]) if nb==0 else (st["SB"][nb-1] if nb<st["nb"] else None)))
            tipv=np.array(rotv(tuple(tipS),rot)); tipflat=flat+tipv; bodyflat=flat; Zobj=Z
            if spr_src is not None:
                (sx,sy),k=place(mid,None,flat,Z,250); sc=PS*k; co=rotv((p["cen"][0]*sc,p["cen"][1]*sc),rot)
                s=spr(relit(spr_src,rot),sc,rot); cx_,cy_=sx-co[0],sy-co[1]
                if inside: s=cutbelow(s,int(round(cy_-s.height/2)),SURF)
                tip=np.array([sx,sy])+tipv*k; layer=mid if Z<RIN else near
                drips(layer,tip[0],tip[1],t,K,SURF); paste(layer,s,cx_,cy_)
            else: tip=tipflat
            if record is not None and t==K["snap"]: record.append((f,(h[0],h[1],0.0),3,100+k_,0.36))
        tx,ty=tip; lay2=mid if Zobj<RIN else near
        if nb==0 and m>0.75 and t<K["bites"][0]:            # with the cheese end up, a little of it runs back down
            hgt=int(lerp(8,50,sm(t,K["mouth"]-5,K["bites"][0]))); d=DR[0]; paste(lay2,d.resize((max(6,int(d.width*hgt/d.height*0.8)),hgt),Image.LANCZOS),tx+10,ty+12+hgt/2)
        b0=K["bites"][0]
        if b0<=t<b0+8:                                      # the first bite pulls a string of cheese before it lets go
            q=(t-b0)/8.0; hgt=int(34+110*q); d=DR[2].resize((max(5,int(22*(1-0.6*q))),hgt),Image.LANCZOS); d.putalpha(d.getchannel("A").point(lambda v: int(v*(1-q*q)))); paste(lay2,d,tx+4,ty+hgt/2-6)
        if record is not None:
            if t==K["pl"]: rec2.append((f,(st["dipx"],min(SURF,ecy+ery*0.5),0.0),6,700+st["i"],"splash"))
            if t==K["lift"]+10: rec2.append((f,(tipflat[0],tipflat[1]+30,float(Zobj)),1,720+st["i"],"drop"))
            if t==b0+6: rec2.append((f,(tipflat[0],tipflat[1]+90,float(Zobj)),2,740+st["i"],"drop"))
        if st["lv"]==0 and K["pl"]-1<=t<K["hold"]+10 and ty>SURF-6:
            hw=min(HALFW[0]*0.8,st["wsurf"]/2+8); ImageDraw.Draw(mid).ellipse((tx-hw,SURF-6,tx+hw,SURF+6),fill=CHEESE)
        if st["lv"]<2: ripple(mid,t-(K["pl"]-1),1.0,min(SURF,ecy+ery*0.55),HALFW[st["lv"]]); ripple(mid,t-(K["lift"]+11),0.5,min(SURF,ecy+ery*0.55),HALFW[st["lv"]])
        if record is not None:
            for j,b in enumerate(K["bites"]):
                if t==b: o=lerp(tipflat,bodyflat,0.5*j/max(1,st["nb"]-1)); record.append((f,(o[0],o[1],float(Zobj)),5 if j<st["nb"]-1 else 8,200+k_*10+j,0.46))
        if st["i"] in (1,3): zz=sm(t,K["hov"]-10,K["ant"])-sm(t,K["lift"]-4,K["mouth"]-2); cam["z"]+=0.24*zz; cam["c"]=lerp(cam["c"],np.array([ecx,ecy-230.0]),zz)
    # depth order: floor shadows, far crumbs, back of the cup, whatever is in or over the cup, front of the cup, everything nearer
    im.alpha_composite(grd); im.alpha_composite(far); im.alpha_composite(cupL,(CX,CY)); im.alpha_composite(mid); im.alpha_composite(frontL,(CX,CY)); im.alpha_composite(near)
    z=cam["z"]*(1+0.07*f/N); cx,cy=cam["c"]; w,h=W/z,H/z; x0=float(np.clip(cx-w/2,0,W-w)); y0=float(np.clip(cy-h/2,0,H-h))
    return im.convert("RGB").resize((W,H),Image.BICUBIC,box=(x0,y0,x0+w,y0+h))
# first pass over the timeline only to learn where each burst starts (positions depend on the motion)
rec=[]
def collect():
    global BURSTS_F
    real=G.put
    for st in STEPS:
        K=st["K"]
        for t in sorted(set([K["snap"],K["pl"],K["lift"]+10,K["bites"][0]+6]+K["bites"])): scene(st["start"]+t,rec)
def scene_light(f):
    global put
    scene(f,rec)
if __name__=="__main__":
    collect(); BURSTS_F=sorted(set(rec)); CHZ_F[:]=sorted(set(rec2)); print("bursts",len(BURSTS_F),"cheese events",len(CHZ_F))
    sel=[int(a) for a in sys.argv[1:]]
    if sel:
        sh=Image.new("RGB",(len(sel)*270,480),"white")
        for i,f in enumerate(sel): sh.paste(scene(f).resize((270,480),Image.LANCZOS),(i*270,0))
        sh.save("sheet10.jpg",quality=86)
    else:
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","video.tmp.mp4"],stdin=subprocess.PIPE)
        for f in range(N): ff.stdin.write(scene(f).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace("video.tmp.mp4","video.mp4"); print("rendered",N)
