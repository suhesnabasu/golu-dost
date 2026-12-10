LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-11"   # Friday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "आलू कचालू बेटा कहाँ गए थे 🥔 | Aloo Kachaloo Hindi Rhymes for Kids | Golu & Dost #shorts"
YT_DESC = ("आलू कचालू बेटा कहाँ गए थे — बच्चों की कविता हिंदी और इंग्लिश में! Aloo Kachaloo Hindi rhyme for kids in Hindi & English with Golu.\n"
  "Action words for kids: सो रहे थे Sleeping, काँप रहे थे Shivering, हँस रहे थे Laughing, नाच रहे थे Dancing. Hindi rhymes for kids, nursery rhymes Hindi.\n\n"
  "आलू कचालू बेटा, कहाँ गए थे? बैंगन की टोकरी में सो रहे थे! ठंडी हवा आई, तो काँप रहे थे! गोलू ने गले लगाया, हँस रहे थे! ढोलक बजी, तो नाच रहे थे!\n"
  "Aloo Kachaloo, where were you? Sleeping in the basket, shivering too! Golu gave a hug, laughing, hee-hee! Dancing, dancing, one, two, three!\n"
  "करके दिखाओ — सोओ, काँपो, हँसो, नाचो! Sleep, shiver, laugh, dance!\n"
  "गोलू की कविता #8 · Golu's Rhymes — traditional Hindi folk rhyme with our own music. रोज़ नई कहानी / A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n\n" + LINKS +
  "\n\n#HindiRhymes #AlooKachaloo #shorts #youtubeshorts #KidsLearning #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #ActionWords #GoluAndDost #creator #smallcreator")
IG_CAP = ("Aloo Kachaloo rhyme in Hindi & English for kids 🥔 Learn action words with Golu!\n"
  "आलू कचालू बेटा कहाँ गए थे? सो रहे थे 😴 काँप रहे थे 🥶 हँस रहे थे 😄 नाच रहे थे 💃 — Sleeping, shivering, laughing, dancing!\n"
  "Act it out with your little one: सोओ! काँपो! हँसो! नाचो! 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#AlooKachaloo #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #ActionWords #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("आलू कचालू बेटा कहाँ गए थे | Aloo Kachaloo Hindi Rhyme for Kids | Golu & Dost\n"
  "Aloo was sleeping in the brinjal basket! A cold wind — brrr, shivering! Golu's warm hug — laughing! Bunny's dholak — dancing! Learn action words in Hindi & English with a sing-along folk rhyme.\n"
  "करके दिखाओ — Act it out with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#AlooKachaloo #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP))
