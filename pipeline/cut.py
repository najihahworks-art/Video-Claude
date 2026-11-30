import subprocess, re, json, sys
S=sys.argv[1]
cfg={"v3":(2.62,73.0),"v4":(3.90,72.72),"v5":(6.75,99.44)}
for v,(st,en) in cfg.items():
    out=subprocess.run(["ffmpeg","-i",f"{v}.wav","-af","silencedetect=noise=-35dB:d=0.30","-f","null","-"],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; se=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
    keep=[]; cur=st
    for a,b in zip(ss,se):
        if b<=st or a>=en: continue
        a2=a+0.12; b2=b-0.10   # leave ~0.22s breathing room
        if b2-a2<0.08: continue
        if a2>cur: keep.append([round(cur,3),round(a2,3)])
        cur=max(cur,b2)
    if cur<en: keep.append([round(cur,3),en])
    keep=[k for k in keep if k[1]-k[0]>0.05]
    json.dump(keep,open(f"{v}_edl.json","w"))
    tot=sum(b-a for a,b in keep); print(v,len(keep),"segs, out dur",round(tot,2))
    fc=""; n=len(keep)
    for i,(a,b) in enumerate(keep):
        d=b-a
        fc+=f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[a{i}];"
    fc+="".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{S}/src/{v}.mov","-filter_complex",fc,"-map","[v]","-map","[a]","-r","30","-c:v","libx264","-crf","12","-preset","fast","-c:a","aac","-b:a","192k",f"{v}_cut.mp4"],check=True)
