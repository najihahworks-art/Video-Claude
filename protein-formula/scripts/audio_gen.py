# Procedural placeholder BGM + SFX (deterministic)
import numpy as np, soundfile as sf, sys
out=sys.argv[1]; sr=48000
rng=np.random.default_rng(7)
def env(n,a=0.01,r=0.3):
    t=np.arange(n)/sr; e=np.minimum(1,t/a)*np.exp(-t/r); return e
def note(f,dur,amp=0.2,r=0.6,kind='ep'):
    n=int(dur*sr); t=np.arange(n)/sr
    if kind=='ep':  # soft electric piano
        x=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.15)+0.1*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.08)
    elif kind=='pad':
        x=sum(np.sin(2*np.pi*f*d*t+ph) for d,ph in [(1,0),(1.004,1),(0.996,2)])/3
        e=np.minimum(1,t/0.6)*np.minimum(1,(dur-t)/0.6).clip(0); return amp*x*e
    elif kind=='bass':
        x=np.sin(2*np.pi*f*t)+0.2*np.sin(2*np.pi*2*f*t)
    return amp*x*env(n,0.005,r)
def mtof(m): return 440*2**((m-69)/12)
bpm=96; beat=60/bpm; bars=26; L=int(bars*4*beat*sr)+sr*2
mus=np.zeros(L)
prog=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]]  # Cmaj7 Am7 Fmaj7 G7
roots=[36,33,29,31]
def add(buf,x,t):
    i=int(t*sr); j=min(len(buf),i+len(x)); buf[i:j]+=x[:j-i]
for b in range(bars):
    ch=prog[b%4]; t0=b*4*beat
    for m in ch: add(mus,note(mtof(m),4*beat,0.035,kind='pad'),t0)
    for k,step in enumerate([0,1.5,2,3.5]):   # syncopated EP chord stabs
        for m in ch[1:]: add(mus,note(mtof(m+12),beat*1.5,0.03,r=0.35),t0+step*beat)
    add(mus,note(mtof(roots[b%4]+12),beat*2,0.12,r=0.5,kind='bass'),t0)
    add(mus,note(mtof(roots[b%4]+12),beat*2,0.09,r=0.4,kind='bass'),t0+2.5*beat)
    for q in range(4):  # soft kick + hats
        n=int(0.25*sr); t=np.arange(n)/sr
        kick=0.22*np.sin(2*np.pi*(50+80*np.exp(-t/0.03))*t)*np.exp(-t/0.12)
        if q in (0,2): add(mus,kick,t0+q*beat)
        if q in (1,3):
            sn=rng.standard_normal(int(0.12*sr))*np.exp(-np.arange(int(0.12*sr))/sr/0.04)*0.035
            add(mus,sn,t0+q*beat)
        for h in (0,0.5):
            hh=rng.standard_normal(int(0.04*sr)); hh=np.diff(hh,prepend=0)*np.exp(-np.arange(len(hh))/sr/0.01)*0.02
            add(mus,hh,t0+(q+h)*beat)
# lowpass-ish smoothing for warmth
k=np.ones(6)/6; mus=np.convolve(mus,k,mode='same')
fade=int(2*sr); mus[-fade:]*=np.linspace(1,0,fade); mus[:int(0.5*sr)]*=np.linspace(0,1,int(0.5*sr))
mus/=np.max(np.abs(mus))*1.12
sf.write(f'{out}/bgm.wav',np.stack([mus,mus],1),sr)
# SFX
def save(name,x): x=x/np.max(np.abs(x))*0.8; sf.write(f'{out}/{name}.wav',np.stack([x,x],1),sr)
n=int(0.45*sr); t=np.arange(n)/sr; nz=rng.standard_normal(n)
# whoosh: noise through moving one-pole lowpass
y=np.zeros(n); a_prev=0; fc=300+3500*np.sin(np.pi*t/0.45)**2
for i in range(n):
    a=1-np.exp(-2*np.pi*fc[i]/sr); a_prev+=a*(nz[i]-a_prev); y[i]=a_prev
save('whoosh',y*np.sin(np.pi*t/0.45)**1.5)
n=int(0.12*sr); t=np.arange(n)/sr
save('pop',np.sin(2*np.pi*(900-500*t/0.12)*t)*np.exp(-t/0.03))
n=int(1.2*sr); t=np.arange(n)/sr
save('ding',(np.sin(2*np.pi*1568*t)+0.5*np.sin(2*np.pi*2349*t)+0.25*np.sin(2*np.pi*3136*t))*np.exp(-t/0.35)*np.minimum(1,t/0.003))
n=int(0.08*sr); t=np.arange(n)/sr
save('tick',np.sin(2*np.pi*2200*t)*np.exp(-t/0.012))
print('ok')
