import sys; sys.path.insert(0,"/home/claude/golu_pipeline"); from buffer_post import *; import collections
r=wait_result(sys.argv[1],8); c=collections.defaultdict(list); N={YT:"YT",FB:"FB",IG:"IG"}
for e in r["raw"][0][1]["data"]["posts"]["edges"]:
    n=e["node"]; d=datetime.datetime.strptime(n["dueAt"][:16],"%Y-%m-%dT%H:%M")+datetime.timedelta(hours=5.5); c[N[n["channelId"]]].append(d.strftime("%d %H:%M ")+n["text"][:28].replace("\n"," "))
for k,v in c.items(): print(k,len(v),*v,sep="\n  ")
