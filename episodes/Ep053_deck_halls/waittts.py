import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep053_deck_halls",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/ep53/tts_job_Ep053_deck_halls.json"))["lines"]]
fetch_tts("Ep053_deck_halls",names,"/home/claude/ep53/fish"); print("fetched",len(names))
