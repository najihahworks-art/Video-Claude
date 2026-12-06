import json, sys, numpy as np, soundfile as sf
S=sys.argv[1]
a,sr=sf.read(f'{S}/den_df.wav')
edl=json.load(open(f'{S}/edl.json'))
f=int(0.008*sr); ramp=np.linspace(0,1,f)
out=[]
for p in edl:
    x=a[int(p['src_start']*sr):int(p['src_end']*sr)].copy()
    x[:f]*=ramp; x[-f:]*=ramp[::-1]; out.append(x)
y=np.concatenate(out)
sf.write(f'{S}/voice_cut_df.wav',y,sr)
print(len(y)/sr)
