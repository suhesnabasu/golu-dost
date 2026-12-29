"""usage: python3 make_buffer_job.py <meta drive id> <out.json> [probe]  -> IG Reel + IG Story (+5) + FB Reel at 18:00 IST on DATE,
plus (optional) one probe of the oldest YouTube backlog post (Ep41) on 6 Jan 2027 18:00 IST."""
import sys, json; sys.path.insert(0, "/home/claude/golu_pipeline"); sys.path.insert(0, "/home/claude/work")
from buffer_post import *
from post_meta import *
m, o = sys.argv[1:3]; t = DATE + " 18:00"
P = [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
if len(sys.argv) > 3:
    s = json.load(open("/home/claude/golu_state.json"))
    p41 = dict(s["pending_posts"][15]["post"]); assert "Ep41" in s["pending_posts"][15]["what"]; p41["dueAt"] = utc("2027-01-06 18:00"); P.append(p41)
open(o, "w").write(make_job(P)); print(len(P))
