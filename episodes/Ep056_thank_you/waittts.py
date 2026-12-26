import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep056_thank_you",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/ep56/tts_job_Ep056_thank_you.json"))["lines"]]
fetch_tts("Ep056_thank_you",names,"/home/claude/ep56/fish"); print("fetched",len(names))
