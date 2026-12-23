import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep049_jingle_bells",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/ep49/tts_job_Ep049_jingle_bells.json"))["lines"]]
fetch_tts("Ep049_jingle_bells",names,"/home/claude/ep49/fish"); print("fetched",len(names))
