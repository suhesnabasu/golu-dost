#!/usr/bin/env python3
"""Pack 1 dispatcher: posts the 9 Day 1-3 videos IN ORDER, but only when Buffer's scheduled queue is EMPTY.
Each run (every 30 min): if disabled / queue not empty / nothing left -> do nothing. Otherwise schedule the next
<= 2 videos (4 posts each = max 8 of Buffer's 10 slots) at the next free daytime times (07:00-21:00 IST), 3 h apart.
State: branch `buffer`, pack1/state.json  {"enabled": bool, "done": [job names], "posted": {job: [post results]}}.
Env: BUFFER_API_KEY, REPO, DRY_RUN ('1' = print only), PACK1_FAKE_QUEUE (tests: integer count instead of calling Buffer)."""
import datetime, json, os, subprocess, sys
ORG = "6b03d77b07e3daab80249d82"; MAX_PER_RUN = 2; GAP_H = 24  # YouTube allows max 2 scheduled/day, so keep videos a day apart
KEY = os.environ.get("BUFFER_API_KEY", ""); DRY = os.environ.get("DRY_RUN", "0") == "1"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
def sh(*a, check=True): return subprocess.run(a, capture_output=True, text=True, check=check).stdout
def gql(q, v):
    import requests
    r = requests.post("https://api.buffer.com", json={"query": q, "variables": v}, headers={"Authorization": "Bearer " + KEY}, timeout=120)
    return r.json()
def pending():
    if os.environ.get("PACK1_FAKE_QUEUE") is not None: return int(os.environ["PACK1_FAKE_QUEUE"])
    d = gql('query($o:OrganizationId!){ posts(first:100, input:{organizationId:$o, filter:{status:[scheduled,sending,needs_approval]}}) { edges { node { id } } pageInfo { hasNextPage } } }', {"o": ORG})
    p = d["data"]["posts"]; return len(p["edges"]) + (1000 if p["pageInfo"]["hasNextPage"] else 0)
def load_state():
    sh("git", "fetch", "-q", "origin", "buffer", check=False)
    t = sh("git", "show", "origin/buffer:pack1/state.json", check=False)
    return json.loads(t) if t.strip() else {"enabled": False, "done": [], "posted": {}}
def save_state(st):
    wt = "/tmp/bufwt"; sh("git", "worktree", "add", "-f", wt, "origin/buffer", check=False)
    os.makedirs(wt + "/pack1", exist_ok=True); json.dump(st, open(wt + "/pack1/state.json", "w"), indent=1)
    sh("git", "-C", wt, "config", "user.name", "pack1-bot"); sh("git", "-C", wt, "config", "user.email", "pack1-bot@users.noreply.github.com")
    sh("git", "-C", wt, "add", "pack1/state.json"); sh("git", "-C", wt, "commit", "-q", "-m", "pack1 state", check=False)
    for _ in range(4):
        if subprocess.run(["git", "-C", wt, "push", "-q", "origin", "HEAD:buffer"]).returncode == 0: break
        sh("git", "-C", wt, "pull", "-q", "--rebase", "origin", "buffer", check=False)
def day_time(t):  # push t (UTC) into the 07:00-21:00 IST window
    i = t.astimezone(IST)
    if i.hour < 7: i = i.replace(hour=7, minute=30, second=0, microsecond=0)
    elif i.hour >= 21 or (i.hour == 20 and i.minute > 30): i = (i + datetime.timedelta(days=1)).replace(hour=7, minute=30, second=0, microsecond=0)
    return i.astimezone(datetime.timezone.utc)
def plan_times(now, n):
    base = now + datetime.timedelta(minutes=40); base = base.replace(minute=30 if base.minute > 0 and base.minute <= 30 else 0, second=0, microsecond=0)
    if base < now + datetime.timedelta(minutes=30): base += datetime.timedelta(minutes=30)
    out = []; t = day_time(base)
    for _ in range(n): out.append(t); t = day_time(t + datetime.timedelta(hours=GAP_H))
    return out
