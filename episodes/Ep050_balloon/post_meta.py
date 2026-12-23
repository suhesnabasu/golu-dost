LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-23"   # WEDNESDAY evening slot 18:00 IST. YouTube: 23 Dec already holds the calendar's YouTube post (Buffer 1/day) -> pending_posts
YT_TITLE = "गुब्बारा कार्टून 😂 Golu Masti #2 | Funny Balloon Cartoon for Kids in Hindi #shorts"
YT_DESC = ("मज़ेदार कार्टून: गोलू का गुब्बारा बार-बार वापस आ जाता है! A funny balloon cartoon for kids in Hindi & English with Golu the baby elephant.\n"
  "Funny cartoon for kids, बच्चों का कार्टून, comedy cartoon in Hindi, New Year balloon cartoon — no words, just giggles and BOING!\n\n"
  "Golu wants to hang his red balloon on the New Year garland… टप! It floats back — बोइंग! Bunny asks “मेरी बारी?”, waits, and swats it — टप-टप-टप! "
  "Golu takes a giant breath — फूँ! WHOOSH! Mithu gets a party hat… and then? चिपक गया! STUCK! हा-हा! HA-HA!\n"
  "गोलू मस्ती #2 · Golu Masti — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FunnyCartoon #KidsCartoon #shorts #youtubeshorts #HindiCartoon #बच्चोंकाकार्टून #KidsLearning #HindiForKids #ToddlerLearning #KidsVideos #GoluAndDost #creator #smallcreator")
YT_TAGS = "funny cartoon for kids, balloon cartoon, गुब्बारा, bachon ka cartoon, बच्चों का कार्टून, hindi cartoon for kids, comedy cartoon hindi, new year cartoon for kids, golu masti, golu and dost, cartoon for kids hindi, elephant cartoon"
IG_CAP = ("Funny balloon cartoon for kids 🎈😂 Hindi & English\n"
  "Golu's red balloon keeps coming back — बोइंग! BOING! A silent slapstick with no words, just giggles: watch what happens after the BIG फूँ! WHOOSH!\n"
  "Count the BOINGs with your little one and laugh together 😄\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#FunnyCartoon #KidsCartoon #BalloonCartoon #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #बच्चोंकाकार्टून #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("गुब्बारा वापस आया! 🎈😂 | Golu Masti #2 — The Boomerang Balloon | Funny Cartoon for Kids in Hindi | Golu & Dost\n"
  "Golu's red balloon keeps landing on his head — बोइंग! Bunny asks “मेरी बारी?” and swats it, Golu blows a giant फूँ!… and then it gets STUCK! चिपक गया! 😂\n"
  "A silent comedy for little ones — count the BOINGs together!\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FunnyCartoon #KidsCartoon #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #बच्चोंकाकार्टून #HindiCartoon #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow|like|share", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) == 4:      # post_meta.py <meta id> <ep49 meta id> <out.json>: IG Reel + FB Reel 18:00, IG Story 18:05 + pending Ep49 IG Story 23 Dec 11:05
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        m, m49, o = sys.argv[1:]; t = DATE + " 18:00"
        posts = [ig_reel(None, IG_CAP, t, drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m)]
        if m49 != "-": posts.append(ig_story(None, DATE + " 11:05", drive_id=m49))
        open(o, "w").write(make_job(posts))
