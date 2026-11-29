import numpy as np, json, wave
from scipy import signal
SR=48000; E=json.load(open("events.json")); N=int(E["N"]/E["FPS"]*SR); R=np.random.default_rng(5); buf=np.zeros(N)
tt=lambda d: np.arange(int(d*SR))/SR
ph=lambda f: 2*np.pi*np.cumsum(f)/SR
bp=lambda x,lo,hi: signal.sosfilt(signal.butter(2,[lo,hi],btype="band",fs=SR,output="sos"),x)
lp=lambda x,f: signal.sosfilt(signal.butter(2,f,fs=SR,output="sos"),x)
def crunch(dur,vel):
    n=int(dur*SR); y=np.zeros(n)
    for _ in range(int(90*dur)):
        i=int(R.uniform(0,n*0.85)); m=min(n-i,int(0.012*SR)); y[i:i+m]+=R.uniform(.4,1)*R.standard_normal(m)*np.exp(-np.arange(m)/(SR*0.003))
    t=np.arange(n)/SR; y=bp(y,700,7000)*np.exp(-t/(dur*0.6)); return vel*(y*1.4+0.5*np.sin(2*np.pi*90*t)*np.exp(-t/0.03))
def dip():
    t=tt(0.4); y=np.sin(ph(430*np.exp(-t/0.08)+105))*np.exp(-t/0.1)+0.5*lp(R.standard_normal(len(t)),800)*np.exp(-t/0.06)
    for i in range(4):
        d=int((0.08+0.06*i)*SR); b=np.sin(ph(np.full(len(t)-d,280.0+150*i)+400*np.exp(-t[:len(t)-d]/0.01)))*np.exp(-t[:len(t)-d]/0.02); y[d:]+=0.3*b
    return 0.8*y
def stretch():
    t=tt(0.75); f=170+260*(t/0.75)**1.5+10*np.sin(2*np.pi*8*t); y=np.sin(ph(f))+0.35*np.sin(2*ph(f)); return 0.14*(y*(0.3+0.7*t/0.75)+0.3*bp(R.standard_normal(len(t)),700,2400))*np.sin(np.pi*t/0.75)**0.5
def plip():
    t=tt(0.14); return 0.4*np.sin(ph(900*np.exp(-t/0.02)+260))*np.exp(-t/0.03)
def snap():
    return crunch(0.07,0.7)
K=dict(snap=snap,dip=dip,stretch=stretch,plip=plip,crunch=lambda: crunch(0.2,1.0),crunch2=lambda: crunch(0.26,1.1))
for f,k in E["events"]:
    x=K[k](); i=int(f/E["FPS"]*SR); x=x[:max(0,N-i)]; buf[i:i+len(x)]+=x
    if k.startswith("crunch"):   # a few soft chews after each bite
        for j in range(3):
            c=crunch(0.08,0.3*0.8**j); ii=i+int((0.2+0.13*j)*SR)
            if k=="crunch2" and ii+len(c)<N: buf[ii:ii+len(c)]+=c
buf=buf/np.max(np.abs(buf))*0.7; st=np.stack([buf,buf],1)
w=wave.open("sound.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype("<i2").tobytes()); w.close(); print("sound",N/SR,"s")
