LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-28"   # MONDAY evening slot 18:00 IST (YouTube that day already holds Ep38 -> IG/FB now, YouTube pending)
YT_TITLE = "उदास होना ठीक है 🖍️ | Feeling Sad Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("उदास होना ठीक है — बच्चों की कहानी हिंदी और इंग्लिश में! It's okay to feel sad — a feelings story for kids in Hindi with Golu the baby elephant.\n"
  "Emotions for toddlers, bachon ki kahani, moral story for kids in hindi, a bilingual preschool cartoon about feelings.\n\n"
  "गोलू नए साल का कार्ड बना रहा था… चट! उसका प्यारा क्रेयॉन टूट गया। गोलू उदास हो गया। बनी ने पूछा “क्या हुआ?”, गोलू ने बताया “मैं उदास हूँ।” बनी ने पूछकर गले लगाया, दोनों ने साँस ली — और अब दो क्रेयॉन! 🌞\n"
  "Golu's favourite crayon breaks while he draws a sun. He feels sad and says so. Bunny asks before she hugs, they breathe slowly together — and now there are two crayons to colour the sun together!\n"
  "उदास — Sad · गले लगाओ — A hug · साँस लो — Breathe in · किसी को बताओ — Tell someone\n"
  "गोलू की कहानियाँ #16 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#KidsStories #FeelingsForKids #shorts #youtubeshorts #HindiKahani #बच्चोंकीकहानी #KidsLearning #ToddlerLearning #HindiForKids #Emotions #GoluAndDost #creator #smallcreator")
YT_TAGS = "feeling sad story for kids, it's okay to be sad, उदास होना ठीक है, emotions for toddlers, feelings for kids, bachon ki kahani, बच्चों की कहानी, moral story for kids in hindi, hindi kahani, kids story hindi, cartoon for kids hindi, golu and dost"
IG_CAP = ("It's okay to feel sad — a feelings story for kids in Hindi & English 🖍️\n"
  "Golu's favourite crayon breaks… he feels sad and says it: “मैं उदास हूँ।” Bunny asks before she hugs, they breathe slowly together — and now there are TWO crayons 🌞\n"
  "Your child learns उदास Sad · गले लगाओ A hug · साँस लो Breathe in — and that it helps to tell someone.\n"
  "Ask your little one: who do you tell when you feel sad? 💛\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#FeelingsForKids #KidsStories #KidsLearning #ToddlerLearning #KidsVideos #HindiKahani #बच्चोंकीकहानी #HindiForKids #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("उदास होना ठीक है 🖍️ | It's Okay to Feel Sad — Feelings Story for Kids in Hindi & English | Golu & Dost\n"
  "Golu's crayon breaks and he feels sad. He tells Bunny “मैं उदास हूँ।” She asks “मेरी बारी? मैं गले लगाऊँ?”, waits for his yes, and they breathe together — now there are two crayons 🌞\n"
  "उदास Sad · गले लगाओ A hug · साँस लो Breathe in · किसी को बताओ Tell someone\n"
  "Ask your little one: who do you tell when you feel sad? 💛\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FeelingsForKids #KidsLearning #KidsStories #ToddlerLearning #KidsVideos #HindiKahani #बच्चोंकीकहानी #HindiForKids #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
