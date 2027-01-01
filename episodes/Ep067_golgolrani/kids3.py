"""Kids chorus Ep67: take A only (the complete, clearer take), trimmed to its voiced span, light tempo, + 25 ms doubled copy at -4 dB."""
import json, numpy as np, soundfile as sf, subprocess
SR=44100
exec(open("kids2.py").read().split("I=json.load")[0].split("import json, numpy as np, soundfile as sf, subprocess")[1])
I=json.load(open("tl/info.json")); SPD={"e1":1.12,"a1":1.1,"a4":1.1,"e2":1.08,"e3":1.06,"v1":1.0}
for k in ("v1","a1","a2","a3","a4","a5","e1","e2","e3","e4","k1","x3"):
    A=span(load(f"fish/{k}_a.wav")); A=tempo(A,SPD.get(k,1.04))
    d=int(.025*SR); out=np.zeros(len(A)+d); out[:len(A)]+=A*.75; out[d:]+=A*.75*.63
    out=out/max(1,np.abs(out).max()/.95); sf.write(f"tl/{k}.wav",out,SR); I[k]["dur"]=round(len(out)/SR,2); I[k].pop("on",None)
    print(k,I[k]["dur"],end=" ")
json.dump(I,open("tl/info.json","w"),indent=1)
print("\nTOTAL", sum(v["dur"] for v in I.values())+3*I["q1"]["dur"])
