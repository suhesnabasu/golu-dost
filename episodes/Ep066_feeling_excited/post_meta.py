LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-31"   # THURSDAY evening slot 18:00 IST (New Year's Eve)
YT_TITLE = "उत्साहित होना ठीक है 🎉 | Feeling Excited Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("उत्साहित होना ठीक है — बच्चों की कहानी! A feelings story for kids in Hindi and English: what to do when you feel too excited to sleep.\n"
  "Bedtime story in Hindi (sone ki kahani), New Year story for kids, deep breathing for kids, feelings for toddlers — गहरी साँस, शुभ रात्रि.\n\n"
  "नए साल की रात बनी इतनी उत्साहित है कि नींद ही नहीं आ रही — बोइंग, बोइंग! गोलू प्यार से कहता है: “उत्साहित होना ठीक है!” फिर सब मिलकर गहरी साँस लेते हैं — फूल सूँघो… फूँ… बनी पूछती है “मेरी बारी?”, इंतज़ार करती है और बत्ती बुझाती है। सुबह उठेंगे — तो नया साल! 🎉\n"
  "On New Year's Eve Bunny is too excited to sleep! Golu names the feeling — “It's okay to feel excited!” — and everyone takes a deep breath together: smell the flower… blow slowly. Bunny asks for her turn, waits, and switches off the lamp. When we wake up — New Year!\n"
  "उत्साहित Excited · गहरी साँस Deep breath · शुभ रात्रि Good night · नया साल New Year\n"
  "अपने बच्चे के साथ गहरी साँस लीजिए — Try the deep breath together tonight 🌸\n"
  "गोलू की कहानियाँ #17 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiKahani #KidsLearning #shorts #youtubeshorts #BedtimeStory #FeelingsForKids #NewYear #HindiForKids #ToddlerLearning #GoluAndDost #creator #smallcreator")
YT_TAGS = "feeling excited story for kids, उत्साहित होना ठीक है, bedtime story hindi, sone ki kahani, new year story for kids hindi, नए साल की कहानी, deep breathing for kids, गहरी साँस, feelings for kids hindi, bacchon ki kahani, hindi cartoon for kids, golu and dost"
IG_CAP = ("Feeling excited story for kids in Hindi & English 🎉 उत्साहित होना ठीक है!\n"
  "Bunny is too excited to sleep on New Year's Eve — boing, boing! 🐰 Golu names the feeling and everyone takes a deep breath together: smell the flower… blow slowly 🌸\n"
  "Try it with your little one at bedtime tonight — गहरी साँस, शुभ रात्रि! Happy New Year ✨\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#BedtimeStory #FeelingsForKids #NewYear #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("उत्साहित होना ठीक है 🎉 | Feeling Excited Story for Kids in Hindi & English | Golu & Dost\n"
  "Bunny is too excited to sleep on New Year's Eve! Golu says “उत्साहित होना ठीक है — It's okay to feel excited!” and everyone breathes together: फूल सूँघो… फूँ… 🌸\n"
  "Try the deep breath with your child at bedtime — शुभ रात्रि! Happy New Year ✨\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#BedtimeStory #FeelingsForKids #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [all|nyt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; which = sys.argv[4] if len(sys.argv) > 4 else "all"; t = DATE + " 18:00"
        P = []
        if which == "all": P.append(yt(None, YT_TITLE, YT_DESC, t, drive_id=y))
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
