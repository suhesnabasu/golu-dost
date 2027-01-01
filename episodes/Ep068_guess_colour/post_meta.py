LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2027-01-01"   # FRIDAY evening slot 18:00 IST (New Year's Day)
YT_TITLE = "कौन-सा रंग? 🎨 रंगों की पहेली | Guess the Colour Riddle for Kids | Golu & Dost #shorts"
YT_DESC = ("रंगों की पहेली — कौन-सा रंग? Guess the colour riddle for kids in Hindi and English with Golu the baby elephant.\n"
  "Learn colours for kids — rang sikho, नीला पीला हरा, blue yellow green, paheliyan for kids, बच्चों की पहेली, cartoon for kids Hindi.\n\n"
  "नए साल पर गोलू को मिला जादू का ब्रश! पर एक झटके में सारे रंग ब्रश में चले गए — “अरे! रंग कहाँ गए?” पहेली बूझो, रंग वापस लाओ: आसमान का रंग? सूरज का रंग? पत्तों का रंग? बनी पूछती है “मेरी बारी?”, इंतज़ार करती है और सही जवाब देती है! 🎨\n"
  "Golu's new magic paintbrush swishes every colour away! Solve three riddles to bring them back: the sky, the sun and the mango leaves. Pause and answer before Golu!\n"
  "नीला Blue · पीला Yellow · हरा Green\n"
  "गोलू की पहेली #14 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Riddles playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n"
  "Learn Colours playlist: https://www.youtube.com/playlist?list=PLA7Di3YiMmRw\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#LearnColours #KidsLearning #shorts #youtubeshorts #Colours #रंग #पहेली #KidsQuiz #ToddlerLearning #HindiForKids #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = "guess the colour, colours for kids, learn colours in hindi, rang sikho, रंग सीखो, रंगों के नाम, colour riddle for kids, paheliyan for kids, बच्चों की पहेली, blue yellow green, neela peela hara, hindi riddles for kids, cartoon for kids hindi, golu and dost"
IG_CAP = ("Guess the colour riddle for kids in Hindi & English 🎨 कौन-सा रंग?\n"
  "Golu's new magic paintbrush swishes all the colours away 😮 — solve 3 riddles to bring them back: the sky, the sun and the leaves! Bunny waits for her turn and gets the last one 💚\n"
  "Pause and let your little one answer before Golu — नीला Blue · पीला Yellow · हरा Green ✨\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#LearnColours #KidsQuiz #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("कौन-सा रंग? 🎨 | Guess the Colour Riddle for Kids in Hindi & English | Golu & Dost\n"
  "Golu's magic paintbrush swishes every colour away! Solve the riddles to bring them back — आसमान, सूरज, पत्ते… which colour? Bunny asks “मेरी बारी?” and answers the last one 💚\n"
  "Pause and let your child answer: नीला Blue · पीला Yellow · हरा Green ✨\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#LearnColours #KidsQuiz #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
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
