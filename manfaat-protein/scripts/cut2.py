import json, sys, numpy as np, soundfile as sf
S=sys.argv[1]
a,sr=sf.read(f'{S}/den_df.wav')
F=0.02; w=int(sr*F); n=len(a)//w
db=np.array([20*np.log10(np.sqrt(np.mean(a[i*w:(i+1)*w]**2))+1e-9) for i in range(n)])
FPS=30
SEGS=[
 ("hook",21.26,23.30),("hook",25.20,28.40),
 ("struggle",0.90,3.64),("membantu",9.04,11.30),("membantu",13.94,15.82),
 ("sebab",28.40,34.26),("kenyang",37.50,39.88),
 ("perut",39.94,46.70),("perut",46.80,50.58),
 ("wonders",58.50,61.96),
 ("sapa",62.00,67.70),("hampa",68.82,72.44),
 ("shake",73.78,76.14),
 ("pagi",86.78,90.54),("if",92.58,96.12),
 ("outro",96.28,98.10)]
def snap(t,rad=0.10):
    i=int(t/F); lo=max(0,i-int(rad/F)); hi=min(n-1,i+int(rad/F))
    return (lo+int(np.argmin(db[lo:hi+1])))*F
pieces=[]
for lab,s,e in SEGS:
    s=snap(s); e=snap(e); i0,i1=int(s/F),int(e/F); cur=s; k=i0
    while k<i1:
        if db[k]<-42:
            m=k
            while m<i1 and db[m]<-42: m+=1
            if (m-k)*F>0.30 and k>i0+5 and m<i1-5:
                pieces.append((lab,cur,k*F+0.08)); cur=m*F-0.08
            k=m
        else: k+=1
    pieces.append((lab,cur,e))
t=0; out=[]
for lab,s,e in pieces:
    fr=int(round((e-s)*FPS)); s=round(s*FPS)/FPS
    out.append({"label":lab,"src_start":round(s,4),"src_end":round(s+fr/FPS,4),"out_start":round(t/FPS,4),"frames":fr}); t+=fr
json.dump(out,open(f'{S}/edl.json','w'),indent=1)
for p in out: print(p)
print("total",t/FPS)
