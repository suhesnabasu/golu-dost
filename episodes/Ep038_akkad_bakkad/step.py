import subprocess,numpy as np
def rows(t,d):   # yellow plank centre x per frame
    r=subprocess.run(["ffmpeg","-loglevel","error","-ss",str(t),"-t",str(d),"-i","/home/claude/golu_pipeline/ep/renders/ep38m.mp4","-vf","crop=700:60:330:1290","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,60,700,3).astype(int); m=(a[...,0]>230)&(a[...,1]>140)&(a[...,1]<225)&(a[...,2]<110); xs=np.arange(700)
    return [round((m[i].sum(0)*xs).sum()/max(1,m[i].sum()),1) for i in range(len(a))]
for t in (14.4,37): x=rows(t,.8); print(t,np.round(np.diff(x),1))
