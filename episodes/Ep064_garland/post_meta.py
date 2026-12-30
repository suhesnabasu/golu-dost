LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-30"   # WEDNESDAY evening slot 18:00 IST. YouTube: 30 Dec already holds Ep40 18:00 (Buffer YouTube 1/day) -> pending_posts
YT_TITLE = "Golu Masti #3 😂 माला गिर गई! | The Slippy Garland | Funny Cartoon #shorts"
YT_DESC = ("मज़ेदार कार्टून: नए साल के लिए गोलू गेंदे की माला टाँगता है… पर माला बार-बार गिर जाती है! A funny New Year cartoon for kids in Hindi & English.\n"
  "Funny cartoon for kids, बच्चों का कार्टून, comedy cartoon in Hindi, New Year cartoon — no words, just giggles, BOING and SWOOSH!\n\n"
  "Golu hooks one end — गिर गई! FLOP! He hooks the other — फिसल गई! SLIP! Bunny asks with a “?”, waits, holds an end… but she can't stop hopping — बोइंग-बोइंग! "
  "Golu lifts the middle on tiptoe — सर्र! SWOOSH! — and wears it as a wig 😂 Then Mithu flies in with a clever idea… ता-दा! TA-DA!\n"
  "गोलू मस्ती #3 · Golu Masti — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FunnyCartoon #KidsCartoon #shorts #youtubeshorts #HindiCartoon #NewYearCartoon #बच्चोंकाकार्टून #KidsLearning #HindiForKids #ToddlerLearning #KidsVideos #GoluAndDost #creator #smallcreator")
YT_TAGS = "funny cartoon for kids, new year cartoon for kids, गेंदे की माला, marigold garland, bachon ka cartoon, बच्चों का कार्टून, hindi cartoon for kids, comedy cartoon hindi, golu masti, golu and dost, cartoon for kids hindi, elephant cartoon, नया साल"
IG_CAP = ("Funny New Year cartoon for kids 🌼😂 Hindi & English\n"
  "Golu wants to hang a marigold garland for New Year — but it keeps slipping! गिर गई! FLOP! A silent slapstick with no words, just giggles: watch how Mithu solves it 🦜\n"
  "Count the BOINGs with your little one and laugh together 😄\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#FunnyCartoon #KidsCartoon #NewYearCartoon #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #बच्चोंकाकार्टून #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("माला गिर गई! 🌼😂 | Golu Masti #3 — The Slippy Garland | Funny New Year Cartoon for Kids in Hindi | Golu & Dost\n"
  "Golu hooks one end of the marigold garland… and the other end slips! Bunny tries to help (hop-hop-BOING!), Golu ends up wearing it like a wig — and Mithu has the clever idea. ता-दा! 😂\n"
  "A silent comedy for little ones — laugh together!\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FunnyCartoon #KidsCartoon #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #बच्चोंकाकार्टून #NewYearCartoon #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow|like|share", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) == 3:      # post_meta.py <meta id> <out.json>
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        m, o = sys.argv[1:]; t = DATE + " 18:00"
        posts = [ig_reel(None, IG_CAP, t, drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m)]
        st = json.load(open("/home/claude/golu_state.json"))
        p42 = [p for p in st["pending_posts"] if p["what"].startswith("Ep42 YouTube")][0]["post"]
        p42 = dict(p42); p42["dueAt"] = "2027-01-07T12:30:00.000Z"; posts.append(p42)     # backlog probe: Ep42 YouTube 7 Jan 18:00 IST
        open(o, "w").write(make_job(posts))
