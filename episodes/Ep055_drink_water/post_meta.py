LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-26"   # SATURDAY morning slot 11:00 IST
YT_TITLE = "पानी पियो 💧 | Drink Water Good Habits for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("पानी पियो — बच्चों की अच्छी आदतें हिंदी और इंग्लिश में! Drink water: a good habits cartoon for kids with Golu the baby elephant.\n"
  "Pani piyo, good habits for kids in Hindi, drink water song for kids, acchi aadatein — a bilingual preschool cartoon for toddlers.\n\n"
  "बनी गट-गट पानी पीती है… हिक! हिक! गोलू सिखाता है: बैठकर, धीरे-धीरे, घूँट-घूँट पानी पियो। ठंड में भी पानी पियो!\n"
  "Bunny gulps too fast and gets hiccups. Golu shows how: sit down, sip slowly. Bunny asks for her turn, waits, sits and sips — hiccups gone!\n"
  "प्यास — Thirsty · पानी — Water · धीरे-धीरे — Slowly · बैठो — Sit · ठंड में भी पानी पियो — Drink water in winter too!\n"
  "अच्छी आदतें #3 · Good Habits — रोज़ नई कहानी / A new cartoon every day.\n"
  "Good Habits playlist: https://www.youtube.com/playlist?list=PLRk-0IXu511E\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GoodHabits #KidsLearning #shorts #youtubeshorts #DrinkWater #पानीपियो #HindiForKids #ToddlerLearning #NurseryRhymes #बच्चोंकीकविता #GoluAndDost #creator #smallcreator")
YT_TAGS = "pani piyo, पानी पियो, drink water for kids, drink water song kids, good habits for kids, good habits for kids in hindi, अच्छी आदतें, acchi aadatein, healthy habits kids, hindi cartoon for kids, kids learning hindi english, golu and dost"
IG_CAP = ("Drink water habit for kids in Hindi & English 💧\n"
  "पानी पियो! Bunny gulps too fast — हिक! हिक! — so Golu shows the way: बैठकर, धीरे-धीरे, घूँट-घूँट.\n"
  "Your child learns पानी Water · प्यास Thirsty · धीरे-धीरे Slowly · बैठो Sit — and “ठंड में भी पानी पियो! / Drink water in winter too!” 🙌\n"
  "Play it before snack time and let your little one sip along.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#GoodHabits #DrinkWater #पानीपियो #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("पानी पियो 💧 | Drink Water — Good Habits for Kids in Hindi & English | Golu & Dost\n"
  "Bunny drinks too fast and gets hiccups! Golu shows how: sit down and sip slowly. Bunny asks “मेरी बारी?”, waits, sits and sips — hiccups gone!\n"
  "पानी Water · प्यास Thirsty · धीरे-धीरे Slowly · बैठो Sit · ठंड में भी पानी पियो! Drink water in winter too!\n"
  "Play it before snack time and let your little one sip along 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GoodHabits #DrinkWater #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [all|nyt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; which = sys.argv[4] if len(sys.argv) > 4 else "all"; t = DATE + " 11:00"
        P = []
        if which == "all": P.append(yt(None, YT_TITLE, YT_DESC, t, drive_id=y))
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
