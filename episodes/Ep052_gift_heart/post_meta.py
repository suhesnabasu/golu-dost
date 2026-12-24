LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-24"   # Thursday, Christmas Eve — evening slot 18:00 IST
YT_TITLE = "तोहफ़ा दिल से 🎁 | Christmas Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("तोहफ़ा दिल से — क्रिसमस की कहानी बच्चों के लिए, हिंदी और इंग्लिश में! A Christmas story for kids in Hindi & English with Golu the baby elephant.\n"
  "Hindi bedtime story for kids (bachchon ki kahani), moral story about giving and handmade gifts — a bilingual preschool cartoon.\n\n"
  "क्रिसमस से पहले की रात गोलू बनी के लिए एक छोटा-सा तोहफ़ा बनाता है… पर क्या वह बहुत छोटा है?\n"
  "On Christmas Eve Golu makes a little card for Bunny — is it too small? Bunny has a surprise for him too!\n"
  "तोहफ़ा — Gift · तोहफ़ा दिल से — A gift from the heart · देने में ख़ुशी है — Giving makes us happy\n"
  "गोलू की कहानियाँ #14 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#ChristmasStory #HindiKahani #shorts #youtubeshorts #KidsLearning #BedtimeStory #HindiForKids #ToddlerLearning #MoralStory #GoluAndDost #creator #smallcreator")
YT_TAGS = ["christmas story for kids", "christmas story in hindi", "hindi kahani", "bachchon ki kahani", "bedtime story hindi", "moral story for kids",
           "gift from the heart", "tohfa", "तोहफ़ा", "क्रिसमस की कहानी", "kids story hindi english", "golu and dost", "cartoon for kids hindi"]
IG_CAP = ("A Christmas Eve story for kids in Hindi & English 🎁✨\n"
  "क्रिसमस की रात गोलू बनी के लिए एक छोटा-सा तोहफ़ा बनाता है… \"यह तो बहुत छोटा है!\" — पर बनी कहती है: छोटा नहीं, प्यारा है! 💗\n"
  "Your child learns तोहफ़ा = gift, and that a gift from the heart is the best gift — big or small. देने में ख़ुशी है — Giving makes us happy!\n"
  "Ask your little one at the end: तुम किसे तोहफ़ा दोगे? Who will you give a gift to?\n"
  "Know a parent of a toddler? Send this to them for Christmas 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#ChristmasStory #KidsLearning #ToddlerLearning #BedtimeStory #HindiKahani #HindiForKids #KidsVideos #बच्चोंकीकहानी #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("तोहफ़ा दिल से 🎁 | A Gift from the Heart — Christmas Story for Kids in Hindi & English | Golu & Dost\n"
  "Christmas Eve in Golu's bedroom: Bunny is asleep and Golu quietly makes her a little card. Is it too small? क्रिसमस की रात गोलू बनी के लिए तोहफ़ा बनाता है…\n"
  "तोहफ़ा Gift · तोहफ़ा दिल से A gift from the heart · देने में ख़ुशी है Giving makes us happy 💗 And Bunny has a surprise for Golu too!\n"
  "Ask your little one: who will you give a gift to? तुम किसे तोहफ़ा दोगे?\n"
  "Send it to a parent of a toddler 📩 Merry Christmas! क्रिसमस मुबारक!\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#ChristmasStory #KidsLearning #ToddlerLearning #BedtimeStory #HindiKahani #KidsVideos #HindiForKids #बच्चोंकीकहानी #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), IG_CAP.count("#"), FB_CAP.count("#"))
