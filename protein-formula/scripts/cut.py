import json, sys, numpy as np, soundfile as sf
S=sys.argv[1]
a,sr=sf.read(f'{S}/den_sh.wav')
F=0.02; w=int(sr*F)
n=len(a)//w
db=np.array([20*np.log10(np.sqrt(np.mean(a[i*w:(i+1)*w]**2))+1e-9) for i in range(n)])
SEGS=[ # label, start, end (source seconds)
 ("hook-a",94.30,95.95),("hook-b",96.20,97.66),("hook-c",101.50,104.52),
 ("formula",9.00,12.78),("berat",12.90,18.50),("tak-ex",18.56,21.58),("ada-ex",21.58,28.66),
 ("aktif",31.08,33.52),("contoh",43.86,44.56),("60kg",47.34,49.82),("range",49.94,53.52),
 ("84g",53.60,57.52),("penting",67.76,72.48),("kenyang",76.72,84.84),("energy",85.56,87.32),
 ("meal",87.40,92.98),("outro",106.20,108.16)]
def snap(t,rad=0.12):
    i=int(t/F); lo=max(0,i-int(rad/F)); hi=min(n-1,i+int(rad/F))
    j=lo+int(np.argmin(db[lo:hi+1])); return j*F
pieces=[]
for lab,s,e in SEGS:
    s=snap(s); e=snap(e)
    # compress internal silences
    i0,i1=int(s/F),int(e/F); cur=s; k=i0
    while k<i1:
        if db[k]<-40:
            m=k
            while m<i1 and db[m]<-40: m+=1
            if (m-k)*F>0.30 and k>i0+5 and m<i1-5:
                pieces.append((lab,cur,k*F+0.07)); cur=m*F-0.07
            k=m
        else: k+=1
    pieces.append((lab,cur,e))
t=0; out=[]
for lab,s,e in pieces:
    out.append({"label":lab,"src_start":round(s,3),"src_end":round(e,3),"out_start":round(t,3)}); t+=e-s
json.dump(out,open(f'{S}/edl.json','w'),indent=1)
for p in out: print(p)
print("total",round(t,2))
