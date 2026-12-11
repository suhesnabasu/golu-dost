LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-11"   # Friday — evening slot 18:00 IST (next_post_date_18)
YT_TITLE = "जानवर पहचानो 🐾 पैरों के निशान | Guess the Animal by Footprints | Golu & Dost #shorts"
YT_DESC = ("जानवर पहचानो — किसके पैरों के निशान? Guess the animal by footprints — a Hindi & English riddle for kids with Golu.\n"
  "Animal riddles for kids, paheliyan for kids, बत्तख गाय पिल्ला — learn animal names in Hindi and English.\n\n"
  "सर्दी की सुबह, पाले पर निशान! तीन उँगलियाँ और जाल — बत्तख! दो हिस्सों वाला खुर — गाय! गोल गद्दी, चार उँगलियाँ — पिल्ला!\n"
  "Footprints in the morning frost: three webbed toes = Duck, a hoof in two halves = Cow, a round pad + four toes = Puppy… and the big round ones? Golu's!\n"
  "निशान देखो, पीछा मत करो! — Look, don't chase!\n"
  "गोलू की पहेली #6 · Golu's Riddles — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#AnimalRiddles #GuessTheAnimal #shorts #youtubeshorts #KidsLearning #Paheliyan #HindiForKids #ToddlerLearning #KidsQuiz #GoluAndDost #creator #smallcreator")
IG_CAP = ("Guess the animal by footprints 🐾 a Hindi & English riddle for kids!\n"
  "पाले पर किसके पैरों के निशान? बत्तख 🦆, गाय 🐄, पिल्ला 🐶… और ये बड़े गोल निशान? गोलू के! 🐘\n"
  "Pause at 'तुम बताओ! You tell!' and let your little one answer first 👶 — then: निशान देखो, पीछा मत करो! Look, don't chase!\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#GuessTheAnimal #AnimalRiddles #KidsQuiz #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #Paheliyan #ParentingIndia #बच्चोंकीकविता #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("जानवर पहचानो | Guess the Animal by Footprints | Golu & Dost\n"
  "Footprints in the morning frost! Three webbed toes, a hoof in two halves, a round pad with four toes… can your child guess before Golu's friends? 🐾 (And the big round prints… are Golu's own! 🐘)\n"
  "निशान देखो, पीछा मत करो! — Look, don't chase! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GuessTheAnimal #AnimalRiddles #KidsQuiz #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #Paheliyan #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
