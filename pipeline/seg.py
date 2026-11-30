import sys, os, numpy as np, cv2, time
from rembg import remove, new_session
sess=new_session("u2net_human_seg")
for v in ["v3","v4","v5"]:
    os.makedirs(f"{v}_mask",exist_ok=True)
    cap=cv2.VideoCapture(f"{v}_cut.mp4"); i=0; t=time.time()
    while True:
        ok,f=cap.read()
        if not ok: break
        p=f"{v}_mask/{i:05d}.png"
        if not os.path.exists(p):
            m=remove(f,session=sess,only_mask=True,post_process_mask=False)
            cv2.imwrite(p,np.array(m))
        i+=1
        if i%100==0: print(v,i,round(time.time()-t,1),flush=True)
