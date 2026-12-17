"""usage: mkjob.py <lines.json> <job.json>  (5th field = delivery tag override for feelings lines)"""
import json,sys; sys.path.insert(0,"/home/claude/golu_pipeline"); import voices_fish as v
L=json.load(open(sys.argv[1])); v.make_job([l[:4] for l in L],sys.argv[2]); j=json.load(open(sys.argv[2])); T={l[0]:l for l in L if len(l)>4}
for x in j["lines"]:
    if x["id"] in T: x["text"]=f"{T[x['id']][4]} {T[x['id']][3]}"
json.dump(j,open(sys.argv[2],"w"),ensure_ascii=False,indent=1); print(len(j["lines"]))
