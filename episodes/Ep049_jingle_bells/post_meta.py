LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-23"   # Wednesday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "जिंगल बेल्स 🔔 Jingle Bells Song for Kids in Hindi & English | Golu & Dost #shorts"
YT_DESC = ("जिंगल बेल्स — Jingle Bells song for kids in Hindi and English! बच्चों की कविता with Golu the baby elephant on a snowy sled ride.\n"
  "Jingle bells for kids, hindi rhymes for kids, winter song, nursery rhymes in Hindi — टन-टन घंटी, बर्फ़ पे फिसलें!\n\n"
  "बर्फ़ की पहाड़ी पर गोलू, बनी और मिठू स्लेज पर फिसलते हैं। बनी पूछती है \"मेरी बारी?\" और इंतज़ार करती है… फिर बजाती है बड़ी घंटी — टन!\n"
  "On a snowy pine hill, Golu, Bunny and Mithu ride a sled. Bunny waits for her turn to ring the big bell — and Mithu sings \"one-ELEPHANT open sleigh!\"\n"
  "टन-टन घंटी, टन-टन घंटी! बजती जाए, आहा! / Jingle bells, jingle bells, jingle all the way!\n"
  "घंटी — Bell · बर्फ़ — Snow · फिसलो — Slide · बैठो, पकड़ो! — Sit and hold on!\n"
  "गोलू की कविता #14 · Golu's Rhymes — public-domain song (Jingle Bells, 1857) with our own Hindi words and our own music. नए वीडियो रोज़ — A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\nChannel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #JingleBells #shorts #youtubeshorts #KidsLearning #WinterSong #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
IG_CAP = ("Jingle Bells for kids in Hindi & English 🔔❄️ — a snowy sled ride with Golu!\n"
  "बर्फ़ की पहाड़ी पर गोलू की स्लेज — टन-टन घंटी! बनी पूछती है \"मेरी बारी?\" और अपनी बारी का इंतज़ार करती है 🐰\n"
  "Your little one learns घंटी Bell · बर्फ़ Snow · फिसलो Slide — and \"sit and hold on!\" Sing it together this Christmas week 🎶\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#JingleBells #WinterSong #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("जिंगल बेल्स 🔔 | Jingle Bells Song for Kids in Hindi & English | Golu & Dost\n"
  "A snowy sled ride with Golu, Bunny and Mithu: टन-टन घंटी, बर्फ़ पे फिसलें! Bunny waits for her turn to ring the big bell 🐰❄️\n"
  "Ask your little one: have YOU seen snow? Sing along this Christmas week 👶 Send this to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#JingleBells #WinterSong #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"), FB_CAP.count("#"))
    sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
    if len(sys.argv) >= 4:      # post_meta.py <which: yt,ig,fb,story> <yt drive id> <meta drive id> <out.json>
        w, dy, dm, o = sys.argv[1:5]; t = DATE + " 11:00"; ts = DATE + " 11:05"
        P = {"yt": lambda: [yt(None, YT_TITLE, YT_DESC, t, drive_id=dy)], "ig": lambda: [ig_reel(None, IG_CAP, t, drive_id=dm)],
             "fb": lambda: [fb_reel(None, FB_CAP, t, drive_id=dm)], "story": lambda: [ig_story(None, ts, drive_id=dm)]}
        posts = sum((P[x]() for x in w.split(",")), [])
        open(o, "w").write(make_job(posts)); print("wrote", o, len(posts))
