import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep060_feeling_sad",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/ep60/work/tts_job_Ep060_feeling_sad.json"))["lines"]]
fetch_tts("Ep060_feeling_sad",names,"/home/claude/ep60/work/fish"); print("fetched",len(names))
