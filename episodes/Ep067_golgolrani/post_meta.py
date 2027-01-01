LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2027-01-01"   # FRIDAY (New Year's Day) morning slot 11:00 IST — traditional rhyme day
YT_TITLE = "गोल गोल रानी इत्ता इत्ता पानी | Gol Gol Rani Hindi Rhyme for Kids | Golu & Dost #shorts"
YT_DESC = ("गोल गोल रानी, इत्ता इत्ता पानी — बच्चों की कविता हिंदी और इंग्लिश में! Gol Gol Rani Itta Itta Pani, a traditional Hindi rhyme for kids with Golu the baby elephant.\n"
  "Hindi rhymes for kids, बालगीत, nursery rhymes hindi, body parts for kids — पैर, घुटने, कमर, कंधे, सिर / feet, knees, waist, shoulders, head.\n\n"
  "नए साल की पहली सुबह! गोलू, परी और चिंटू आंगन में गोल-गोल घूमते हैं और खेल खेलते हैं: “कितना पानी?” — पैरों तक, घुटनों तक, कमर तक, कंधों तक… सिर तक! फिर गोलू की सूँड़ से पानी का फ़व्वारा, इंद्रधनुष 🌈 और पौधों को पानी!\n"
  "On New Year's morning Golu and friends play the circle game \"How much water?\" — up to the feet, knees, waist, shoulders… head! Then Golu's trunk fountain makes a rainbow and waters the plants. Happy New Year!\n"
  "पैर Feet · घुटने Knees · कमर Waist · कंधे Shoulders · सिर Head\n"
  "\"गोल गोल रानी, इत्ता इत्ता पानी\" — a traditional Hindi folk rhyme with our own new melody and our own English version. Play it with your child!\n"
  "गोलू की कविता #19 · Golu's Rhymes — रोज़ नई कहानी / A new cartoon every day.\n"
  "Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #KidsLearning #shorts #youtubeshorts #GolGolRani #बच्चोंकीकविता #HappyNewYear #ToddlerLearning #NurseryRhymes #HindiForKids #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = "gol gol rani, gol gol rani itta itta pani, गोल गोल रानी, इत्ता इत्ता पानी, hindi rhymes for kids, बच्चों की कविता, बालगीत, nursery rhymes hindi, body parts for kids, happy new year kids song, hindi english rhymes, golu and dost"
IG_CAP = ("Gol Gol Rani — Hindi rhyme for kids in Hindi & English 🐘🌈\n"
  "New Year's morning! Golu, Pari and Chintu play the circle game “कितना पानी? / How much water?” — up to the feet, knees, waist, shoulders… head! Then Golu's trunk fountain makes a rainbow 🌈\n"
  "Your child learns पैर · घुटने · कमर · कंधे · सिर — Feet, Knees, Waist, Shoulders, Head — and can play the game at home 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "Happy New Year from Golu & Dost! New cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#GolGolRani #HindiRhymes #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #HappyNewYear #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("Gol Gol Rani 🌈 | गोल गोल रानी इत्ता इत्ता पानी — Hindi Rhyme for Kids in Hindi & English | Golu & Dost\n"
  "Happy New Year! Golu and friends play “How much water?” — feet, knees, waist, shoulders… head! — and Golu's trunk fountain makes a rainbow 🐘\n"
  "पैर · घुटने · कमर · कंधे · सिर — play it with your little one 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GolGolRani #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #HappyNewYear #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [all|nyt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; which = sys.argv[4] if len(sys.argv) > 4 else "all"; t = DATE + " 11:00"
        P = []
        if which == "all": P.append(yt(None, YT_TITLE, YT_DESC, t, drive_id=y))
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
