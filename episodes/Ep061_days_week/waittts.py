import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep061_days_week",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/ep61/work/tts_job_Ep061_days_week.json"))["lines"]]
fetch_tts("Ep061_days_week",names,"/home/claude/ep61/work/fish"); print("fetched",len(names))
