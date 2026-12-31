"""Top up Buffer from calendar/calendar.json.

Buffer holds at most 10 scheduled posts per channel and YouTube takes 1 post a day, so the
whole calendar cannot be scheduled at once. Each run:
  1. deletes the post ids listed in calendar["replace"] (once is enough; repeats are harmless),
  2. reads every scheduled post in the organization,
  3. for each channel, fills its free slots (10 minus what is scheduled, the owner's posts included)
     with the earliest calendar posts that are not in Buffer yet and are due more than 20 minutes from now.
A calendar post counts as already in Buffer when a scheduled post has the same channel, dueAt and
first 25 characters of text. Posts whose time has passed are skipped, never back-filled.
Two safety checks: a post with an "unless" list is skipped when a recent sent or scheduled post on the
same channel already contains one of those phrases, and a post is held back until its video URL answers 200.
Env: BUFFER_API_KEY (required), DRY_RUN=1 to print the plan and change nothing.
"""
import datetime as dt
import json
import os
import sys

import requests

ORG = "6b03d77b07e3daab80249d82"
YT = "6b03d8468541f09ecb7195b7"
CAP = 10
RESERVE = 2  # slots per channel left free for the owner's daily episode job, which shares this account
LEAD = dt.timedelta(minutes=20)
KEY = os.environ.get("BUFFER_API_KEY", "")
DRY = os.environ.get("DRY_RUN") == "1"
NAMES = {YT: "YouTube", "6b03d7e48541f09ecb7188b5": "Instagram", "6b03d8178541f09ecb718f64": "Facebook"}


