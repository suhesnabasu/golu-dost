LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-08"   # Tuesday — evening slot 18:00 IST (YouTube 2/2 that day: Ep26 11:00 + Ep27 18:00)
YT_TITLE = "परछाईं पहचानो 🔦 पहेली | Guess the Shadow for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("परछाईं पहचानो — बच्चों के लिए पहेली हिंदी और इंग्लिश में! Guess the shadow for kids — a Hindi & English riddle cartoon with Golu.\n"
  "बूझो तो जानें: पर्दे पर किसकी परछाईं? Paheli for kids: kite, bell, umbrella — and a big surprise shadow!\n\n"
  "🪁 पतंग — Kite\n🔔 घंटी — Bell\n☂️ छाता — Umbrella\n"
  "रोशनी के पास, बड़ी परछाईं! — Near the light, a big shadow! Pause at \"तुम बताओ! / You tell!\" and guess with Golu, Bunny, Oonie and Mithu.\n"
  "गोलू की पहेली #5 · Golu's Riddles #5 — रोज़ नई कहानी / A new cartoon every day.\n"
  "Riddles & Quiz playlist: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n\n" + LINKS +
  "\n\n#GuessTheShadow #KidsLearning #shorts #youtubeshorts #HindiForKids #ToddlerLearning #PaheliForKids #HindiPaheli #बच्चोंकीकविता #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = ["guess the shadow", "guess the shadow for kids", "परछाईं पहचानो", "परछाई की पहेली", "parchai pehchano", "paheli for kids",
           "बूझो तो जानें", "bujho to jaane", "hindi paheli for kids", "shadow riddles for kids", "kite bell umbrella", "पतंग घंटी छाता",
           "hindi english kids", "golu and dost", "kids cartoon hindi"]
IG_CAP = ("Guess the shadow! A Hindi & English riddle for kids 🔦🪁🔔☂️\n"
  "पर्दे पर किसकी परछाईं? पतंग — Kite, घंटी — Bell, छाता — Umbrella… और आख़िर में एक बड़ी सी परछाईं — ये तो गोलू है!\n"
  "Pause at \"तुम बताओ! / You tell!\" and let your little one shout the answer 👶 Try it at home tonight with a torch and a bedsheet!\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#GuessTheShadow #PaheliForKids #KidsRiddles #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiRhymes #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("परछाईं पहचानो 🔦 Guess the Shadow | Hindi & English Riddle for Kids | Golu & Dost\n"
  "A giant shadow on the sheet… it's only tiny Chunmun the mouse! Then Golu's friends guess the shadows: पतंग — Kite, घंटी — Bell, छाता — Umbrella. And the last shadow? ये तो मैं हूँ! — That's me!\n"
  "रोशनी के पास, बड़ी परछाईं! Watch with your little one 👶, try it at home with a torch, and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GuessTheShadow #PaheliForKids #KidsRiddles #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP))
