"""Kids chorus: trim each take to its voiced span, stretch both to a common length (atempo), mix."""
import json, numpy as np, soundfile as sf, subprocess
SR=44100
def load(p):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",p,"-af","highpass=f=80,loudnorm=I=-16:TP=-1.5","-ac","1","-ar","44100","/tmp/x.wav"],check=True); return sf.read("/tmp/x.wav")[0]
def span(a):
    h=441; e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a),h)]); v=np.where(e>max(.015,e.max()*.08))[0]
    return a[max(0,v[0]*h-600):min(len(a),(v[-1]+1)*h+1500)]
def tempo(x,t):
    sf.write("/tmp/y.wav",x,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/y.wav","-af",f"atempo={t:.4f}","/tmp/z.wav"],check=True); return sf.read("/tmp/z.wav")[0]
I=json.load(open("tl/info.json")); SPD={"k4":1.05}
for k in ("k1","k2","k3","k4","k5"):
    A,B=[span(load(f"fish/{k}_{s}.wav")) for s in "ab"]
    if max(len(A),len(B))/min(len(A),len(B))>1.5:
        S=A if len(A)<len(B) else B; S=tempo(S,SPD.get(k,1.0)) if SPD.get(k,1.0)!=1.0 else S; d=int(.025*SR); n=len(S)+d
        out=np.zeros(n); out[:len(S)]+=S*.75; out[d:d+len(S)]+=S*.4
    else:
        L=(len(A)+len(B))/2/SPD.get(k,1.0)
        A2=tempo(A,len(A)/L); B2=tempo(B,len(B)/L); n=max(len(A2),len(B2))
        out=np.zeros(n); out[:len(A2)]+=A2*.6; out[:len(B2)]+=B2*.6
    out=out/max(1,np.abs(out).max()/.95); sf.write(f"tl/{k}.wav",out,SR); I[k]["dur"]=round(n/SR,2); I[k].pop("on",None)
    print(k,round(len(A)/SR,2),round(len(B)/SR,2),"->",I[k]["dur"])
json.dump(I,open("tl/info.json","w"),indent=1)
