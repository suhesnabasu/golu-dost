"""Ep40: Fish takes -> lines/. Trim inner pauses, light tempo (feelings lines untouched), kids' two takes length-matched so the chorus is in step."""
import json,os,subprocess,numpy as np,soundfile as sf
SR=44100; roles=json.load(open("roles.json")); info={}; os.makedirs("lines",exist_ok=True)
def ff(a,af):
    sf.write("/tmp/vi.wav",a,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/vi.wav","-af",af,"-ac","1","-ar",str(SR),"/tmp/vo.wav"],check=True); return sf.read("/tmp/vo.wav")[0]
def take(n):
    S="silenceremove=start_periods=1:start_threshold=-42dB,areverse"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"fish/{n}.wav","-af",f"{S},{S},highpass=f=80,loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),"/tmp/t.wav"],check=True); return sf.read("/tmp/t.wav")[0]
def trim(a,gap=.15):
    h=441; e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]); q=e<max(e.max()*.06,1e-4); keep=np.ones(len(a),bool); i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*.01>gap+.02 and i>0 and j<len(q): keep[i*h+int(gap/2*SR):j*h-int(gap/2*SR)]=False
            i=j
        else: i+=1
    return a[keep]
T={k:1.0 for k in ("g3","b2","g4","b3","b4")}; T.update(g2=1.05,v1=1.08,m1=1.12,h2=1.3,m3=1.35,k3=1.4,m4=1.25,m2=1.2,g5=1.2,h1=1.15,c1=1.2)
for l,r in roles.items():
    if r=="kids":
        a,b=trim(take(l+"_a")),trim(take(l+"_b")); q=len(b)/len(a); print(l,round(len(a)/SR,2),round(len(b)/SR,2))
        if .8<q<1.25: b=ff(b,f"atempo={q:.3f}")
        else: b=ff(a,f"asetrate={int(SR*1.09)},aresample={SR},atempo={1/1.09:.4f}")
        o=int(.02*SR); m=np.zeros(max(len(a),len(b)+o)); m[:len(a)]+=a; m[o:o+len(b)]+=b*.75; a=m/1.3
    else: a=trim(take(l))
    a=ff(a,f"atempo={T.get(l,1.1)}"); k=np.nonzero(np.abs(a)>2e-3)[0]; a=a[:k[-1]+1]; a=a/np.abs(a).max()*.9
    sf.write(f"lines/{l}.wav",a,SR); info[l]=dict(role=r,dur=round(len(a)/SR,3),tempo=T.get(l,1.1))
json.dump(info,open("lines/info.json","w"),indent=1); print({k:v["dur"] for k,v in info.items()},round(sum(v["dur"] for v in info.values()),2))
