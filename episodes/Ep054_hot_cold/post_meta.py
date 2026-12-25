LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-25"   # FRIDAY evening slot 18:00 IST. YouTube: 25 Dec already holds the calendar's YouTube post (Buffer YouTube 1/day) -> pending_posts
YT_TITLE = "गरम या ठंडा? पहेली 🥛 | Hot or Cold Riddle for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("गरम या ठंडा? बच्चों की पहेली हिंदी और इंग्लिश में! A Hot or Cold riddle for kids with Golu the baby elephant.\n"
  "Paheli for kids, hot and cold for kids, garam thanda, riddles for kids in Hindi — a bilingual preschool cartoon for toddlers.\n\n"
  "दूध, आइसक्रीम, रोटी, बर्फ़ वाला पानी… देखो और बताओ — गरम या ठंडा? भाप उठे तो गरम! बर्फ़ हो तो ठंडा!\n"
  "Look for the clue: steam means hot, ice and frost mean cold. Bunny waits for her turn and reads the steam herself.\n"
  "गरम — Hot · ठंडा — Cold · भाप — Steam · बर्फ़ — Ice · छूना नहीं, बड़ों से पूछो — Don't touch, ask a grown-up!\n"
  "गोलू की पहेली #11 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Riddles & Quiz playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#पहेली #KidsLearning #shorts #youtubeshorts #HotAndCold #HindiForKids #ToddlerLearning #KidsQuiz #NurseryRhymes #बच्चोंकीकविता #GoluAndDost #creator #smallcreator")
YT_TAGS = "garam ya thanda, गरम या ठंडा, hot and cold for kids, hot or cold riddle, paheli for kids, पहेली, paheliyan for kids in hindi, hindi riddles for kids, opposites for kids hindi, kids quiz hindi english, cartoon for kids hindi, golu and dost"
IG_CAP = ("Hot or cold? 🥛🍦 A riddle for kids in Hindi & English\n"
  "गरम या ठंडा? Golu looks for the clue: भाप उठे तो गरम, बर्फ़ हो तो ठंडा!\n"
  "Your child learns गरम Hot · ठंडा Cold · भाप Steam · बर्फ़ Ice — and the safety rule “छूना नहीं, बड़ों से पूछो! / Don't touch — ask a grown-up!” 🙌\n"
  "Pause at every “तुम बताओ!” and let your little one shout the answer.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#HotAndCold #KidsQuiz #पहेली #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("गरम या ठंडा? 🥛 | Hot or Cold? — Riddle for Kids in Hindi & English | Golu & Dost\n"
  "Milk, ice cream, roti, water with ice… look for the clue and tell Golu: hot or cold? Steam means hot, ice means cold! Bunny asks “मेरी बारी?” and reads the steam herself.\n"
  "गरम Hot · ठंडा Cold · भाप Steam · बर्फ़ Ice · छूना नहीं, बड़ों से पूछो! Don't touch — ask a grown-up!\n"
  "Pause at every “तुम बताओ!” and let your little one answer 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HotAndCold #KidsQuiz #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 3:      # post_meta.py <meta id> <out.json> [ig|fb|all]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        m, o = sys.argv[1:3]; which = sys.argv[3] if len(sys.argv) > 3 else "all"; t = DATE + " 18:00"
        P = []
        if which in ("all", "ig"): P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m)]
        if which in ("all", "fb"): P += [fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
