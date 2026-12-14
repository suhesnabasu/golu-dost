LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-15"   # Tuesday — morning slot 11:00 IST (YouTube that day: Ep36 11:00 + evening 18:00; 15:00 story is IG+FB only)
YT_TITLE = "खिलौने समेटो 🧸 | Tidy Up Toys | Good Habits for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("खिलौने समेटो — बच्चों की अच्छी आदतें हिंदी और इंग्लिश में! Tidy up toys — good habits for kids in Hindi & English with Golu.\n"
  "Achhi aadatein for kids: play, then tidy up! खेलो, फिर समेटो!\n\n"
  "📦 डिब्बा — Box\n🗄️ अलमारी — Cupboard\n✨ साफ़ — Clean\n"
  "Golu wobbles on a toy car, Bunny can't find her ball… so everyone tidies up together — blocks in the box, car and teddy in the cupboard — and the ball turns up! तुम्हारे खिलौने कहाँ रहते हैं?\n"
  "अच्छी आदतें #2 · Good Habits #2 — नए वीडियो रोज़ / A new cartoon every day: https://www.youtube.com/@golu_dost1\n"
  "Good Habits playlist: https://www.youtube.com/playlist?list=PLRk-0IXu511E\n\n" + LINKS +
  "\n\n#GoodHabits #KidsLearning #shorts #youtubeshorts #TidyUp #HindiForKids #ToddlerLearning #अच्छीआदतें #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = ["good habits for kids", "tidy up toys", "achhi aadatein", "अच्छी आदतें", "खिलौने समेटो", "khilone samet lo", "clean up for kids",
           "good habits for kids in hindi", "bacchon ki achhi aadatein", "बच्चों की अच्छी आदतें", "toddler routine", "hindi kids cartoon",
           "preschool learning hindi english", "golu and dost", "kids good manners hindi"]
IG_CAP = ("Tidy up toys — good habits for kids in Hindi & English 🧸📦\n"
  "खेलो, फिर समेटो! Golu, Bunny and Mithu tidy the playroom: डिब्बा — Box, अलमारी — Cupboard, साफ़ — Clean… and Bunny's lost ball turns up!\n"
  "Play it before clean-up time and let your little one put one toy away with Golu 👶\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#GoodHabits #TidyUp #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiRhymes #ParentingIndia #बच्चोंकीकविता #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("खिलौने समेटो 🧸 Tidy Up Toys | Good Habits for Kids in Hindi & English | Golu & Dost\n"
  "Golu wobbles on a toy car and Bunny can't find her ball — time to tidy up! Blocks in the डिब्बा — Box, car and teddy in the अलमारी — Cupboard, and the room is साफ़ — Clean. खेलो, फिर समेटो! — Play, then tidy up!\n"
  "Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GoodHabits #TidyUp #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #ParentingIndia #बच्चोंकीकविता #GoluAndDost #NurseryRhymes #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP))
    sys.path.insert(0, "/home/claude/golu_pipeline"); import buffer_post as b
    YT_ID, META_ID = sys.argv[1], sys.argv[2]
    posts = [b.yt(None, YT_TITLE, YT_DESC, f"{DATE} 11:00", drive_id=YT_ID),
             b.ig_reel(None, IG_CAP, f"{DATE} 11:00", drive_id=META_ID),
             b.ig_story(None, f"{DATE} 11:05", drive_id=META_ID),
             b.fb_reel(None, FB_CAP, f"{DATE} 11:00", drive_id=META_ID)]
    open(sys.argv[3], "w").write(b.make_job(posts))
