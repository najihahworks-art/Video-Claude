import cv2, numpy as np, json, sys, subprocess, os, math
v=sys.argv[1]; only=sys.argv[2:]  # optional frame list for preview
W,H=1080,1920
spec=json.load(open(f"{v}_spec.json")); edl=json.load(open(f"{v}_edl.json"))
cum=[0];
for a,b in edl: cum.append(cum[-1]+b-a)
bg=cv2.imread("bg.png").astype(np.float32)
logo=cv2.imread("logo_badge.png",cv2.IMREAD_UNCHANGED).astype(np.float32)
rng=np.random.default_rng(3)
P=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(2,6),rng.uniform(8,25),rng.uniform(0,6.28)) for _ in range(28)]
SRCW,SRCH=int(cv2.VideoCapture(f"{v}_cut.mp4").get(3)),int(cv2.VideoCapture(f"{v}_cut.mp4").get(4)); S0=W/SRCW; DY=-60
def seg_index(t):
    for i in range(len(edl)):
        if t<cum[i+1]: return i
    return len(edl)-1
def zoom_at(t):
    z=1.0+0.055*(seg_index(t)%2)
    for s in spec["scenes"]:
        if s["type"]=="zoom":
            tt=s.get("tt",s["t0"])
            if s["t0"]<=t<=s["t1"]:
                z=1.28 if t>=tt else max(z,1.0)
        if s.get("digizoom") and s["t0"]<=t<=s["t1"]:
            x=(t-s["t0"])/(s["t1"]-s["t0"]); x=x*x*(3-2*x); z=1.0+0.14*x
        if s["type"]=="title" and s["t0"]<=t<=s["t1"]: z=1.0
    return z
prev=None
def wallish(sub):
    sub=sub.astype(int); B_,G_,R_=sub[...,0],sub[...,1],sub[...,2]
    return ((B_-R_)<=6)&~(((R_-B_)>18)&(R_>=G_))&(np.maximum(np.maximum(B_,G_),R_)>120)
def build_plate():
    sx,sy={"v1":(264,130),"v2":(239,119)}[v]
    x0,x1,y0b,y1b=sx-10,sx+66,sy+40,sy+150
    c=cv2.VideoCapture(f"{v}_cut.mp4"); acc=None; cnt=None; k=0
    while True:
        ok,fr=c.read()
        if not ok: break
        if k%5==0:
            sub=fr[y0b:y1b,x0:x1].astype(np.float32); w=wallish(sub)
            if acc is None: acc=np.zeros_like(sub); cnt=np.zeros(sub.shape[:2],np.float32); n=0
            acc+=sub*w[...,None]; cnt+=w; n+=1
        k+=1
    pl=acc/np.maximum(cnt,1)[...,None]; valid=cnt>0.12*n
    cv2.imwrite(f"plate_{v}.png",(pl*valid[...,None]).astype(np.uint8)); print("valid",valid.mean())
    return pl, valid
SOCK={"v1":(264,130),"v2":(239,119)}
PLATE,PVALID=build_plate() if v in SOCK else (None,None)
def clean(fr,m):
    global prev
    m=m.astype(np.float32)/255
    f=fr.astype(np.int32); Bc,Gc,Rc=f[...,0],f[...,1],f[...,2]
    gscore=(Gc-np.maximum(Rc,Bc)).astype(np.float32)
    m=m*np.clip(1-(gscore-12)/18,0,1)          # kill green wall
    # socket
    if v in SOCK:
        sx,sy={"v1":(264,130),"v2":(239,119)}[v]
        x0,y0,x1,y1=sx-10,sy-8,sx+66,sy+72
        sub=f[y0:y1,x0:x1]; capm=(sub[...,0]-sub[...,2])>9
        m[y0:y1,x0:x1]*=cv2.erode(capm.astype(np.uint8),np.ones((3,3),np.uint8))
        y0b,y1b=sy+40,sy+150
        sub=fr[y0b:y1b,x0:x1].astype(np.float32); d=np.abs(sub-PLATE).max(axis=2)
        isbg=(d<28)&PVALID&wallish(sub)
        si=sub.astype(int); Bq,Gq,Rq=si[...,0],si[...,1],si[...,2]
        neutral=(np.abs(Rq-Bq)<14)&(Gq>=Rq-4)&(np.maximum(np.maximum(Bq,Gq),Rq)>165)
        isbg=isbg|neutral
        isbg=cv2.morphologyEx(isbg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        m[y0b:y1b,x0:x1]*=(1-isbg)
    # keep big components
    bm=(m>0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(bm)
    keep=np.zeros(n,bool)
    for i in range(1,n):
        if st[i,4]>0.0075*SRCW*SRCH or (st[i,1]+st[i,3]>=SRCH-5 and st[i,4]>300): keep[i]=True
    km=keep[lab].astype(np.uint8)
    km=cv2.dilate(km,np.ones((5,5),np.uint8))
    m=m*km
    m=cv2.GaussianBlur(m,(0,0),0.8)
    if prev is not None: m=0.75*m+0.25*prev
    prev=m
    return m
def particles(t):
    lay=np.zeros((H,W),np.float32)
    for x,y,s,sp,ph in P:
        yy=(y-sp*t*3)%H; xx=x+18*math.sin(t*0.4+ph)
        cv2.circle(lay,(int(xx),int(yy)),int(s),1.0,-1,cv2.LINE_AA)
    lay=cv2.GaussianBlur(lay,(0,0),3)*0.5+cv2.GaussianBlur(lay,(0,0),1)*0.5
    return lay
GOLD=np.array([111,178,217],np.float32)
cap=cv2.VideoCapture(f"{v}_cut.mp4"); N=int(round(spec["dur"]*30))
out=None
if not only:
    out=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"{v}_cut.mp4",
      "-map","0:v","-map","1:a","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-af","loudnorm=I=-16:TP=-1.5","-movflags","+faststart","-shortest",f"{v}_final.mp4"],stdin=subprocess.PIPE)
