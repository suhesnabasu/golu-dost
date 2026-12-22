LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-22"   # TUESDAY morning slot 11:00 IST
YT_TITLE = "उल्टे शब्द ↔️ | Opposites for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("उल्टे शब्द सीखो — खुला बंद, बड़ा छोटा, भरी खाली! Opposite words for kids in Hindi and English with Golu the baby elephant.\n"
  "Opposites for kids, ulte shabd, vilom shabd for kids, big and small, open and closed, full and empty — a bilingual preschool cartoon.\n\n"
  "गोलू की दुकान में डिब्बा खुला… ठक! बंद! फिर बड़ा कद्दू, छोटा कद्दू, और संतरों से भरी टोकरी — बनी पूछती है “मेरी बारी?” और सबको संतरे बाँटती है… अब टोकरी खाली!\n"
  "At Golu's play shop the tin box is open… then closed! A big pumpkin and a small pumpkin, a basket full of oranges — Bunny asks for her turn, shares the oranges, and now the basket is empty.\n"
  "खुला — Open · बंद — Closed · बड़ा — Big · छोटा — Small · भरी — Full · खाली — Empty\n"
  "गोलू सीखो #2 · Learn with Golu — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#Opposites #KidsLearning #shorts #youtubeshorts #उल्टेशब्द #HindiForKids #ToddlerLearning #LearnHindi #KidsCartoon #GoluAndDost #creator #smallcreator")
YT_TAGS = "opposites for kids, ulte shabd, उल्टे शब्द, vilom shabd for kids, opposite words in hindi, big and small, open and close, full and empty, bada chhota, khula band, hindi cartoon for kids, golu and dost"
IG_CAP = ("Opposites for kids in Hindi & English ↔️\n"
  "खुला–बंद · बड़ा–छोटा · भरी–खाली — Open–Closed · Big–Small · Full–Empty at Golu's little play shop 🍊\n"
  "Your child learns 3 pairs of opposite words, and Bunny learns to wait for her turn and share the oranges 🧡\n"
  "Play it at home: open and close a box, find a big and a small spoon, fill and empty a cup — “उल्टा क्या है?”\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#Opposites #उल्टेशब्द #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #LearnHindi #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("उल्टे शब्द ↔️ | Opposites for Kids in Hindi & English | Golu & Dost\n"
  "At Golu's play shop: the tin box is खुला (Open)… ठक! बंद (Closed)! A बड़ा (Big) pumpkin and a छोटा (Small) one, a basket भरी (Full) of oranges — then Bunny asks “मेरी बारी?”, shares them all, and the basket is खाली (Empty)!\n"
  "Play it at home: open and close a box, find something big and something small, fill and empty a cup 🍊\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#Opposites #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #LearnHindi #उल्टेशब्द #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re, sys, json
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
    if len(sys.argv) == 4:      # post_meta.py <yt id> <meta id> <out.json>
        sys.path.insert(0, "/home/claude/golu_pipeline"); from buffer_post import *
        y, m, o = sys.argv[1:]; t = DATE + " 11:00"
        open(o, "w").write(make_job([yt(None, YT_TITLE, YT_DESC, t, drive_id=y), ig_reel(None, IG_CAP, t, drive_id=m), ig_story(None, DATE + " 11:05", drive_id=m), fb_reel(None, FB_CAP, t, drive_id=m)]))
