"""Align the two kids' takes word by word (a plain mix is out of step when their lengths differ)."""
import json, numpy as np, soundfile as sf, subprocess
SR=44100
def load(p):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",p,"-af","highpass=f=80,loudnorm=I=-16:TP=-1.5","-ac","1","-ar","44100","/tmp/x.wav"],check=True); return sf.read("/tmp/x.wav")[0]
def words(a,n):
    h=220; e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a),h)]); q=e<max(.015,e.max()*.07)
    runs=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]: j+=1
        runs.append((bool(q[i]),i,j)); i=j
    voiced=[i for i,r in enumerate(runs) if not r[0] and r[2]-r[1]>6]; s=runs[voiced[0]][1]; en=runs[voiced[-1]][2]
    gaps=sorted([r for r in runs if r[0] and r[1]>s and r[2]<en],key=lambda r:r[1]-r[2])[:n-1]
    assert len(gaps)==n-1,(len(gaps),n); cuts=sorted(gaps,key=lambda r:r[1]); seg=[];p=s
    for g in cuts: seg.append((p,g[1])); p=g[2]
    seg.append((p,en)); return [a[max(0,x*h-400):y*h+1200] for x,y in seg]
def tempo(x,t):
    sf.write("/tmp/y.wav",x,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/y.wav","-af",f"atempo={t:.3f}","/tmp/z.wav"],check=True); return sf.read("/tmp/z.wav")[0]
I=json.load(open("tl/info.json")); ON={}
for k,n,gap in (("k2",2,.12),("k3",2,.12),("k4",2,.04),("k5",2,.12),("r2",2,.08),("r4",2,.08),("r6",2,.08),("k6",3,.05)):
  try:
    A,B=[words(load(f"fish/{k}_{s}.wav"),n) for s in "ab"]
  except AssertionError as e:
    print(k,"keep plain mix",e); continue
  if 1:
    out=np.zeros(SR*8); t=0; on=[]
    print(k,[round(len(x)/SR,2) for x in A],[round(len(x)/SR,2) for x in B],end=" ")
    for i,(a,b) in enumerate(zip(A,B)):
        L=min(max(min(len(a),len(b)),int(.3*SR)), int((.62 if n>1 else 1.9)*SR)); on.append(round(t,2)); m=0
        for x in (a,b):
            r=len(x)/L
            if r>1.03: x=tempo(x,min(r,1.35))
            s=int(t*SR); out[s:s+len(x)]+=x*.62; m=max(m,len(x))
        t+=m/SR+gap+0
    out=out[:int(t*SR)]; out=out/max(1,np.abs(out).max()/.95); sf.write(f"tl/{k}.wav",out,SR); I[k]["dur"]=round(len(out)/SR,2); I[k]["on"]=on; print(I[k]["dur"],on)
json.dump(I,open("tl/info.json","w"),indent=1)