onlyset=set(int(x) for x in only)
i=0
while True:
    ok,fr=cap.read()
    if not ok: break
    t=i/30
    mp=f"{v}_mask/{i:05d}.png"
    m=cv2.imread(mp,0) if os.path.exists(mp) else np.zeros(fr.shape[:2],np.uint8)
    if only and i not in onlyset and i+1 not in onlyset: i+=1; continue
    m=clean(fr,m)
    if only and i not in onlyset: i+=1; continue
    # background with drift
    ox=60+40*math.sin(t*0.15); oy=107+50*math.sin(t*0.11+1)
    B=bg[int(oy):int(oy)+H,int(ox):int(ox)+W].copy()
    pl=particles(t)[...,None]; B=B*(1-pl*0.8)+GOLD*1.15*pl*0.8
    # person warp
    z=zoom_at(t); s=S0*z; ax,ay=W/2, 0.36*H+DY
    # map source -> dest: dest = (src*S0 + (0,DY)) scaled around (ax,ay) by z
    M=np.array([[s,0,ax-(ax)*z],[0,s,(DY*z)+ay-ay*z]],np.float32)
    frf=fr.astype(np.float32)
    # gentle grade: warm + contrast
    frf=np.clip((frf-128)*1.06+128+np.array([-4,0,6]),0,255)
    P_=cv2.warpAffine(frf,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    A=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]
    yb=M[1,1]*SRCH+M[1,2]; yy=np.arange(H,dtype=np.float32)[:,None,None]
    A=A*np.clip((yb-10-yy)/240,0,1)
    P_=cv2.addWeighted(P_,1.45,cv2.GaussianBlur(P_,(0,0),1.6),-0.45,0)
    # despill green
    g=P_[...,1]; mx=np.maximum(P_[...,0],P_[...,2]); P_[...,1]=np.minimum(g,mx+6)
    # shadow + rim glow
    sh=cv2.GaussianBlur(A,(0,0),28)
    if sh.ndim==2: sh=sh[...,None]
    sh2=np.roll(sh,18,axis=0)
    B=B*(1-0.45*sh2)
    rim=np.clip(cv2.GaussianBlur(A,(0,0),9)-A[...,0] if A.ndim==3 else 0,0,1)
    if rim.ndim==2: rim=rim[...,None]
    B=B+np.array([150,120,235],np.float32)*rim*0.55+np.array([111,178,217],np.float32)*np.clip(rim*3,0,1)*0.18
    C=P_*A+B*(1-A)
    # overlay
    op=f"{v}_ov/{i:05d}.png"
    if os.path.exists(op):
        o=cv2.imread(op,cv2.IMREAD_UNCHANGED).astype(np.float32); a=o[...,3:]/255
        C=o[...,:3]*a+C*(1-a)
    # logo
    lh,lw=logo.shape[:2]; x0,y0=W-lw-30,146; a=logo[...,3:]/255
    C[y0:y0+lh,x0:x0+lw]=logo[...,:3]*a+C[y0:y0+lh,x0:x0+lw]*(1-a)
    # vignette
    C=np.clip(C,0,255).astype(np.uint8)
    if out: out.stdin.write(C.tobytes())
    else: cv2.imwrite(f"prev_{v}_{i:05d}.jpg",C)
    i+=1
if out: out.stdin.close(); out.wait()
