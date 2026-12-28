"""Ep60 (Ep53 (Ep49 method): trim Fish takes, tempo-fit rhyme lines to the 4-beat bar (2.0 s at 120 bpm), build the kids' chorus. -> lines/*.wav + info.json (sad/calm lines never sped up)"""
import json, subprocess, numpy as np, soundfile as sf, os
SR=44100; roles=json.load(open("roles.json")); info={}; os.makedirs("lines",exist_ok=True); os.makedirs("takes",exist_ok=True)
def ff(a,af):
    sf.write("/tmp/ci.wav",a,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/ci.wav","-af",af,"-ac","1","-ar",str(SR),"/tmp/co.wav"],check=True); return sf.read("/tmp/co.wav")[0]
def take(n):
    p=f"takes/{n}.wav"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"fish/{n}.wav","-af","silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,highpass=f=80,loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),p],check=True)
    return sf.read(p)[0]
def env(a):
    h=int(.01*SR); e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]); return np.convolve(e,np.ones(3)/3,'same')
def trim(a,gap=.12):
    h=int(.01*SR); e=env(a); q=e<max(e.max()*.06,1e-4); keep=np.ones(len(a),bool); i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if i==0: keep[:max(0,j*h-int(.02*SR))]=False
            elif j==len(q): keep[i*h+int(.05*SR):]=False
            elif (j-i)*.01>gap+.02: keep[i*h+int(gap/2*SR):j*h-int(gap/2*SR)]=False
            i=j
        else: i+=1
    return a[keep]
def pitched(a,r=1.08): return ff(a,f"asetrate={int(SR*r)},aresample={SR},atempo={1/r:.4f}")
def mix(a,b,off=.022,gb=.75):
    o=int(off*SR); n=max(len(a),len(b)+o); m=np.zeros(n); m[:len(a)]+=a; m[o:o+len(b)]+=b*gb; return m/1.3
BAR={}
SLOW={"g2","g3","k1","m2","b0","b2","k2","g5"}
for l,r in roles.items():
    tgt=BAR.get(l)
    if r=="kids":
        a,b=trim(take(l+"_a")),trim(take(l+"_b")); da,db=len(a)/SR,len(b)/SR
        want=tgt or {"k1":1.3,"k2":2.2,"k3":2.6,"x3":1.3}.get(l,1.2)
        if .88<da/db<1.14: w="both"; m=mix(a,ff(b,f"atempo={db/da:.3f}"))
        else:
            c,w=(a,"a") if abs(np.log(da/want))<abs(np.log(db/want)) else (b,"b"); m=mix(c,pitched(c))
    else: m=trim(take(l)); w=""
    d=len(m)/SR
    t=d/tgt if tgt else (1.15 if d>2.6 else 1.1 if d>1.8 else 1.04)
    if l in SLOW: t=min(t,1.0)
    t=min(1.45,max(.82,t)); m=ff(m,f"atempo={t:.3f}")
    m=m/np.abs(m).max()*.9; sf.write(f"lines/{l}.wav",m,SR)
    e=env(m); q=e>e.max()*.12; on=[round(i*.01,2) for i in range(1,len(q)) if q[i] and not q[i-1]]
    info[l]=dict(role=r,dur=round(len(m)/SR,3)); print(l,r,w,f"{d:.2f} x{t:.2f} -> {len(m)/SR:.2f}",on)
json.dump(info,open("lines/info.json","w"),indent=1); print(sum(v["dur"] for v in info.values()))
