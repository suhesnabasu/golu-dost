import sys,json; sys.path.insert(0,"/home/claude/golu_pipeline")
from buffer_post import *
print(wait_tts("Ep062_body_parts",30), flush=True)
names=[l["id"] for l in json.load(open("/home/claude/work/tts_job_Ep062_body_parts.json"))["lines"]]
fetch_tts("Ep062_body_parts",names,"/home/claude/work/fish"); print("fetched",len(names))
