"""Ep41 timing: rhyme lines start on the 2 s bar grid (120 bpm)."""
import json, math
I=json.load(open("lines/info.json")); D={k:v["dur"] for k,v in I.items()}
CUES=[];C={};E=[0.0];T={}
def cue(l,t): t=round(t,3); CUES.append((l,t)); C[l]=t; E[0]=t+D[l]
def nx(l,g=.1): cue(l,E[0]+g)
def grid(l,g=-.1): cue(l,math.ceil((E[0]+g)*2-1e-6)/2)
cue("h1",.1); nx("b1"); nx("g1")
T["clash"]=E[0]-.1; T["hat"]=T["clash"]+.72
cue("m1",T["hat"]+.1); nx("g2",.12); nx("k1",.1); T["sync"]=C["k1"]
grid("v1",.2); cue("v2",C["v1"]+2); cue("v3",C["v2"]+2); cue("v4",C["v3"]+2)
nx("b2",.22); T["nod"]=E[0]+.08; nx("g3",.5); nx("k2",.08); T["fast0"]=C["g3"]+.6; 
cue("e1",math.ceil((E[0]+.55)*2)/2); T["fast1"]=C["e1"]-.35
for a,b in (("e2","e1"),("e3","e2"),("e4","e3")): cue(a,C[b]+2)
T["dream"]=E[0]+.02; T["room"]=T["dream"]+.6
nx("g4",1.05); nx("m2",.1); nx("g5",.2); nx("k5",.08); T["recap"]=E[0]+.2; nx("r1",.25); nx("r2",.08)
nx("x1",.3); T["pause"]=E[0]; nx("x2",.8); T["back"]=C["x2"]+.25
T["DUR"]=round(math.ceil((E[0]+.5)*4)/4,2); T["CUES"]=CUES; T["D"]=D
json.dump(T,open("timing.json","w"),indent=1); print(T["DUR"],{k:round(v,2) for k,v in T.items() if isinstance(v,float)}); print(CUES)
