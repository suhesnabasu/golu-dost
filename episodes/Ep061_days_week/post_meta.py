LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-29"   # TUESDAY morning slot 11:00 IST
YT_TITLE = "हफ़्ते के दिन 🚂 | Days of the Week for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("हफ़्ते के दिन सीखो — सोमवार, मंगलवार, बुधवार… रविवार! Learn the days of the week for kids in Hindi and English with Golu the baby elephant.\n"
  "Saptah ke din, hafte ke din, 7 days name in Hindi and English — a bilingual preschool cartoon with a toy train.\n\n"
  "बनी पूछती है, “नया साल कब आएगा?” गोलू की खिलौना रेलगाड़ी में हर दिन का एक डिब्बा जुड़ता है — सोम, मंगल, बुध, गुरु… बनी बोलती है शुक्र, शनि, रवि। और शुक्रवार को — नया साल!\n"
  "Bunny can't wait for New Year, so Golu's toy train adds one coloured carriage for every day of the week — and New Year comes on Friday! Bunny learns to wait.\n"
  "सोमवार Monday · मंगलवार Tuesday · बुधवार Wednesday · गुरुवार Thursday · शुक्रवार Friday · शनिवार Saturday · रविवार Sunday\n"
  "गोलू सीखो #4 · Learn with Golu — नए वीडियो रोज़ / A new cartoon every day. नया साल मुबारक! Happy New Year!\n"
  "Channel: https://www.youtube.com/@golu_dost1\nAll Golu stories: https://www.youtube.com/playlist?list=PLFws_tdOs3iI\n\n" + LINKS +
  "\n\n#DaysOfTheWeek #KidsLearning #shorts #youtubeshorts #हफ़्तेकेदिन #HindiForKids #ToddlerLearning #NurseryRhymes #बच्चोंकीकविता #GoluAndDost #creator #smallcreator")
YT_TAGS = "days of the week, days of the week in hindi, हफ़्ते के दिन, सप्ताह के दिन, hafte ke din, saptah ke din, somvar mangalvar budhvar, somwar mangalwar budhwar, 7 days name hindi english, week days song for kids, days of the week song, new year 2027 kids, hindi cartoon for kids, golu and dost"
IG_CAP = ("Days of the week for kids in Hindi & English 🚂\n"
  "सोमवार, मंगलवार, बुधवार… रविवार! Golu's toy train gets one coloured carriage for every day — and Bunny finds out New Year comes on Friday 🎉\n"
  "Your child learns all 7 days in two languages, and Bunny learns to wait: “मैं इंतज़ार करूँगी!” 💛\n"
  "Play it at home: say today's day together every morning — “आज कौन-सा दिन है?”\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n"
  "नया साल मुबारक! Happy New Year! 🎉\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#DaysOfTheWeek #हफ़्तेकेदिन #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #NurseryRhymes #बच्चोंकीकविता #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("हफ़्ते के दिन 🚂 | Days of the Week for Kids in Hindi & English | Golu & Dost\n"
  "सोमवार (Monday), मंगलवार (Tuesday), बुधवार (Wednesday)… Golu's toy train adds one coloured carriage for each day, Bunny asks “मेरी बारी?” and says शुक्रवार, शनिवार, रविवार — and New Year comes on Friday! 🎉\n"
  "Play it at home: ask your little one “आज कौन-सा दिन है? What day is it today?” 🧡\n"
  "Send it to a parent of a toddler 📩 नया साल मुबारक! Happy New Year!\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#DaysOfTheWeek #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
