LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-24"   # THURSDAY morning slot 11:00 IST (Christmas Eve)
YT_TITLE = "गिनती 1 से 10 🎄 | Counting 1 to 10 for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("गिनती 1 से 10 सीखो — एक, दो, तीन… दस! Learn counting 1 to 10 for kids in Hindi and English with Golu the baby elephant.\n"
  "Hindi ginti 1 se 10, counting numbers for toddlers, Christmas tree counting — a bilingual preschool cartoon.\n\n"
  "क्रिसमस की शाम! गोलू अपनी सूंड से पेड़ पर गेंदें लगाता है — एक से छह, बनी पूछती है “मेरी बारी?” और सात, आठ, नौ लगाती है… और दस — सबसे ऊपर तारा! फिर बत्तियाँ जगमग!\n"
  "On Christmas Eve Golu decorates a little tree with his trunk — one to six — Bunny asks for her turn and hangs seven, eight, nine, and number ten is the shining star on top!\n"
  "एक One · दो Two · तीन Three · चार Four · पाँच Five · छह Six · सात Seven · आठ Eight · नौ Nine · दस Ten\n"
  "गोलू सीखो #3 · Learn with Golu — रोज़ नई कहानी / A new cartoon every day. क्रिसमस मुबारक! Merry Christmas!\n"
  "Channel: https://www.youtube.com/@golu_dost1\nCounting playlist: https://www.youtube.com/playlist?list=PLeekzJ37JFe0\n\n" + LINKS +
  "\n\n#Counting #KidsLearning #shorts #youtubeshorts #गिनती #HindiForKids #ToddlerLearning #Numbers #ChristmasForKids #GoluAndDost #creator #smallcreator")
YT_TAGS = "counting 1 to 10, ginti 1 se 10, गिनती 1 से 10, hindi counting for kids, counting for kids, numbers for kids, ek do teen, 1 to 10 numbers, christmas counting, christmas tree for kids, learn numbers hindi english, hindi cartoon for kids, golu and dost"
IG_CAP = ("Counting 1 to 10 for kids in Hindi & English 🎄\n"
  "एक, दो, तीन… दस! Golu decorates a little Christmas tree — one ornament for every number, and number ten is the star on top ⭐\n"
  "Your child counts 1–10 in two languages, and Bunny learns to ask “मेरी बारी?” and wait for her turn 💛\n"
  "Play it at home: count spoons, socks or blocks together — “एक, दो, तीन…”\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n"
  "क्रिसमस मुबारक! Merry Christmas! 🎄\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#Counting #गिनती #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #ChristmasForKids #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("गिनती 1 से 10 🎄 | Counting 1 to 10 for Kids in Hindi & English | Golu & Dost\n"
  "Christmas Eve at Golu's house: एक (One), दो (Two), तीन (Three)… Golu hangs an ornament for every number with his trunk, Bunny asks “मेरी बारी?” and hangs सात, आठ, नौ — and दस (Ten) is the shining star on top! ⭐\n"
  "Play it at home: count 10 things together in Hindi and English 🧡\n"
  "Send it to a parent of a toddler 📩 क्रिसमस मुबारक! Merry Christmas!\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#Counting #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #गिनती #ChristmasForKids #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [skip_yt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; t = DATE + " 11:00"
        P = [] if len(sys.argv) > 4 else [yt(None, YT_TITLE, YT_DESC, t, drive_id=y)]
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