def gql(q, v=None):
    r = requests.post("https://api.buffer.com", json={"query": q, "variables": v or {}},
                      headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"}, timeout=120)
    try:
        return r.json()
    except Exception:
        return {"errors": [{"message": r.text[:500]}]}


def when(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def sig(channel, due, text):
    return (channel, when(due), (text or "")[:25])


def media(p):
    """The post's hosted file: a picture (image_url) or a video (video_url)."""
    return p.get("image_url") or p.get("video_url") or ""


def main():
    out = {"dry_run": DRY, "ran_at": dt.datetime.now(dt.timezone.utc).isoformat()}
    if not KEY:
        out["error"] = "BUFFER_API_KEY missing"
        return out
    cal = json.load(open("calendar/calendar.json"))

    out["deleted"] = []
    for pid in cal.get("replace", []):
        if DRY:
            out["deleted"].append({"id": pid, "dry_run": True})
            continue
        r = gql("mutation($i: DeletePostInput!){ deletePost(input:$i){ __typename ... on MutationError { message } } }",
                {"i": {"id": pid}})
        out["deleted"].append({"id": pid, "resp": r})

    r = gql("query($o:OrganizationId!){ posts(first:100, input:{organizationId:$o, filter:{status:[scheduled]}, "
            "sort:[{field:dueAt,direction:asc}]}) { edges { node { id dueAt channelId text } } pageInfo { hasNextPage } } }",
            {"o": ORG})
    if "errors" in r or not r.get("data"):
        out["error"] = r
        return out
    sched = [e["node"] for e in r["data"]["posts"]["edges"]]
    if r["data"]["posts"]["pageInfo"]["hasNextPage"]:
        out["warning"] = "more than 100 scheduled posts; only the first 100 were read"
    have = {sig(n["channelId"], n["dueAt"], n.get("text")) for n in sched}
    count = {}
    ytdays = set()
    for n in sched:
        count[n["channelId"]] = count.get(n["channelId"], 0) + 1
        if n["channelId"] == YT:
            ytdays.add(n["dueAt"][:10])
    out["scheduled_before"] = {NAMES.get(c, c): k for c, k in count.items()}

    recent = list(sched)
    if any(p.get("unless") for p in cal["posts"]):
        r = gql("query($o:OrganizationId!){ posts(first:100, input:{organizationId:$o, filter:{status:[sent]}, "
                "sort:[{field:dueAt,direction:desc}]}) { edges { node { id dueAt channelId text } } } }", {"o": ORG})
        if "errors" in r or not r.get("data"):
            out["error"] = r
            return out
        recent += [e["node"] for e in r["data"]["posts"]["edges"]]
        # The calendar's own posts never block each other (a worksheet can share a topic with a song).
        own = {sig(p["channelId"], p["dueAt"], p.get("text")) for p in cal["posts"]}
        recent = [n for n in recent if not n.get("dueAt") or sig(n["channelId"], n["dueAt"], n.get("text")) not in own]

    now = dt.datetime.now(dt.timezone.utc)
    todo = []
    out["duplicates_skipped"] = []
    for p in sorted(cal["posts"], key=lambda p: p["dueAt"]):
        if when(p["dueAt"]) < now + LEAD:
            continue
        if sig(p["channelId"], p["dueAt"], p.get("text")) in have:
            continue
        if any(w in (n.get("text") or "") for w in p.get("unless", []) for n in recent if n["channelId"] == p["channelId"]):
            out["duplicates_skipped"].append({"channel": NAMES.get(p["channelId"]), "dueAt": p["dueAt"], "video": media(p).rsplit("/", 1)[-1]})
            continue
        todo.append(p)
    out["missing_future"] = len(todo)

    created, refused = [], []
    for p in todo:
        c = p["channelId"]
        if count.get(c, 0) >= CAP - RESERVE:
            continue
        if c == YT and p["dueAt"][:10] in ytdays:
            continue
        label = {"channel": NAMES.get(c, c), "dueAt": p["dueAt"], "video": media(p).rsplit("/", 1)[-1]}
        try:
            hosted = requests.head(media(p), timeout=30, allow_redirects=True).status_code
        except requests.RequestException as e:
            hosted = repr(e)[:200]
        if hosted != 200:
            refused.append(dict(label, resp=f"video not reachable yet: {hosted}"))
            continue
        if DRY:
            created.append(dict(label, dry_run=True))
            count[c] = count.get(c, 0) + 1
            if c == YT:
                ytdays.add(p["dueAt"][:10])
            continue
        inp = {"channelId": c, "text": p.get("text", ""), "schedulingType": "automatic", "needsApproval": False,
               "mode": "customScheduled", "dueAt": p["dueAt"], "assets": [{"image": {"url": p["image_url"]}} if p.get("image_url") else {"video": {"url": p["video_url"]}}]}
        inp.update(p.get("extra", {}))
        res = gql("mutation($i: CreatePostInput!){ createPost(input:$i){ ... on PostActionSuccess { post { id dueAt status } } "
                  "... on MutationError { message } } }", {"i": inp})
        post = ((res.get("data") or {}).get("createPost") or {}).get("post")
        if post:
            created.append(dict(label, id=post["id"]))
            count[c] = count.get(c, 0) + 1
            if c == YT:
                ytdays.add(p["dueAt"][:10])
        else:
            refused.append(dict(label, resp=res))
            # A limit, or a plan that blocks this channel: every other post on it would be refused too,
            # and each try spends one of the account's API requests, so leave the channel until the next run.
            if any(w in json.dumps(res).lower() for w in ("limit", "not available on the")):
                count[c] = CAP
    out["created"] = created
    out["refused"] = refused
    out["scheduled_after"] = {NAMES.get(c, c): k for c, k in count.items()}
    left = [p for p in todo if not any(x["dueAt"] == p["dueAt"] and x["channel"] == NAMES.get(p["channelId"]) for x in created)]
    out["still_waiting"] = len(left)
    out["next_waiting"] = [{"channel": NAMES.get(p["channelId"]), "dueAt": p["dueAt"],
                            "video": media(p).rsplit("/", 1)[-1]} for p in left[:6]]
    return out


if __name__ == "__main__":
    result = main()
    os.makedirs("/tmp/out", exist_ok=True)
    json.dump(result, open("/tmp/out/result.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False)[:8000])
    sys.exit(1 if result.get("error") else 0)
