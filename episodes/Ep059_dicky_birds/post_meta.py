LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-28"   # MONDAY morning slot 11:00 IST (traditional rhyme day)
YT_TITLE = "दो चिड़िया कविता 🐦 | Two Little Dicky Birds Rhyme for Kids | Golu & Dost #shorts"
YT_DESC = ("दो नन्ही चिड़ियाँ — बच्चों की कविता हिंदी और इंग्लिश में! Two Little Dicky Birds nursery rhyme for kids with Golu the baby elephant.\n"
  "Two little dicky birds sitting on a wall — hindi rhymes for kids, बच्चों की कविता, nursery rhymes hindi english, a bilingual preschool cartoon for toddlers.\n\n"
  "आज सोमवार! छत की दीवार पर दो नन्ही चिड़ियाँ — नीली पीटर और पीली पॉल। गोलू गाता है: “उड़ जाओ, चिड़िया! वापस आओ, चिड़िया!” पर पीली चिड़िया वापस नहीं आई… बनी अपनी बारी का इंतज़ार करती है और धीरे से बुलाती है — चिड़िया लौट आई! 🌼\n"
  "It's Monday! Two little birds sit on the rooftop wall. Golu sings, the birds fly away and come back — but the yellow bird stays away. Bunny waits for her turn and calls softly, and the bird comes back with a marigold flower hat for Mithu!\n"
  "चिड़िया — Bird · उड़ जाओ — Fly away · वापस आओ — Come back · धीरे बोलो — Speak softly\n"
  "Two little dicky birds sitting on a wall, one named Peter, one named Paul — a traditional finger-play rhyme with our own new melody. Do it with your hands!\n"
  "गोलू की कविता #17 · Golu's Rhymes — रोज़ नई कहानी / A new cartoon every day.\n"
  "Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #KidsSongs #shorts #youtubeshorts #TwoLittleDickyBirds #बच्चोंकीकविता #KidsLearning #ToddlerLearning #NurseryRhymes #HindiForKids #FingerPlay #GoluAndDost #creator #smallcreator")
YT_TAGS = "two little dicky birds, two little dickie birds rhyme, दो चिड़िया कविता, chidiya kavita, चिड़िया गाना, finger play songs for kids, hindi rhymes for kids, बच्चों की कविता, nursery rhymes hindi, hindi english rhymes, bird song for kids, aaj somvar, golu and dost"
IG_CAP = ("Two Little Dicky Birds rhyme for kids in Hindi & English 🐦\n"
  "आज सोमवार! Two little birds on the rooftop wall — “उड़ जाओ… वापस आओ!” But the yellow bird stays away… Bunny waits for her turn and calls softly, and it comes back 🌼\n"
  "Your child learns चिड़िया Bird · उड़ जाओ Fly away · वापस आओ Come back — and copies the finger play with their hands 🙌\n"
  "A gentle lesson too: धीरे बोलो — speak softly to birds.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#TwoLittleDickyBirds #FingerPlay #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("दो चिड़िया कविता 🐦 | Two Little Dicky Birds — Rhyme for Kids in Hindi & English | Golu & Dost\n"
  "It's Monday! Two little birds fly away and come back — but the yellow bird stays away. Bunny asks “मेरी बारी?”, waits, calls softly — and it comes back 🌼\n"
  "चिड़िया Bird · उड़ जाओ Fly away · वापस आओ Come back · “Two little dicky birds sitting on a wall!”\n"
  "Do the finger play with your little one 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#TwoLittleDickyBirds #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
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
