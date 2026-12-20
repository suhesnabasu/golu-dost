LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-20"   # SUNDAY — evening slot 18:00 IST: Instagram + Facebook only (no YouTube on Sunday evening)
YT_TITLE = "याद आती है 💌 | Missing a Friend Story for Kids in Hindi | Golu & Dost #shorts"   # kept for a later YouTube slot
YT_DESC = ("याद आती है — बच्चों की कहानी हिंदी और इंग्लिश में! A feelings story for kids: missing a friend, with Golu the baby elephant.\n"
  "Hindi bedtime story for kids (bachchon ki kahani), feelings for kids, I miss you — a bilingual preschool cartoon.\n\n"
  "चुनमुन नानी के घर गया है और गोलू को उसकी याद आती है। क्या करें? कुछ बनाओ, बात करो!\n"
  "Chunmun has gone to his Nani's house and Golu misses him. What helps? Make something, and talk!\n"
  "याद आती है — I miss you · कुछ बनाओ — Make something · बात करो — Talk\n"
  "गोलू की कहानियाँ #12 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiKahani #KidsLearning #shorts #youtubeshorts #FeelingsForKids #BedtimeStory #HindiForKids #ToddlerLearning #GoluAndDost #creator #smallcreator")
IG_CAP = ("Missing a friend? 💌 A bedtime feelings story for kids in Hindi & English\n"
  "चुनमुन नानी के घर गया है… गोलू को उसकी याद आती है। फिर? कुछ बनाओ ✏️ और बात करो 📱!\n"
  "Your child learns याद आती है = I miss you, and two things that help: make something for them and talk to them. Missing someone is okay — friends come back 💛\n"
  "Ask your little one at the end: तुम्हें किसकी याद आती है? Who do you miss?\n"
  "Know a parent whose child misses Nani or a friend this holiday? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#FeelingsForKids #KidsLearning #ToddlerLearning #BedtimeStory #HindiKahani #HindiForKids #KidsVideos #बच्चोंकीकहानी #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("याद आती है 💌 | Missing a Friend — Feelings Story for Kids in Hindi | Golu & Dost\n"
  "Chunmun has gone to his Nani's house for the holidays and Golu misses him. Bunny wants to run there right now — at night! What helps instead? चुनमुन नानी के घर गया है… गोलू को उसकी याद आती है।\n"
  "याद आती है I miss you · कुछ बनाओ Make something · बात करो Talk. Missing someone is okay — friends come back 💛\n"
  "Ask your little one: who do you miss? तुम्हें किसकी याद आती है?\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FeelingsForKids #KidsLearning #ToddlerLearning #BedtimeStory #HindiKahani #KidsVideos #HindiForKids #बच्चोंकीकहानी #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) == 3:      # post_meta.py <meta id> <out.json>: IG Reel, FB Reel, IG Story (+5 min). Sunday evening: no YouTube.
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        m, o = sys.argv[1:]; t = DATE + " 18:00"
        open(o, "w").write(make_job([ig_reel(None, IG_CAP, t, drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m)]))
