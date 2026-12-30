import json, numpy as np, soundfile as sf, subprocess
exec(open("kids2.py").read().split("I=json.load")[0])
I=json.load(open("tl/info.json"))
A,B=[span(load(f"wav/k1_{s}.wav")) for s in "ab"]
print(len(A)/SR,len(B)/SR)
# laugh: keep at most 2.4 s of each
A=A[:int(2.4*SR)]; B=B[:int(2.4*SR)]
for X in (A,B): X[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
L=(len(A)+len(B))/2
A2=tempo(A,len(A)/L); B2=tempo(B,len(B)/L); n=max(len(A2),len(B2))
out=np.zeros(n); out[:len(A2)]+=A2*.6; out[:len(B2)]+=B2*.6
out=out/max(1,np.abs(out).max()/.95); sf.write("tl/k1.wav",out,SR); I["k1"]["dur"]=round(n/SR,2)
a,_=sf.read("tl/m3.wav"); n=int(1.35*SR); a=a[:n]; a[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR)); sf.write("tl/m3.wav",a,SR); I["m3"]["dur"]=round(len(a)/SR,2)
json.dump(I,open("tl/info.json","w"),indent=1); print({k:v["dur"] for k,v in I.items()})
