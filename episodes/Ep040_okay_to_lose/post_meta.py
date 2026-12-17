import re, sys, json
sys.path.insert(0, "/home/claude/golu_pipeline"); import buffer_post as b
LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-17"   # Thursday, evening slot 18:00 IST
YT_TITLE = "हारना ठीक है 🍋 | It's Okay to Lose Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("हार जीत की कहानी — हारना ठीक है! A good sportsmanship story for kids in Hindi and English: what to do when you lose a game.\n"
  "Moral story in Hindi for kids, hindi kahani, feelings for kids — a bilingual preschool cartoon.\n\n"
  "नींबू-चम्मच दौड़ में गोलू सबसे आगे था… और नींबू गिर गया! गोलू निराश हुआ, बनी ने उसकी बात सुनी, दोनों ने लंबी साँस ली, और फिर गोलू बोला — शाबाश, चिंटू!\n"
  "Golu leads the lemon-and-spoon race, but his lemon falls one step before the ribbon. He feels disappointed, takes a deep breath with Bunny and then cheers for his friend Chintu.\n"
  "शब्द / Words: निराश — Disappointed · हारना ठीक है — It's okay to lose · शाबाश — Well done\n"
  "गोलू की कहानियाँ #11 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#MoralStory #KidsLearning #shorts #youtubeshorks #HindiKahani #HindiForKids #ToddlerLearning #FeelingsForKids #बच्चोंकीकहानी #GoluAndDost #creator #smallcreator").replace("youtubeshorks", "youtubeshorts")
IG_CAP = ("It's okay to lose: a feelings story for kids in Hindi & English 🍋🥄\n"
  "Golu is winning the lemon-and-spoon race… then plop! He feels निराश (disappointed). Bunny listens, they take one deep breath, and Golu cheers for the winner: शाबाश, चिंटू!\n"
  "At the pause, ask your little one: 'Has this happened to you?' 👶 Then try a lemon-and-spoon race at home.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#FeelingsForKids #MoralStory #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiKahani #ParentingIndia #बच्चोंकीकहानी #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("हारना ठीक है 🍋 | It's Okay to Lose: Story for Kids in Hindi & English | Golu & Dost\n"
  "Golu leads the lemon-and-spoon race… and drops his lemon one step before the ribbon 🥺 He says he is निराश (disappointed), takes a deep breath with Bunny, and then cheers for Chintu: शाबाश! Well done!\n"
  "हारना ठीक है, खेलने में मज़ा है! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FeelingsForKids #MoralStory #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #HindiKahani #ParentingIndia #बच्चोंकीकहानी #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I)
assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I) and len(YT_TITLE) <= 90
def posts(yt, meta, date=DATE):
    return [b.yt(None, YT_TITLE, YT_DESC, f"{date} 18:00", drive_id=yt), b.ig_reel(None, IG_CAP, f"{date} 18:00", drive_id=meta),
            b.ig_story(None, f"{date} 18:05", drive_id=meta), b.fb_reel(None, FB_CAP, f"{date} 18:00", drive_id=meta)]
