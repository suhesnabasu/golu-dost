LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-08"   # Tuesday — morning slot 11:00 IST (YouTube 1/2 that day)
YT_TITLE = "रंग सीखो 🌼 फूलों के रंग | Learn Colours for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("रंग सीखो — बच्चों के लिए रंगों के नाम हिंदी और इंग्लिश में! Learn colours for kids in Hindi & English with Golu.\n"
  "गोलू के बगीचे में फूल: नारंगी गेंदा, गुलाबी गुलाब, बैंगनी फूल और भूरा गमला। Colours for toddlers: Orange, Pink, Purple, Brown.\n\n"
  "🌼 नारंगी — Orange\n🌹 गुलाबी — Pink\n💜 बैंगनी — Purple\n🪴 भूरा — Brown\n"
  "फूल देखो, तोड़ो मत! — Look, don't pick! चलो फिर से — say the colours again with Golu, Bunny and Mithu.\n"
  "गोलू के रंग #2 · Golu's Colours #2 — रोज़ नई कहानी / A new cartoon every day.\n"
  "Learn Colours playlist: https://www.youtube.com/playlist?list=PLA7Di3YiMmRw\n\n" + LINKS +
  "\n\n#LearnColours #KidsLearning #shorts #youtubeshorts #HindiForKids #ToddlerLearning #RangSikho #ColoursForKids #बच्चोंकीकविता #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = ["rang sikho", "रंग सीखो", "colours for kids", "learn colours in hindi", "colors for kids hindi", "rangon ke naam", "रंगों के नाम",
           "hindi english kids", "toddler learning", "phoolon ke rang", "flowers for kids", "golu and dost", "kids cartoon hindi", "orange pink purple brown"]
IG_CAP = ("Learn colours for kids in Hindi & English 🌼🌹💜 Flower colours with Golu!\n"
  "गोलू के बगीचे में रंग: नारंगी — Orange, गुलाबी — Pink, बैंगनी — Purple, भूरा — Brown! एक फूल गोलू की नाक पर… और एक मिठू की टोपी बन गया!\n"
  "Pause at \"तुम बताओ! / You tell!\" and let your little one shout the colour 👶 What colour is your child wearing today?\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#LearnColours #ColoursForKids #RangSikho #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiRhymes #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("रंग सीखो 🌼 फूलों के रंग | Learn Colours for Kids in Hindi & English | Golu & Dost\n"
  "A learning cartoon for toddlers: a marigold lands on Golu's trunk — नारंगी, just like his scarf! Then गुलाबी — Pink rose, बैंगनी — Purple flower (Mithu's new hat!) and भूरा — Brown pot.\n"
  "फूल देखो, तोड़ो मत! — Look, don't pick! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#LearnColours #ColoursForKids #RangSikho #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP))
