LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-13"   # Sunday — morning slot 11:00 IST (next_post_date_11 was the stale 12 Dec; that slot had passed)
YT_TITLE = "आकार सीखो ⭐ तारा, दिल, आयत | Learn Shapes for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("आकार सीखो — तारा, दिल और आयत! Learn shapes for kids in Hindi and English with Golu: star, heart, rectangle.\n"
  "Shapes for kids, aakar ke naam, आकार के नाम — a bilingual preschool learning cartoon.\n\n"
  "आंगनवाड़ी में आकार का दिन! कागज़ का तारा गोलू की नाक पर गिरा — पाँच नोकें, ये है तारा! दिल उड़कर मिठू की टोपी बना, और बनी ने अपनी बारी का इंतज़ार करके बताया — आयत, जैसे खिड़की!\n"
  "Shape day at school: a paper star (5 points), a heart (Mithu's new hat!) and a rectangle (2 long sides, 2 short sides — like a window).\n"
  "चलो फिर से! तारा, दिल, आयत — Star, heart, rectangle!\n"
  "गोलू के आकार #2 · Golu's Shapes — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#LearnShapes #KidsLearning #shorts #youtubeshorts #HindiForKids #ToddlerLearning #ShapesForKids #AakarKeNaam #बच्चोंकीकविता #GoluAndDost #creator #smallcreator")
IG_CAP = ("Learn shapes for kids in Hindi & English ⭐❤️🟩\n"
  "तारा (Star), दिल (Heart), आयत (Rectangle) — Golu's paper star lands on his nose, the heart becomes Mithu's hat, and Bunny waits for her turn to say 'आयत!' 🐰\n"
  "Pause at 'तुम बताओ! You tell!' and let your little one answer first 👶 — then find a rectangle at home (a window? a book?)\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#LearnShapes #ShapesForKids #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #Preschool #ParentingIndia #बच्चोंकीकविता #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("आकार सीखो | Learn Shapes for Kids in Hindi & English | Golu & Dost\n"
  "Star ⭐ (five points!), heart ❤️ and rectangle 🟩 (two long sides, two short sides — like a window). Can your child say them before Golu's friends?\n"
  "तारा, दिल, आयत — watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#LearnShapes #ShapesForKids #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #Preschool #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
