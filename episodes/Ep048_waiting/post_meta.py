LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-22"   # TUESDAY evening slot 18:00 IST
YT_TITLE = "इंतज़ार की कहानी ⏳ | Patience Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("इंतज़ार की कहानी — बच्चों की हिंदी कहानी! A patience story for kids in Hindi & English with Golu the baby elephant.\n"
  "Moral story for kids in Hindi, bedtime story, waiting story for toddlers — a bilingual preschool cartoon.\n\n"
  "चुनमुन आज नानी के घर से वापस आ रहा है! बनी बार-बार गेट पर जाती है — आ गया? अभी नहीं!\n"
  "Waiting is hard! So Golu and Bunny play while they wait: they count the lights 1 to 5 and make a welcome card… and then Chunmun is here!\n"
  "इंतज़ार — Waiting · इंतज़ार मुश्किल है — Waiting is hard · इंतज़ार में खेलो — Play while you wait · एक, दो, तीन, चार, पाँच — One to Five\n"
  "गोलू की कहानियाँ #13 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiKahani #KidsLearning #shorts #youtubeshorts #MoralStory #PatienceForKids #HindiForKids #ToddlerLearning #BedtimeStory #KidsStories #GoluAndDost #creator #smallcreator")
IG_CAP = ("Patience story for kids in Hindi & English ⏳\n"
  "Chunmun is coming back from Nani's today! Bunny keeps running to the gate — “आ गया?” — “अभी नहीं! Not yet!”\n"
  "Golu shows her what helps: इंतज़ार मुश्किल है — Waiting is hard… so इंतज़ार में खेलो — Play while you wait! They count the lights 1–5 and make a welcome card 💌\n"
  "Try it with your little one: next time you wait, count, sing or make something together.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#PatienceForKids #MoralStory #HindiKahani #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #बच्चोंकीकहानी #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("इंतज़ार की कहानी ⏳ | Waiting for Chunmun — Patience Story for Kids in Hindi & English | Golu & Dost\n"
  "Chunmun is coming back from Nani's! Bunny keeps zooming to the gate — “आ गया?” “अभी नहीं!” Waiting is hard… so Golu and Bunny play while they wait: they count the lights 1–5 and make a welcome card 💌\n"
  "इंतज़ार मुश्किल है — Waiting is hard · इंतज़ार में खेलो — Play while you wait!\n"
  "Next time your little one has to wait, count or make something together.\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#PatienceForKids #MoralStory #KidsLearning #ToddlerLearning #HindiKahani #KidsVideos #HindiForKids #बच्चोंकीकहानी #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [noyt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; t = DATE + " 18:00"
        P = [] if "noyt" in sys.argv else [yt(None, YT_TITLE, YT_DESC, t, drive_id=y)]
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
