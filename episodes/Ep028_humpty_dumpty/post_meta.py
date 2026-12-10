LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-10"   # Thursday — morning slot 11:00 IST (stale next_post_date_11 = 9 Dec, run started after that slot)
YT_TITLE = "हम्प्टी डम्प्टी | Humpty Dumpty Rhyme in Hindi & English for Kids | Golu & Dost #shorts"
YT_DESC = ("हम्प्टी डम्प्टी — बच्चों की कविता हिंदी और इंग्लिश में! Humpty Dumpty nursery rhyme in Hindi & English for kids with Golu.\n"
  "ऊपर और नीचे सीखो — Learn opposites Up and Down. Hindi rhymes for kids, nursery rhymes Hindi.\n\n"
  "हम्प्टी डम्प्टी, बैठा ऊपर… गिरा नीचे! पर रजाई ने बचा लिया — बोइंग! फिर से ऊपर!\n"
  "Humpty Dumpty sat on a wall, Humpty Dumpty had a great fall! His friends caught him softly, no bump at all!\n"
  "⬆ ऊपर — Up   ⬇ नीचे — Down\n"
  "ऊँचाई पर, ध्यान से! — Be careful up high!\n"
  "गोलू की कविता #7 · Golu's Rhymes — रोज़ नई कहानी / A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n\n" + LINKS +
  "\n\n#HindiRhymes #NurseryRhymes #shorts #youtubeshorts #KidsLearning #HumptyDumpty #बच्चोंकीकविता #HindiForKids #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = ["humpty dumpty", "हम्प्टी डम्प्टी", "humpty dumpty hindi", "humpty dumpty rhyme", "hindi rhymes for kids", "nursery rhymes hindi",
           "बच्चों की कविता", "up and down for kids", "ऊपर नीचे", "opposites for kids", "kids songs hindi", "golu and dost", "cartoon for kids hindi", "hindi english rhymes"]
IG_CAP = ("Humpty Dumpty rhyme in Hindi & English for kids 🥚⬆⬇ Learn Up and Down with Golu!\n"
  "हम्प्टी डम्प्टी बैठा ऊपर… गिरा नीचे! पर दोस्तों ने रजाई से बचा लिया — बोइंग! ऊपर — Up, नीचे — Down!\n"
  "Sing along and do it with your little one: हाथ ऊपर! हाथ नीचे! 🙌 Hands up, hands down!\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#HumptyDumpty #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("हम्प्टी डम्प्टी | Humpty Dumpty Rhyme in Hindi & English for Kids | Golu & Dost\n"
  "Humpty sits ऊपर (up) on the wall… and falls नीचे (down)! Bunny and Golu save him with a soft quilt — boing, back up! Learn opposites Up & Down with a sing-along rhyme.\n"
  "ऊँचाई पर, ध्यान से! — Be careful up high! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HumptyDumpty #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP))
