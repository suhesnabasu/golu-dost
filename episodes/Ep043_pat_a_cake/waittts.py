import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep043_pat_a_cake",30))
names=[l["id"] for l in json.load(open("/home/claude/ep43/tts_job_Ep043_pat_a_cake.json"))["lines"]]
fetch_tts("Ep043_pat_a_cake",names,"/home/claude/ep43/fish"); print("fetched",len(names))
