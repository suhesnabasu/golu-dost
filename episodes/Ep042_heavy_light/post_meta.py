LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-18"   # Friday — evening slot 18:00 IST
YT_TITLE = "भारी या हल्का? ⚖️ पहेली | Heavy or Light for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("भारी या हल्का? बच्चों की पहेली हिंदी और इंग्लिश में! Heavy and light for kids, with Golu the baby elephant and a big seesaw.\n"
  "Learn heavy and light in Hindi (bhari halka), opposites for kids, paheli for kids — a bilingual preschool cartoon.\n\n"
  "छोटा नारियल या बड़ा गुब्बारा… कौन-सा भारी है? सी-सॉ बताएगा!\n"
  "A small coconut or a BIG balloon: which one is heavy? Guess before the seesaw moves! Big is not always heavy.\n"
  "भारी — Heavy · हल्का — Light · बराबर — Equal\n"
  "गोलू की पहेली #9 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Riddles & Quiz playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#KidsLearning #HeavyAndLight #shorts #youtubeshorts #पहेली #OppositesForKids #HindiForKids #ToddlerLearning #KidsQuiz #GoluAndDost #creator #smallcreator")
IG_CAP = ("Heavy or light? ⚖️ A seesaw riddle for kids in Hindi & English\n"
  "भारी या हल्का? छोटा नारियल 🥥 या बड़ा गुब्बारा 🎈… कौन-सा भारी है? सी-सॉ बताएगा!\n"
  "Your child learns भारी = Heavy, हल्का = Light, बराबर = Equal, and that big is not always heavy. Pause and let them guess first! 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#HeavyAndLight #KidsLearning #ToddlerLearning #OppositesForKids #KidsQuiz #HindiForKids #KidsVideos #पहेली #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("भारी या हल्का? ⚖️ पहेली | Heavy or Light Riddle for Kids in Hindi | Golu & Dost\n"
  "A small coconut or a BIG balloon — which one is heavy? Golu's seesaw has the answer! छोटा नारियल या बड़ा गुब्बारा… कौन-सा भारी है?\n"
  "भारी Heavy · हल्का Light · बराबर Equal. Let your little one guess before the seesaw moves, then try it at home with a spoon and a feather 🪶\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HeavyAndLight #KidsLearning #ToddlerLearning #OppositesForKids #KidsQuiz #KidsVideos #HindiForKids #ParentingIndia #पहेली #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), IG_CAP.count("#"))
    if len(sys.argv) == 4:      # post_meta.py <yt id> <meta id> <out.json>: IG Reel, IG Story, FB Reel now; YouTube last
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:]; t = DATE + " 18:00"
        open(o, "w").write(make_job([ig_reel(None, IG_CAP, t, drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), yt(None, YT_TITLE, YT_DESC, t, drive_id=y)]))
