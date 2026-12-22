import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep046_whats_missing",30))
names=[l["id"] for l in json.load(open("/home/claude/w46/tts_job_Ep046_whats_missing.json"))["lines"]]
fetch_tts("Ep046_whats_missing",names,"/home/claude/w46/fish"); print("fetched",len(names))
