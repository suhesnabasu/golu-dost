LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-25"   # FRIDAY morning slot 11:00 IST (Christmas Day) — rhyme day
YT_TITLE = "क्रिसमस गीत बच्चों के लिए | Deck the Halls Christmas Song for Kids | Golu & Dost #shorts"
YT_DESC = ("क्रिसमस गीत बच्चों के लिए — फ़ा-ला-ला! Deck the Halls Christmas song for kids in Hindi and English with Golu the baby elephant.\n"
  "Christmas rhymes for kids, merry christmas song, बच्चों की कविता, hindi rhymes for kids — a bilingual preschool sing-along.\n\n"
  "क्रिसमस की सुबह! गोलू, बनी और मिठू पेड़ सजाकर गाना गाते हैं — घर सजाओ, पेड़ सजाओ, फ़ा-ला-ला-ला-ला! बनी पूछती है “मेरी बारी?” और अपना तारा पेड़ पर लगाती है… और बत्तियाँ जगमग!\n"
  "On Christmas morning Golu and friends sing Deck the Halls — Bunny waits for her turn, hangs her own crayon star on the tree, and the fairy lights switch on!\n"
  "Deck the halls with boughs of holly, fa-la-la-la-la, la-la-la-la! 'Tis the season to be jolly…\n"
  "पेड़ Tree · तारा Star · बत्ती Lights · क्रिसमस मुबारक! Merry Christmas!\n"
  "गोलू की कविता #15 · Golu's Rhymes — traditional rhyme, our own music. रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\nHindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n\n" + LINKS +
  "\n\n#ChristmasSong #HindiRhymes #shorts #youtubeshorts #KidsLearning #ChristmasForKids #KidsSongs #बच्चोंकीकविता #NurseryRhymes #HindiForKids #ToddlerLearning #GoluAndDost #creator #smallcreator")
YT_TAGS = "christmas song for kids, deck the halls, deck the halls for kids, christmas song hindi, क्रिसमस गीत, christmas rhymes for kids, merry christmas song, fa la la song, hindi rhymes for kids, बच्चों की कविता, nursery rhymes hindi, kids songs hindi, christmas cartoon for kids, golu and dost"
IG_CAP = ("Christmas song for kids in Hindi & English 🎄 Deck the Halls — fa-la-la!\n"
  "क्रिसमस की सुबह! Golu, Bunny and Mithu sing and decorate the tree — Bunny asks “मेरी बारी?”, waits, and hangs her own crayon star ⭐ and the lights switch on ✨\n"
  "Your child sings along in two languages and learns पेड़ Tree · तारा Star · बत्ती Lights.\n"
  "Sing it at home and clap on every “fa-la-la” 👏\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n"
  "क्रिसमस मुबारक! Merry Christmas! 🎄\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#ChristmasSong #HindiRhymes #KidsLearning #ToddlerLearning #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ChristmasForKids #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("क्रिसमस गीत 🎄 | Deck the Halls Christmas Song for Kids in Hindi & English | Golu & Dost\n"
  "Christmas morning at Golu's house: घर सजाओ, पेड़ सजाओ — fa-la-la-la-la! Bunny asks “मेरी बारी?”, waits for her turn and hangs her own crayon star — and the fairy lights switch on! ✨\n"
  "Words: पेड़ (Tree), तारा (Star), बत्ती (Lights). Sing it together and clap on every fa-la-la 🧡\n"
  "Send it to a parent of a toddler 📩 क्रिसमस मुबारक! Merry Christmas!\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#ChristmasSong #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) >= 4:      # post_meta.py <yt id> <meta id> <out.json> [skip_yt]
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:4]; t = DATE + " 11:00"
        P = [] if len(sys.argv) > 4 else [yt(None, YT_TITLE, YT_DESC, t, drive_id=y)]
        P += [ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]
        open(o, "w").write(make_job(P))
