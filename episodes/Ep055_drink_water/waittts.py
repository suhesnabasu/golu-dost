import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep055_drink_water",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/w55/tts_job_Ep055_drink_water.json"))["lines"]]
fetch_tts("Ep055_drink_water",names,"/home/claude/w55/fish"); print("fetched",len(names))
