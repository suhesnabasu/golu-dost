import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep045_wash_hands",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/ep45/w/tts_job_Ep045_wash_hands.json"))["lines"]]
fetch_tts("Ep045_wash_hands",names,"/home/claude/ep45/w/fish"); print("fetched",len(names))
