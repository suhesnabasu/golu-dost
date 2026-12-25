import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep054_hot_cold",30))
names=[l["id"] for l in json.load(open("/home/claude/w54/tts_job_Ep054_hot_cold.json"))["lines"]]
fetch_tts("Ep054_hot_cold",names,"/home/claude/w54/fish"); print("fetched",len(names))
