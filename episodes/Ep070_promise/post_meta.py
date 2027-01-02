LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2027-01-02"   # SATURDAY evening slot 18:00 IST
YT_TITLE = "वादा निभाओ कहानी 🤝 | Keep Your Promise Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("वादा निभाओ — बच्चों की नैतिक कहानी (moral story in Hindi) गोलू हाथी के साथ। Keep your promise story for kids in Hindi and English.\n"
  "Hindi kahani for kids, moral stories for kids, bedtime story hindi, cartoon for kids hindi, good manners for kids.\n\n"
  "चुनमुन अपनी नानी का बड़ा तिल का लड्डू गोलू को संभालने देता है — “पक्का वादा!” फिर मीठी ख़ुशबू आती है और गोलू की सूँड अपने-आप लड्डू की तरफ़ बढ़ती है! 😄 बनी भी लड्डू देखती है, पर रुक जाती है — “मेरी बारी? मैं भी पहरा दूँ?” मिठू भी वादा करता है। चुनमुन लौटता है — लड्डू पूरा सुरक्षित! 🤝\n"
  "Chunmun asks Golu to keep Nani's big laddoo safe. The sweet smell makes Golu's trunk sneak towards it all by itself — but a promise is a promise! Bunny and Mithu help guard it, and Chunmun shares.\n"
  "वादा किया, तो निभाओ! — Keep your promise!\n"
  "गोलू की कहानियाँ #18 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "All Golu stories: https://www.youtube.com/playlist?list=PLFws_tdOs3iI\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiKahani #MoralStory #shorts #youtubeshorts #KidsLearning #बच्चोंकीकहानी #HindiForKids #ToddlerLearning #KidsStories #GoluAndDost #creator #smallcreator")
YT_TAGS = "moral story in hindi, keep your promise story, वादा निभाओ, promise story for kids, hindi kahani for kids, बच्चों की कहानी, moral stories for kids, bedtime story hindi, good manners for kids, cartoon for kids hindi, naitik kahani, golu and dost"
IG_CAP = ("Keep your promise — moral story for kids in Hindi & English 🤝 वादा निभाओ!\n"
  "Chunmun leaves Nani's big laddoo with Golu: “पक्का वादा!” 🟠 Then the sweet smell… and Golu's trunk sneaks towards it all by itself 😄 Bunny and Mithu help guard it — and a promise is a promise!\n"
  "Ask your little one after watching: “तुमने किससे वादा किया है? Who did you promise?” 💛\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#MoralStory #HindiKahani #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("वादा निभाओ 🤝 | Keep Your Promise Story for Kids in Hindi & English | Golu & Dost\n"
  "Chunmun asks Golu to keep Nani's big laddoo safe — “पक्का वादा!” The sweet smell makes Golu's trunk sneak towards it 😄 but a promise is a promise! Bunny and Mithu help guard it, and Chunmun shares 💛\n"
  "Ask your child: “तुमने किससे वादा किया है? Who did you promise?”\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#MoralStory #HindiKahani #KidsLearning #ToddlerLearning #KidsVideos #बच्चोंकीकहानी #HindiForKids #KidsStories #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [all|nyt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; which = sys.argv[4] if len(sys.argv) > 4 else "all"; t = DATE + " 18:00"
        P = []
        if which == "all": P.append(yt(None, YT_TITLE, YT_DESC, t, drive_id=y))
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 18:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
