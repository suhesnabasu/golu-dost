import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep044_miss_friend",30))
names=[l["id"] for l in json.load(open("/home/claude/w44/tts_job_Ep044_miss_friend.json"))["lines"]]
fetch_tts("Ep044_miss_friend",names,"/home/claude/w44/fish"); print("fetched",len(names))
