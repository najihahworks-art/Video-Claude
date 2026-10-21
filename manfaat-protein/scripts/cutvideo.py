import json, subprocess, sys
S=sys.argv[1]; SRC=sys.argv[2]
edl=json.load(open(f'{S}/edl.json'))
VF=("fps=30,scale=2160:3840:flags=lanczos,"
    "curves=all='0/0 0.12/0.15 0.3/0.42 0.55/0.68 0.8/0.88 1/0.98',"
    "eq=saturation=1.12:contrast=1.03,"
    "colorbalance=rm=0.025:bm=-0.02:rs=0.02:bs=-0.02,unsharp=5:5:0.5")
lst=open(f'{S}/segs.txt','w')
for i,p in enumerate(edl):
    out=f'{S}/seg{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(p['src_start']),'-i',SRC,'-frames:v',str(p['frames']),
        '-an','-vf',VF,'-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p',out],check=True)
    lst.write(f"file 'seg{i:02d}.mp4'\n"); print(i,flush=True)
lst.close()
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{S}/segs.txt','-i',f'{S}/voice_master.wav',
    '-c:v','copy','-c:a','aac','-b:a','256k','-shortest',f'{S}/talk.mp4'],check=True)
print('done')
