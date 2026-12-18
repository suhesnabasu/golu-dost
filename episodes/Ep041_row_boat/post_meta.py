LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-18"   # Friday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "नाव चलाओ 🚣 Row Row Row Your Boat | Hindi Rhymes for Kids | Golu & Dost #shorts"
YT_DESC = ("नाव की कविता — Row Row Row Your Boat in Hindi and English! बच्चों की कविता with Golu the baby elephant.\n"
  "Hindi rhymes for kids, nursery rhymes in Hindi, a boat song for toddlers — and slow, fast, together in Hindi & English.\n\n"
  "बनी तेज़, गोलू धीरे… नाव चलती ही नहीं! फिर सब साथ-साथ चप्पू चलाते हैं।\n"
  "Bunny rows fast, Golu rows slow, and the boat won't go. Then they row together… and find a surprise at the end!\n"
  "चप्पू चलाओ, नाव चलाओ, धीरे-धीरे पानी में! हँसते-गाते, हँसते-गाते, सपनों की कहानी में!\n"
  "धीरे — Slow · तेज़ — Fast · साथ-साथ — Together\n"
  "असली नाव में हमेशा बड़ों के साथ, लाइफ़ जैकेट पहनकर! In a real boat: always with a grown-up and a life jacket.\n"
  "गोलू की कविता #11 · Golu's Rhymes — traditional rhyme with our own Hindi words and our own music. नए वीडियो रोज़ — A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\nChannel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #KidsLearning #shorts #youtubeshorts #RowRowRowYourBoat #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
IG_CAP = ("Row Row Row Your Boat in Hindi & English 🚣 with Golu!\n"
  "बनी तेज़, गोलू धीरे… नाव चलती ही नहीं! साथ-साथ चप्पू चलाओ — और आख़िर में एक सरप्राइज़ 📦\n"
  "Your little one learns धीरे Slow · तेज़ Fast · साथ-साथ Together. Sit face to face, hold hands and row along! 🙌\n"
  "Real boats: always with grown-ups and a life jacket.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#RowRowRowYourBoat #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #PretendPlay #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("नाव चलाओ 🚣 | Row Row Row Your Boat | Hindi Rhymes for Kids | Golu & Dost\n"
  "Bunny rows fast, Golu rows slow… and the boat won't go! What happens when they row साथ-साथ, together? Watch to the end for the surprise 📦\n"
  "Do you have a big empty box at home? Make a box boat with your little one today 👶 and send this to a parent of a toddler 📩\n"
  "Real boats: always with grown-ups and a life jacket.\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#RowRowRowYourBoat #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #PretendPlay #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
    if len(sys.argv) == 4:      # post_meta.py <yt id> <meta id> <out.json>
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:]; t = DATE + " 11:00"
        open(o, "w").write(make_job([yt(None, YT_TITLE, YT_DESC, t, drive_id=y), ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]))
