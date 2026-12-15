LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-16"   # Wednesday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "अक्कड़ बक्कड़ बम्बे बो | Hindi Rhymes for Kids | Golu & Dost #shorts"
YT_DESC = ("अक्कड़ बक्कड़ बम्बे बो — बच्चों की कविता हिंदी और इंग्लिश में! Akkad Bakkad Bambe Bo, a Hindi rhyme for kids with Golu.\n"
  "एक झूला, चार दोस्त… किसकी बारी? One swing, four friends — whose turn is it? Hindi rhymes for kids, nursery rhymes Hindi, 80 90 100 in Hindi.\n\n"
  "अक्कड़ बक्कड़ बम्बे बो, अस्सी नब्बे पूरे सौ, सौ में लगा धागा, चोर निकल के भागा!\n"
  "अस्सी — Eighty · नब्बे — Ninety · सौ — One hundred\n"
  "सबकी बारी आएगी — Everyone gets a turn! 🧶\n"
  "गोलू की कविता #10 · Golu's Rhymes — traditional rhyme with our own music. नए वीडियो रोज़ — A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n\n" + LINKS +
  "\n\n#HindiRhymes #KidsLearning #shorts #youtubeshorts #AkkadBakkad #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
IG_CAP = ("Akkad Bakkad Bambe Bo — Hindi rhyme for kids 🧶 with Golu!\n"
  "अक्कड़ बक्कड़ बम्बे बो, अस्सी नब्बे पूरे सौ… एक झूला, चार दोस्त — किसकी बारी? 🎠\n"
  "A fair way to choose whose turn it is, plus 80, 90, 100 in Hindi & English. Play it on your fingers with your little one! 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#AkkadBakkad #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #TakingTurns #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("अक्कड़ बक्कड़ बम्बे बो | Hindi Rhymes for Kids | Golu & Dost\n"
  "One swing, four friends — whose turn is it? 🎠 Golu's red yarn ball hops from friend to friend: अस्सी, नब्बे, पूरे सौ! Who will swing first? सबकी बारी आएगी — everyone gets a turn!\n"
  "Did you play अक्कड़ बक्कड़ as a child? Play it with your little one today 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#AkkadBakkad #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
    if len(sys.argv) == 4:      # post_meta.py <yt id> <meta id> <out.json>
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:]; t = DATE + " 11:00"
        open(o, "w").write(make_job([yt(None, YT_TITLE, YT_DESC, t, drive_id=y), ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]))
