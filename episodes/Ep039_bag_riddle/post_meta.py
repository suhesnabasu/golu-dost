LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-15"   # Tuesday — evening slot 18:00 IST (YouTube that day: Ep36 11:00 + this = 2/2)
YT_TITLE = "थैले में क्या है? पहेली | What's in the Bag? Riddle for Kids | Golu & Dost #shorts"
YT_DESC = ("थैले में क्या है? बच्चों की पहेली हिंदी और इंग्लिश में! What's in the bag? A touch riddle for kids in Hindi & English with Golu.\n"
  "Paheli for kids: feel it, guess it! छूकर पहचानो!\n\n"
  "☁️ नरम — Soft (टेडी / Teddy)\n🔵 चिकना — Smooth (गेंद / Ball)\n🥥 खुरदरा — Rough (नारियल / Coconut)\n"
  "Golu's trunk feels inside a wiggling bag and Oonie, Mithu and Bunny guess… but why is the bag STILL wiggling? तुम्हारे घर में नरम क्या है?\n"
  "गोलू की पहेली #8 · Golu's Riddles #8 — नए वीडियो रोज़ / A new cartoon every day: https://www.youtube.com/@golu_dost1\n"
  "Riddles & Quiz playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n\n" + LINKS +
  "\n\n#Paheli #KidsLearning #shorts #youtubeshorts #RiddlesForKids #HindiForKids #ToddlerLearning #बच्चोंकीपहेली #KidsQuiz #GoluAndDost #creator #smallcreator")
IG_CAP = ("What's in the bag? A touch riddle for kids in Hindi & English 👜🐘\n"
  "थैले में क्या है? Golu feels with his trunk: नरम — Soft, चिकना — Smooth, खुरदरा — Rough… and why is the bag STILL wiggling? 🐭\n"
  "Try it at home: put a soft toy, a ball and something rough in a cloth bag and let your little one guess by touch 👶\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#RiddlesForKids #SensoryPlay #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiRhymes #ParentingIndia #बच्चोंकीपहेली #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("थैले में क्या है? 👜 What's in the Bag? | Touch Riddle for Kids in Hindi & English | Golu & Dost\n"
  "Golu feels inside a wiggling bag with his trunk: नरम — Soft teddy, चिकनी — Smooth ball, खुरदरा — Rough coconut! Oonie, Mithu and Bunny guess them all… but the bag is STILL wiggling. Who is it? 🐭\n"
  "Can your child guess before Golu's friends? 👶 Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#RiddlesForKids #KidsQuiz #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #ParentingIndia #बच्चोंकीपहेली #GoluAndDost #NurseryRhymes #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP))
    sys.path.insert(0, "/home/claude/golu_pipeline"); import buffer_post as b
    YT_ID, META_ID = sys.argv[1], sys.argv[2]
    posts = [b.yt(None, YT_TITLE, YT_DESC, f"{DATE} 18:00", drive_id=YT_ID),
             b.ig_reel(None, IG_CAP, f"{DATE} 18:00", drive_id=META_ID),
             b.ig_story(None, f"{DATE} 18:05", drive_id=META_ID),
             b.fb_reel(None, FB_CAP, f"{DATE} 18:00", drive_id=META_ID)]
    open(sys.argv[3], "w").write(b.make_job(posts))
