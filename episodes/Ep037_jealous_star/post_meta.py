LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-14"   # Monday evening slot 18:00 IST = next_post_date_18 (YouTube 14 Dec: Ep34 11:00 + this = 2/2)
YT_TITLE = "जलन होना ठीक है 💛 | Feeling Jealous Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("जलन की कहानी — जलन होना ठीक है! A feelings story for kids in Hindi and English: what to do when you feel jealous.\n"
  "Moral story in Hindi for kids, hindi kahani, emotions for kids — a bilingual preschool cartoon.\n\n"
  "मिठू के सिर पर चमकीला तारा आ गया… बनी को जलन हुई। गोलू ने पूछा — क्या तुम्हें जलन हो रही है? बनी ने सच बोला, गहरी साँस ली और कुछ अच्छा बोला। फिर सब चमके!\n"
  "A shiny star lands on Mithu's head and Bunny feels jealous. Golu helps her name the feeling, take a deep breath and say something kind — and then everyone shines together!\n"
  "जलन हो, तो बोलो… फिर मिलकर मुस्कुराओ! / Feeling jealous? Say it, then smile together!\n"
  "गोलू की कहानियाँ #10 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#MoralStory #KidsLearning #shorts #youtubeshorts #HindiKahani #HindiForKids #ToddlerLearning #FeelingsForKids #बच्चोंकीकहानी #GoluAndDost #creator #smallcreator")
YT_TAGS = ["jealous story for kids", "feeling jealous", "jalan ki kahani", "जलन", "hindi moral story for kids", "moral stories in hindi",
  "kids feelings story", "emotions for kids in hindi", "bachon ki kahani", "बच्चों की कहानी", "hindi kahani", "golu ki kahaniyan", "cartoon for kids hindi", "Golu and Dost"]
IG_CAP = ("Feeling jealous? A feelings story for kids in Hindi & English 💛⭐\n"
  "A shiny star lands on Mithu's head… and Bunny feels jealous (जलन). Golu helps her say it out loud, take a deep breath and say something kind — then Mithu shares his shine and everyone glows ✨\n"
  "Ask your little one at the pause: 'Have you ever felt jealous?' 👶 Then practise: 'Say it, then smile together!'\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#FeelingsForKids #MoralStory #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiKahani #ParentingIndia #बच्चोंकीकहानी #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("जलन होना ठीक है | Feeling Jealous Story for Kids in Hindi & English | Golu & Dost\n"
  "Bunny feels jealous of Mithu's shiny star 🥺⭐ — Golu helps her name the feeling, breathe and say something kind. Then everyone shines together 💛\n"
  "जलन हो, तो बोलो… फिर मिलकर मुस्कुराओ! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FeelingsForKids #MoralStory #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #HindiKahani #ParentingIndia #बच्चोंकीकहानी #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
