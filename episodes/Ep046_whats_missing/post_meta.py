LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-21"   # MONDAY evening slot 18:00 IST. YouTube: 21 Dec already has the calendar's YouTube post (1/day) + queue 10/10 -> pending_posts
YT_TITLE = "क्या गायब है? 🧤 पहेली | What's Missing? Riddle for Kids | Golu & Dost #shorts"
YT_DESC = ("क्या गायब है? बच्चों की पहेली हिंदी और इंग्लिश में! A What's Missing memory game for kids with Golu the baby elephant.\n"
  "Paheli for kids, riddles for kids in Hindi, memory game for toddlers, winter clothes in Hindi (topi, dastana, muffler, moza) — a bilingual preschool cartoon.\n\n"
  "टोपी, दस्ताना, मफ़लर, मोज़ा… आँखें बंद! एक, दो, तीन! अब बताओ — क्या गायब है?\n"
  "Look at the cap, mitten, muffler and sock, close your eyes… one thing is gone! Can you tell what's missing? Then Bunny waits for her turn and hides one too.\n"
  "गायब — Missing · टोपी — Cap · दस्ताना — Mitten · मफ़लर — Muffler · मोज़ा — Sock\n"
  "गोलू की पहेली #10 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Riddles & Quiz playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#पहेली #KidsLearning #shorts #youtubeshorts #WhatsMissing #MemoryGame #HindiForKids #ToddlerLearning #KidsQuiz #WinterClothes #GoluAndDost #creator #smallcreator")
YT_TAGS = "kya gayab hai, क्या गायब है, paheli for kids, पहेली, riddles for kids hindi, what's missing game, memory game for kids, winter clothes in hindi, topi dastana, bachon ki paheli, hindi cartoon for kids, golu and dost"
IG_CAP = ("What's missing? 🧤 A memory game for kids in Hindi & English\n"
  "टोपी, दस्ताना, मफ़लर, मोज़ा… आँखें बंद! एक, दो, तीन! अब बताओ — क्या गायब है?\n"
  "Your child learns गायब = Missing and 4 winter words: टोपी Cap · दस्ताना Mitten · मफ़लर Muffler · मोज़ा Sock — and practises looking and remembering 👀\n"
  "Play it at home too: put 4 things on the bed, hide one, and ask “क्या गायब है?”\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#WhatsMissing #MemoryGame #KidsQuiz #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #पहेली #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("क्या गायब है? 🧤 | What's Missing? — Memory Riddle for Kids in Hindi & English | Golu & Dost\n"
  "Four winter things on Golu's rajai… close your eyes… one is gone! Can your little one tell what's missing? Then Bunny asks “मेरी बारी?” and hides one too.\n"
  "गायब Missing · टोपी Cap · दस्ताना Mitten · मफ़लर Muffler · मोज़ा Sock\n"
  "Play it at home: put 4 things on the bed, hide one, and ask “क्या गायब है?” 👀\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#WhatsMissing #KidsQuiz #KidsLearning #ToddlerLearning #MemoryGame #KidsVideos #HindiForKids #पहेली #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) == 3:      # post_meta.py <meta id> <out.json>: IG Reel, FB Reel 18:00, IG Story 18:05 (no YouTube: 21 Dec YouTube is full)
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        m, o = sys.argv[1:]; t = DATE + " 18:00"
        open(o, "w").write(make_job([ig_reel(None, IG_CAP, t, drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m)]))
