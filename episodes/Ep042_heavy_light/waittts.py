import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep042_heavy_light",30))
names=[l["id"] for l in json.load(open("/home/claude/w42/tts_job_Ep042_heavy_light.json"))["lines"]]
fetch_tts("Ep042_heavy_light",names,"/home/claude/w42/fish"); print("fetched",len(names))
