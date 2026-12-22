import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep047_opposites",30))
names=[l["id"] for l in json.load(open("/home/claude/w47/tts_job_Ep047_opposites.json"))["lines"]]
fetch_tts("Ep047_opposites",names,"/home/claude/w47/fish"); print("fetched",len(names))