def iso(t): return t.strftime("%Y-%m-%dT%H:%M:00.000Z")
def main():
    st = load_state()
    se = os.environ.get('SET_ENABLED', '')
    if se in ('true', 'false'):
        st['enabled'] = (se == 'true'); save_state(st); print('enabled set to', st['enabled']); return
    order = json.load(open("pack1/order.json")); todo = [o for o in order if o not in st["done"]]
    print("enabled:", st["enabled"], "| done:", len(st["done"]), "| left:", len(todo))
    if not todo: print("all videos posted"); return
    MUT = 'mutation($i: CreatePostInput!){ createPost(input:$i){ ... on PostActionSuccess { post { id dueAt status } } ... on MutationError { message } } }'
    # Retry failed posts of partly-scheduled videos regardless of queue size (only the failed posts, moved 1 day later each time)
    if st["enabled"] and not DRY:
        for name in [o for o in order if o not in st["done"] and st["posted"].get(name)]:
            job = json.load(open(f"pack1/jobs/{name}.json")); res = st["posted"][name]; changed = False
            for k, p in enumerate(job["posts"]):
                if any(r.get("k") == k and r.get("ok") for r in res): continue
                last = [r for r in res if r.get("k") == k]
                t = datetime.datetime.strptime(last[-1]["dueAt"], "%Y-%m-%dT%H:%M:00.000Z").replace(tzinfo=datetime.timezone.utc) + datetime.timedelta(days=1) if last else datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
                while t < datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30): t += datetime.timedelta(days=1)
                inp = {"channelId": p["channelId"], "text": p.get("text", ""), "schedulingType": "automatic", "needsApproval": False,
                       "assets": [{"video": {"url": p["video_url"]}}], "mode": "customScheduled", "dueAt": iso(t)}; inp.update(p.get("extra", {}))
                print("RETRY", name, "post", k, iso(t)); out = gql(MUT, {"i": inp}); c = (out.get("data") or {}).get("createPost") or {}
                ok = bool(c.get("post")); res.append({"k": k, "ok": ok, "dueAt": iso(t), "resp": c.get("post") or c.get("message") or str(out)[:200]}); changed = True; print("  ->", res[-1]["resp"])
            if all(any(r.get("k") == k and r.get("ok") for r in res) for k in range(len(job["posts"]))): st["done"].append(name)
        save_state(st)
    todo = [o for o in order if o not in st["done"] and not st["posted"].get(o)]
    if not todo: print("nothing new to schedule"); return
    q = pending(); print("pending scheduled posts in Buffer:", q)
    if q != 0: print("queue not empty -> wait"); return
    if not st["enabled"] and not DRY: print("dispatcher DISABLED (state.enabled=false) -> wait"); return
    now = datetime.datetime.now(datetime.timezone.utc); batch = todo[:MAX_PER_RUN]; times = plan_times(now, len(batch))
    for name, base in zip(batch, times):
        job = json.load(open(f"pack1/jobs/{name}.json")); ok_all = True; res = st["posted"].setdefault(name, [])
        for k, p in enumerate(job["posts"]):
            if any(r.get("k") == k and r.get("ok") for r in res): continue
            story = p.get("extra", {}).get("metadata", {}).get("instagram", {}).get("type") == "story"
            due = iso(base + datetime.timedelta(minutes=5 if story else 0))
            inp = {"channelId": p["channelId"], "text": p.get("text", ""), "schedulingType": "automatic", "needsApproval": False,
                   "assets": [{"video": {"url": p["video_url"]}}], "mode": "customScheduled", "dueAt": due}; inp.update(p.get("extra", {}))
            print(("DRY " if DRY else "POST"), name, "post", k, p["channelId"][-4:], due)
            if DRY: ok_all = False; continue
            out = gql(MUT, {"i": inp}); c = (out.get("data") or {}).get("createPost") or {}
            ok = bool(c.get("post")); res.append({"k": k, "ok": ok, "dueAt": due, "resp": c.get("post") or c.get("message") or str(out)[:200]})
            ok_all &= ok; print("  ->", res[-1]["resp"])
        if ok_all and not DRY: st["done"].append(name)
        elif not DRY: print("some posts failed for", name, "- will retry only the failed ones next run"); break
    if not DRY: save_state(st)
main()
