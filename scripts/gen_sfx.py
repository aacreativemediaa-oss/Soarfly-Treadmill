import numpy as np, wave, sys, os
SR=48000; OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(7)
def t(d): return np.arange(int(SR*d))/SR
def env(n,a,r):
    e=np.ones(n); A=int(SR*a); R=int(SR*r)
    if A: e[:A]=np.linspace(0,1,A)
    if R: e[-R:]*=np.exp(-np.linspace(0,6,R))
    return e
def lp(x,a):  # one-pole lowpass, a in (0,1)
    y=np.zeros_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def save(name,x,peak_db):
    x=x/ (np.max(np.abs(x))+1e-9) * 10**(peak_db/20)
    st=np.stack([x,x],1); d=(st*32767).astype(np.int16)
    with wave.open(f"{OUT}/{name}.wav","wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
def whoosh(d=0.45,seed=1,peak=-14):
    r=np.random.default_rng(seed); n=int(SR*d); x=r.standard_normal(n)
    # sweeping lowpass via varying coefficient
    y=np.zeros(n); s=0.0; s2=0.0
    for i in range(n):
        p=i/n; a=0.02+0.25*np.sin(np.pi*p)**2
        s+=a*(x[i]-s); s2+=a*(s-s2); y[i]=s-s2*0.3
    e=np.sin(np.pi*np.linspace(0,1,n))**1.6
    return y*e, peak
def pop(f0=900,peak=-12):
    tt=t(0.12); f=f0*np.exp(-tt*18)+f0*0.4
    ph=2*np.pi*np.cumsum(f)/SR; return np.sin(ph)*np.exp(-tt*38), peak
def tick(peak=-16):
    tt=t(0.05); x=np.sin(2*np.pi*2400*tt)*np.exp(-tt*120)+0.3*rng.standard_normal(len(tt))*np.exp(-tt*300)
    return x, peak
def impact(peak=-8):
    tt=t(0.9); f=110*np.exp(-tt*6)+38; ph=2*np.pi*np.cumsum(f)/SR
    body=np.sin(ph)*np.exp(-tt*5.5)
    n=rng.standard_normal(len(tt)); crack=lp(n,0.35)*np.exp(-tt*28)
    return body+0.6*crack, peak
def ding(peak=-14):
    tt=t(1.2); x=sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,a,d in [(1318.5,1,3.2),(2637,0.35,5),(3955,0.15,7),(1975.5,0.25,4)])
    return x*env(len(tt),0.003,0), peak
def chaching(peak=-12):
    tt=t(1.1); out=np.zeros(len(tt))
    for st,fs in [(0.0,[2100,3150,4300]),(0.12,[2600,3900,5200])]:
        i=int(st*SR); tt2=tt[:len(tt)-i]
        hit=sum(np.sin(2*np.pi*f*tt2)*np.exp(-tt2*(9+k*3)) for k,f in enumerate(fs))
        hit+=0.5*lp(rng.standard_normal(len(tt2)),0.6)*np.exp(-tt2*40)
        out[i:]+=hit
    bell=sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,a,d in [(1567,0.8,3),(3134,0.3,5)])
    i=int(0.22*SR); out[i:]+=bell[:len(tt)-i]
    return out, peak
def riser(d=1.2,peak=-16):
    tt=t(d); f=200*np.exp(np.log(8)*tt/d); ph=2*np.pi*np.cumsum(f)/SR
    n=lp(rng.standard_normal(len(tt)),0.15)
    x=(0.5*np.sin(ph)+n)*(tt/d)**2.2; x[-int(0.02*SR):]*=np.linspace(1,0,int(0.02*SR))
    return x, peak
def swoosh_up(peak=-15):
    x,_=whoosh(0.3,seed=5); return x,peak
for name,(x,p) in {
 "whoosh_a":whoosh(0.45,1),"whoosh_b":whoosh(0.38,2),"whoosh_c":whoosh(0.5,3),
 "pop_a":pop(900),"pop_b":pop(1150),"tick":tick(),"impact":impact(),
 "ding":ding(),"chaching":chaching(),"riser":riser(),"swoosh":swoosh_up(),
}.items(): save(name,x,p)
print(sorted(os.listdir(OUT)))
