LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-21"   # Monday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "ऐसे हम हाथ धोते हैं 🧼 This Is the Way We Wash Our Hands | Golu & Dost #shorts"
YT_DESC = ("ऐसे हम हाथ धोते हैं — This Is the Way We Wash Our Hands in Hindi and English! अच्छी आदतें गीत with Golu the baby elephant.\n"
  "Good habits song for kids, hindi rhymes for kids, nursery rhymes — wash your hands, brush your teeth, put on your sweater on a cold morning.\n\n"
  "ठंडी-ठंडी सुबह! गोलू साबुन से हाथ धोता है, दाँत ब्रश करता है और अपना स्वेटर पहनता है। बनी जल्दी-जल्दी करती है… फिर धीरे-धीरे, अच्छे से!\n"
  "A foggy winter morning: Golu washes his hands with soap, brushes his teeth and puts on his sweater. Bunny rushes… then learns to wash slowly and properly!\n"
  "ऐसे हम हाथ धोते हैं! ठंडी-ठंडी सुबह में! / This is the way we wash our hands, on a cold and frosty morning!\n"
  "हाथ — Hands · दाँत — Teeth · स्वेटर — Sweater · साबुन से, धीरे-धीरे — With soap, slowly!\n"
  "गोलू की कविता #13 · Golu's Rhymes — traditional rhyme (Here We Go Round the Mulberry Bush) with our own Hindi words and our own music. नए वीडियो रोज़ — A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\nGood Habits playlist: https://www.youtube.com/playlist?list=PLRk-0IXu511E\nChannel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#GoodHabits #HindiRhymes #shorts #youtubeshorts #KidsLearning #WashYourHands #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
IG_CAP = ("This is the way we wash our hands 🧼 — a good habits song for kids in Hindi & English!\n"
  "ठंडी सुबह में गोलू साबुन से हाथ धोता है, दाँत ब्रश करता है और स्वेटर पहनता है 🧣 बनी सीखती है: जल्दी नहीं — साबुन से, धीरे-धीरे!\n"
  "Your little one learns हाथ Hands · दाँत Teeth · स्वेटर Sweater. Sing it at bathroom time every morning! 👏\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#WashYourHands #GoodHabits #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("ऐसे हम हाथ धोते हैं 🧼 | This Is the Way We Wash Our Hands | Good Habits Song for Kids | Golu & Dost\n"
  "A foggy winter morning with Golu: wash your hands with soap, brush your teeth, put on your sweater! Bunny rushes… and learns to go slowly 🐰\n"
  "Ask your little one: did YOU wash with soap today? Sing along every morning 👶 Send this to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#WashYourHands #GoodHabits #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
    sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
    if len(sys.argv) >= 4:      # post_meta.py <which: yt,ig,fb,story> <yt drive id> <meta drive id> <out.json>
        w, dy, dm, o = sys.argv[1:5]; t = DATE + " 11:00"; ts = DATE + " 11:05"
        P = {"yt": lambda: [yt(None, YT_TITLE, YT_DESC, t, drive_id=dy)], "ig": lambda: [ig_reel(None, IG_CAP, t, drive_id=dm)],
             "fb": lambda: [fb_reel(None, FB_CAP, t, drive_id=dm)], "story": lambda: [ig_story(None, ts, drive_id=dm)]}
        posts = sum((P[x]() for x in w.split(",")), [])
        open(o, "w").write(make_job(posts)); print("wrote", o, len(posts))
