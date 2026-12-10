LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-10"   # Thursday — evening slot 18:00 IST (next_post_date_18 = 9 Dec was stale; run started 16:47 IST → next day per RUNBOOK)
YT_TITLE = "फिर से कोशिश करो 🪁 | Try Again Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("फिर से कोशिश करो — बच्चों की हिंदी कहानी! Try Again — a moral story for kids in Hindi & English with Golu.\n"
  "Never give up story for kids, cartoon for kids Hindi, हार मत मानो — kite story with a lesson.\n\n"
  "गोलू की पतंग नहीं उड़ी… धप्प! मुझसे नहीं होगा… पर ऊनी बोली: फिर से कोशिश करो! हवा के साथ, धीरे-धीरे — उड़ गई!\n"
  "Golu's kite won't fly — it flops on his head! Oonie says: Try again! With Bunny's help and the wind… it's flying!\n"
  "नहीं हुआ? फिर से कोशिश करो! — Didn't work? Try again!\n"
  "गोलू की कहानियाँ #8 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiKahani #MoralStory #shorts #youtubeshorts #KidsLearning #TryAgain #HindiForKids #ToddlerLearning #KidsStories #GoluAndDost #creator #smallcreator")
YT_TAGS = ["try again story", "फिर से कोशिश करो", "hindi moral story for kids", "never give up story for kids", "bachon ki kahani", "बच्चों की कहानी",
           "kite story for kids", "पतंग कहानी", "cartoon for kids hindi", "hindi kahani", "kids moral stories", "golu and dost", "hindi english story", "feelings for kids"]
IG_CAP = ("Try again story for kids in Hindi & English 🪁 Golu's kite won't fly… until he tries again!\n"
  "गोलू की पतंग गिर गई — 'मुझसे नहीं होगा…' पर दोस्त बोले: फिर से कोशिश करो! हवा के साथ, धीरे-धीरे… उड़ गई! 🎉\n"
  "A gentle lesson for little ones: नहीं हुआ? फिर से कोशिश करो! — Didn't work? Try again! 💪\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#TryAgain #MoralStory #HindiKahani #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #KidsStories #ParentingIndia #बच्चोंकीकविता #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("फिर से कोशिश करो | Try Again Story for Kids in Hindi | Golu & Dost\n"
  "Golu's kite flops on his head and won't fly — 'मुझसे नहीं होगा…' Oonie gently says 'फिर से कोशिश करो! Try again!', Bunny holds the kite, and with the wind… it flies! 🪁\n"
  "नहीं हुआ? फिर से कोशिश करो! — Didn't work? Try again! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#TryAgain #MoralStory #HindiKahani #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsStories #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
