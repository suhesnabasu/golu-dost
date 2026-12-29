"""Shorten inner pauses (>0.16 s -> 0.13 s) and speed slow lines slightly (max 1.12x)."""
import json, numpy as np, soundfile as sf, subprocess, shutil, os
I=json.load(open("lines/info.json")); os.makedirs("tl",exist_ok=True); SR=44100
TEMPO={"g2":1.2,"m1":1.2,"g7":1.15,"g10":1.15,"g6":1.15,"m1b":1.12,"m2":1.12,"m3":1.15,"m3b":1.1,"m4":1.1,"m4b":1.1,"m5":1.12,"g8":1.12,"g11":1.12,"g1":1.08,"g3":1.08,"g5":1.12,"b1":1.05,"b2":1.06,"b3":1.05,"e1":1.1,"g9":1.1,"g14":1.05,"k6":1.05}
for k in I:
    a,_=sf.read(f"lines/{k}.wav"); h=441; e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a),h)]); q=e<max(.012,e.max()*.05)
    out=[];i=0;cuts=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]: j+=1
        seg=a[i*h:j*h]
        if q[i] and (j-i)>16 and i>0 and j<len(q):
            n=int(.065*SR); x=seg[:n]; y=seg[-n:]; seg=np.concatenate([x,y]); cuts+=1
        if q[i] and (i==0 or j==len(q)): seg=seg[:int(.04*SR)] if j==len(q) else seg[-int(.03*SR):]
        out.append(seg); i=j
    sf.write("/tmp/t55.wav",np.concatenate(out),SR)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/t55.wav","-af",f"atempo={TEMPO.get(k,1.0)}","-ar","44100",f"tl/{k}.wav"],check=True)
    d=len(sf.read(f"tl/{k}.wav")[0])/SR; print(k,I[k]["dur"],"->",round(d,2),cuts,end=" | "); I[k]["dur"]=round(d,2)
json.dump(I,open("tl/info.json","w"),indent=1); print("\nTOTAL",sum(v["dur"] for v in I.values()))
