LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-13"   # Sunday — evening slot 18:00 IST (next_post_date_18): Instagram + Facebook only (no YouTube on Sunday evenings)
YT_TITLE = "पानी के जानवर पहेली | Pond Animals Riddle for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("पानी के जानवर पहेली — तालाब में कौन रहता है? Pond animals riddle for kids in Hindi & English with Golu.\n"
  "Water animals names for kids, paheliyan for kids, मछली मेंढक कछुआ — learn pond animals in Hindi and English.\n\n"
  "बुलबुले और हिलती पूँछ — मछली! टर्र-टर्र, पत्ते पर कूदता है — मेंढक! धीरे-धीरे चलता पत्थर — कछुआ!\n"
  "Bubbles and a wiggly tail = Fish, ribbit and a jump on a lily pad = Frog, a slow-moving 'stone' = Turtle.\n"
  "दूर से देखो, पानी में रहने दो! — Look from far, let them swim!\n"
  "गोलू की पहेली #7 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#PondAnimals #Paheliyan #shorts #youtubeshorts #KidsLearning #HindiForKids #ToddlerLearning #KidsQuiz #GoluAndDost #creator #smallcreator")
YT_TAGS = ["pond animals for kids", "water animals names", "पानी के जानवर", "तालाब के जीव", "jalchar jeev", "paheliyan for kids", "पहेली", "hindi paheli for kids",
           "fish frog turtle", "मछली मेंढक कछुआ", "riddles for kids hindi", "kids learning hindi english", "Golu and Dost", "cartoon for kids hindi"]
IG_CAP = ("Pond animals riddle for kids in Hindi & English 🐸🐟🐢\n"
  "पानी में कौन? बुलबुले — मछली! टर्र-टर्र — मेंढक! धीरे-धीरे चलता पत्थर — कछुआ!\n"
  "Pause at 'तुम बताओ! You tell!' and let your little one answer first 👶 — then: दूर से देखो! Look from far!\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#PondAnimals #AnimalRiddles #KidsQuiz #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #Paheliyan #ParentingIndia #बच्चोंकीकविता #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("पानी के जानवर पहेली | Pond Animals Riddle for Kids | Golu & Dost\n"
  "Who's in the pond? 🐸 Bubbles, a ribbit, a 'stone' that moves slowly… can your child guess before Golu's friends? (Bunny — the fastest bunny — guesses the slowest animal! 🐢)\n"
  "दूर से देखो, पानी में रहने दो! — Look from far, let them swim! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#PondAnimals #AnimalRiddles #KidsQuiz #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #Paheliyan #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
