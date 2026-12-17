"""Ep40 timing: real Fish durations -> cue sheet + event times (timing.json)"""
import json,math
D={k:v["dur"] for k,v in json.load(open("lines/info.json")).items()}; CUES=[]; E=[0.0]; T={}
def cue(l,want=0,gap=.14):
    t=round(max(want,E[0]+gap),2); CUES.append((l,t)); E[0]=t+D[l]; return t
cue("h1",.3); cue("h2")
T["wide"]=round(CUES[-1][1]-.1,2)
c=cue("c1"); T["go"]=round(c+D["c1"]*.74,2)
b=cue("b1",E[0]+.05); T["zoom"]=round(b-.05,2); T["bfly"]=round(b+D["b1"]*.38,2)
T["lead"]=cue("g1",E[0]+.2)
T["stop"]=round(E[0]+.35,2); T["hop"]=round(T["stop"]-.05,2); T["plop"]=round(T["hop"]+.95,2)
cue("g2",T["plop"]+.55)
T["cross"]=round(E[0]+.35,2); cue("m2",T["cross"]+.1)
T["sad"]=cue("g3",E[0]+.35); T["bin"]=round(T["sad"]+.6,2)
cue("b2",E[0]+.2); cue("g4",E[0]+.2); cue("m1",E[0]+.15); cue("b3",E[0]+.2)
cue("b4",E[0]+.85); T["breathe"]=round(E[0]+.05,2)
T["ask"]=cue("v1",T["breathe"]+1.7); T["p0"]=round(E[0],2)
T["cheer"]=cue("g5",E[0]+1.1); cue("m3"); cue("k1")
T["rib"]=round(E[0]-.1,2); cue("m4",T["rib"]+.75); T["hat"]=round(T["rib"]+.7,2)
T["lesson"]=cue("g6",E[0]+.2); cue("k2"); cue("k3"); cue("g7"); T["fun"]=CUES[-1][1]
T["again"]=cue("g8",E[0]+.25); cue("k4",E[0]+.1); T["whip"]=round(CUES[-1][1]+.95,2)
T["DUR"]=round(math.ceil((max(T["whip"]+1.0,E[0]+.3))*4)/4,2); T["CUES"]=CUES; T["D"]=D
json.dump(T,open("timing.json","w"),indent=1); print({k:v for k,v in T.items() if k!="D"})
