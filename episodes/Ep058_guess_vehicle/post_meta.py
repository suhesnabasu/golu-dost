LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-27"   # SUNDAY evening slot 18:00 IST -> Instagram + Facebook only (no YouTube on Sunday evenings)
YT_TITLE = "गाड़ी पहचानो 🚲 पहेली | Guess the Vehicle Riddle for Kids | Golu & Dost #shorts"
YT_DESC = ("गाड़ी पहचानो — बच्चों की पहेली हिंदी और इंग्लिश में! Guess the vehicle riddle for kids with Golu the baby elephant.\n"
  "Vehicle names for kids in Hindi & English, gaadi pehchano, bachon ki paheliyan — a bilingual preschool cartoon quiz.\n\n"
  "ट्रिंग-ट्रिंग! पीं-पीं! घर्र-घर्र! भूसे के ढेर के पीछे कौन-सी गाड़ी है? पहले सुनो, फिर बताओ!\n"
  "A bell, a horn, a whirr… which vehicle is hiding behind the haystack? Listen to the sound, look at the clue and guess before Golu!\n"
  "साइकिल — Cycle · स्कूटर — Scooter · हेलीकॉप्टर — Helicopter\n"
  "गोलू की पहेली #12 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Riddles & Quiz playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n"
  "Vehicles playlist: https://www.youtube.com/playlist?list=PLX4RVbPZ3zRw\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#KidsQuiz #VehiclesForKids #shorts #youtubeshorts #KidsLearning #HindiForKids #ToddlerLearning #बच्चोंकीपहेली #GoluAndDost #creator #smallcreator")
YT_TAGS = "guess the vehicle, vehicle riddles for kids, गाड़ी पहचानो, gaadi pehchano, vehicle names for kids in hindi, बच्चों की पहेली, bachon ki paheli, cycle scooter helicopter, kids quiz hindi, vehicle sounds for kids, hindi cartoon for kids, golu and dost"
IG_CAP = ("Guess the vehicle! Vehicle riddle for kids in Hindi & English 🚲🛵🚁\n"
  "ट्रिंग-ट्रिंग! पीं-पीं! घर्र-घर्र! Something is hiding behind the haystack… Bunny asks “मेरी बारी?”, waits, listens first — and gets it right!\n"
  "Your child learns साइकिल Cycle · स्कूटर Scooter · हेलीकॉप्टर Helicopter + पहिये Wheels · घंटी Bell · पंखे Blades.\n"
  "Pause at “बताओ!” and let your little one guess first 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#VehiclesForKids #KidsQuiz #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("कौन-सी गाड़ी? 🚲 | Guess the Vehicle — Riddle for Kids in Hindi & English | Golu & Dost\n"
  "A bell, a horn, a whirr… which vehicle is hiding behind the haystack? Bunny waits for her turn, listens first — and guesses right! 🛵🚁\n"
  "साइकिल Cycle · स्कूटर Scooter · हेलीकॉप्टर Helicopter · “पहले सुनो, फिर बताओ! — Listen first, then guess!”\n"
  "Pause at “बताओ!” and let your child answer first 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#VehiclesForKids #KidsQuiz #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [all|nyt] [extra_json]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        import json
        y, m, o = sys.argv[1:4]; which = sys.argv[4] if len(sys.argv) > 4 else "nyt"; t = DATE + " 18:00"
        P = []
        if which == "all": P.append(yt(None, YT_TITLE, YT_DESC, t, drive_id=y))
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        if len(sys.argv) > 5: P += json.load(open(sys.argv[5]))
        open(o, "w").write(make_job(P))
