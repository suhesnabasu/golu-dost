"""Ep38: build the chant lines word by word (onsets read from spectrograms of the Fish takes) and trim/tempo the spoken lines.
usage: python3 chant.py  -> lines/*.wav + lines/info.json (with 'on' = word onsets used for the one-hop-per-count visuals)"""
import json, subprocess, numpy as np, soundfile as sf, os
SR=44100; B=.5
roles=json.load(open("roles.json")); info={}
os.makedirs("lines",exist_ok=True)
def ff(a,af):
    sf.write("/tmp/ci.wav",a,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/ci.wav","-af",af,"-ac","1","-ar",str(SR),"/tmp/co.wav"],check=True); return sf.read("/tmp/co.wav")[0]
def take(n):
    p=f"takes/{n}.wav"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"fish/{n}.wav","-af","silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,highpass=f=80,loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),p],check=True)
    return sf.read(p)[0]
def fade(a,ms=8):
    n=int(ms*SR/1000); a=a.copy(); r=np.linspace(0,1,n); a[:n]*=r; a[-n:]*=r[::-1]; return a
def grid(a,words,step=B,maxd=.47):
    out=np.zeros(int(SR*(step*len(words)+.15)))
    for k,(s,e) in enumerate(words):
        w=fade(a[int(s*SR):int(e*SR)]); last=k==len(words)-1
        t=min(1.35,max(1.0,(e-s)/(maxd if not last else .6)))
        if t>1.001: w=ff(w,f"atempo={t:.3f}")
        i=int(k*step*SR); out[i:i+len(w)]+=w[:len(out)-i]
    return out
def mix(a,b,off=.02,gb=.75):
    o=int(off*SR); n=max(len(a),len(b)+o); m=np.zeros(n); m[:len(a)]+=a; m[o:o+len(b)]+=b*gb; return m/1.3
def pitched(a,r=1.09): return ff(a,f"asetrate={int(SR*r)},aresample={SR},atempo={1/r:.4f}")
def trim(a,gap=.14):
    h=int(.01*SR); e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]); q=e<max(e.max()*.06,1e-4); keep=np.ones(len(a),bool); i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*.01>gap+.02 and i>0 and j<len(q): keep[i*h+int(gap/2*SR):j*h-int(gap/2*SR)]=False
            i=j
        else: i+=1
    return a[keep]
def save(l,a,on=None):
    k=np.nonzero(np.abs(a)>1e-3)[0]; a=a[:k[-1]+1]
    a=a/np.abs(a).max()*.9; sf.write(f"lines/{l}.wav",a,SR); info[l]=dict(role=roles[l],dur=round(len(a)/SR,3)); 
    if on: info[l]["on"]=[round(x,3) for x in on]
G=[0,B,2*B,3*B]
save("v1",grid(take("v1"),[(0,.70),(.985,1.62),(1.97,2.60),(2.895,3.385)]),G)
save("v2",mix(grid(take("v2_a"),[(0,.56),(.95,1.60),(1.925,2.45),(2.635,3.248)]),grid(take("v2_b"),[(0,.52),(.635,1.25),(1.33,1.65),(1.645,2.15)])),G)
save("e1",mix(grid(take("e1_a"),[(.15,.86),(1.22,1.9),(2.32,2.95),(3.3,3.847)]),grid(take("e1_b"),[(0,.5),(.655,1.27),(1.42,1.945),(1.945,2.195)])),G)
a=ff(take("v3"),"atempo=.9"); save("v3",a,[x/.9 for x in (0,.28,.47,.90)])
a=take("v4_a")[int(.16*SR):]; b=ff(take("v4_b"),"atempo=.72"); a=ff(a,"atempo=.92"); b=ff(b,"atempo=.92")
save("v4",mix(a,b),[x/.92 for x in (.02,.42,.76,.92)])
a=take("e2_a"); save("e2",mix(a,pitched(a),.025),[0,.42,1.15,1.75])
a=take("e3_a"); save("e3",mix(a,pitched(a),.025),[0,.80,1.65,2.06])
a=take("e4_a"); a=np.concatenate([fade(a[:int(.96*SR)]),np.zeros(int(.1*SR)),fade(a[int(1.50*SR):int(2.66*SR)])]); save("e4",mix(a,pitched(a),.025),[0,.33,1.12,1.76])
for l,r in roles.items():
    if l in info: continue
    if r=="kids":
        a,b=trim(take(l+"_a")),trim(take(l+"_b")); q=len(b)/len(a); print(l,len(a)/SR,len(b)/SR)
        a=mix(a,ff(b,f"atempo={q:.3f}")) if .85<q<1.18 else mix(a,pitched(a),.025)
    else: a=trim(take(l))
    d=len(a)/SR; t={"m1":1.36,"h1":1.34,"r2":1.34,"x2":1.25,"h2":1.28,"b2":1.28,"r1":1.2,"m9":1.3}.get(l,1.22 if d>2.2 else 1.15 if d>1.5 else 1.08)
    if l=="g1": t=1.08
    save(l,ff(a,f"atempo={t}"))
json.dump(info,open("lines/info.json","w"),indent=1); print({k:v["dur"] for k,v in info.items()}, sum(v["dur"] for v in info.values()))
