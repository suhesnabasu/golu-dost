LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-20"   # Sunday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "थप-थप केक 🎂 Pat a Cake | Hindi Rhymes for Kids | Golu & Dost #shorts"
YT_DESC = ("थप-थप केक — Pat a Cake in Hindi and English! बच्चों की कविता with Golu the baby elephant.\n"
  "Hindi rhymes for kids, nursery rhymes in Hindi, patty cake for toddlers — and B for Bunny, M for Mithu, G for Golu!\n\n"
  "गोलू आटा थपथपाता है, बेलता है और B लिखता है… पर B किसके लिए? बनी के लिए! फिर M मिठू का और G गोलू का — सबके लिए केक!\n"
  "Golu pats the dough, rolls it and marks it with B… but B for whom? B for Bunny! Then M for Mithu and G for Golu: cake for everyone!\n"
  "थप-थप, थप-थप, केक बनाओ! जल्दी-जल्दी, जल्दी बनाओ! बेलो, थपथपाओ, B लिख दो! मम्मी सेंकें, सबको दो!\n"
  "थपथपाओ — Pat · बेलो — Roll · लिखो — Mark\n"
  "ओवन? बड़ों का काम! The oven is for grown-ups only.\n"
  "गोलू की कविता #12 · Golu's Rhymes — traditional rhyme with our own Hindi words and our own music. नए वीडियो रोज़ — A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\nChannel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #KidsLearning #shorts #youtubeshorts #PatACake #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
IG_CAP = ("Pat a Cake in Hindi & English 🎂 with Golu!\n"
  "थपथपाओ, बेलो, B लिखो… पर B किसके लिए? बनी के लिए! फिर M मिठू का, G गोलू का — सबके लिए केक 🧁\n"
  "Your little one learns थपथपाओ Pat · बेलो Roll · लिखो Mark — and the first letter of a friend's name. Clap along! 👏\n"
  "Oven? Grown-ups only.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#PatACake #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #ABCforKids #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("थप-थप केक 🎂 | Pat a Cake | Hindi Rhymes for Kids | Golu & Dost\n"
  "Golu pats, rolls and marks the cake with B… but B for whom? Watch who gets a letter, and what Mummy does with the oven 🧁\n"
  "Ask your little one: what's YOUR letter? Clap along with थप-थप! 👶 Send this to a parent of a toddler 📩\n"
  "Oven? Grown-ups only.\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#PatACake #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ABCforKids #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
    sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
    if len(sys.argv) >= 4:      # post_meta.py <which: yt|meta|story|all> <drive id> <out.json> [IST time]
        w, d, o = sys.argv[1:4]; t = sys.argv[4] if len(sys.argv) > 4 else DATE + " 11:00"
        P = {"yt": lambda: [yt(None, YT_TITLE, YT_DESC, t, drive_id=d)], "ig": lambda: [ig_reel(None, IG_CAP, t, drive_id=d)],
             "fb": lambda: [fb_reel(None, FB_CAP, t, drive_id=d)], "story": lambda: [ig_story(None, t, drive_id=d)]}
        posts = sum((P[x]() for x in w.split(",")), [])
        open(o, "w").write(make_job(posts)); print("wrote", o, len(posts))
