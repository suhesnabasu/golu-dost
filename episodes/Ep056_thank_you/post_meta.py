LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-26"   # SATURDAY evening slot 18:00 IST
YT_TITLE = "धन्यवाद कहो 🧦 | Thank You Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("धन्यवाद कहो — बच्चों की कहानी! Thank you story for kids in Hindi and English with Golu the baby elephant.\n"
  "Moral story for kids in Hindi, magic words for kids, good manners — a bilingual bedtime story for toddlers.\n\n"
  "नानी का पार्सल आया! गोलू को लगा “बस… मोज़े?” — पर बनी ने देखा, मोज़ों पर छोटा गोलू बना है! नानी ने प्यार से बनाए। गोलू कहता है “धन्यवाद, नानी!”\n"
  "Nani sent Golu a parcel — just socks? Bunny finds a little knitted elephant on them: Nani made them with love! Golu says thank you, and the socks keep his toes warm.\n"
  "धन्यवाद Thank you · आपका स्वागत है You're welcome · मोज़े Socks · प्यार से With love\n"
  "तोहफ़ा मिले तो कहो — धन्यवाद! When you get a gift, say thank you!\n"
  "गोलू की कहानियाँ #15 · Golu's Stories. रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#MoralStory #KidsLearning #shorts #youtubeshorts #HindiKahani #ThankYou #GoodManners #HindiForKids #ToddlerLearning #बच्चोंकीकहानी #GoluAndDost #creator #smallcreator")
YT_TAGS = "thank you story for kids, धन्यवाद कहो, dhanyavad bolo, magic words for kids, good manners for kids, moral story for kids in hindi, बच्चों की कहानी, kids story hindi, bedtime story hindi, gratitude story for kids, shukriya kahani, hindi cartoon for kids, golu and dost"
IG_CAP = ("Thank you story for kids in Hindi & English 🧦 धन्यवाद कहो!\n"
  "Nani's parcel… “just socks?” 🙁 Then Bunny spots a little knitted elephant on them — Nani made them with love 💗 Golu says “धन्यवाद, नानी! Thank you!” and his toes get warm and cosy.\n"
  "Your child learns धन्यवाद Thank you · आपका स्वागत है You're welcome — and that every gift deserves a thank-you.\n"
  "Ask your little one: who will you thank today? 💬\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#MoralStory #ThankYou #KidsLearning #ToddlerLearning #HindiForKids #HindiKahani #GoodManners #बच्चोंकीकहानी #KidsVideos #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("धन्यवाद कहो 🧦 | Thank You Story for Kids in Hindi & English | Golu & Dost\n"
  "Nani sent Golu a parcel — “बस… मोज़े?” Bunny turns a sock over: a little knitted Golu! Nani made them with love, so Golu says “धन्यवाद, नानी!” 💗\n"
  "Words: धन्यवाद (Thank you), आपका स्वागत है (You're welcome), मोज़े (Socks). तोहफ़ा मिले तो कहो — धन्यवाद! When you get a gift, say thank you!\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#MoralStory #KidsLearning #ThankYou #ToddlerLearning #KidsVideos #HindiKahani #बच्चोंकीकहानी #HindiForKids #GoodManners #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [skip_yt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; t = DATE + " 18:00"
        P = [] if len(sys.argv) > 4 else [yt(None, YT_TITLE, YT_DESC, t, drive_id=y)]
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
