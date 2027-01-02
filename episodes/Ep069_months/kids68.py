"""Kids chorus Ep68: take A only (take B dropped words in k4/k5), trimmed to its voiced span, light tempo, + 25 ms doubled copy at -4 dB."""
import json, numpy as np, soundfile as sf, subprocess
SR=44100
exec(open("kids2.py").read().split("I=json.load")[0].split("import json, numpy as np, soundfile as sf, subprocess")[1])
I=json.load(open("tl/info.json")); SPD={"k4":1.06,"k5":1.04}
for k in ("e1","e2","e3","k4","k5"):
    A=span(load(f"fish/{k}_a.wav")); A=tempo(A,SPD.get(k,1.0))
    d=int(.025*SR); out=np.zeros(len(A)+d); out[:len(A)]+=A*.75; out[d:]+=A*.75*.63
    out=out/max(1,np.abs(out).max()/.95); sf.write(f"tl/{k}.wav",out,SR); I[k]["dur"]=round(len(out)/SR,2)
    print(k,I[k]["dur"],end=" ")
json.dump(I,open("tl/info.json","w"),indent=1)
print("\nTOTAL", sum(v["dur"] for v in I.values()))
