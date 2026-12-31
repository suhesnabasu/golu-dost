LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-31"   # THURSDAY morning slot 11:00 IST (New Year's Eve)
YT_TITLE = "उल्टी गिनती 10 से 1 🎈 New Year Countdown for Kids #shorts"
YT_DESC = ("उल्टी गिनती 10 से 1 — नया साल मुबारक! New Year countdown for kids in Hindi and English with Golu the baby elephant.\n"
  "Count backwards from 10 to 1 — ulti ginti 10 se 1, counting down for toddlers, Happy New Year cartoon for kids, गिनती, बच्चों का कार्टून.\n\n"
  "आज रात नया साल आएगा! बनी बहुत जल्दी में है — “एक! नया साल!” — पर पहले उल्टी गिनती! गोलू कहता है दस, नौ, आठ… और बच्चे इंग्लिश में बोलते हैं। बनी पूछती है “मेरी बारी?”, इंतज़ार करती है, और आख़िरी तीन उसके: तीन, दो, एक — नया साल मुबारक! 🎈\n"
  "New Year comes tonight! Bunny is too fast — “One! New Year!” — but first, the countdown. Golu counts in Hindi, the kids answer in English, and Bunny waits for her turn to say the last three: three, two, one — Happy New Year!\n"
  "दस Ten · नौ Nine · आठ Eight · सात Seven · छह Six · पाँच Five · चार Four · तीन Three · दो Two · एक One\n"
  "आज रात सबके साथ उल्टी गिनती करना! Count down together tonight 🎉 (no fireworks needed — just balloons and fairy lights!)\n"
  "गोलू सीखो #5 · Learn with Golu — रोज़ नई कहानी / A new cartoon every day.\n"
  "Counting playlist: https://www.youtube.com/playlist?list=PLeekzJ37JFe0\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#Countdown #KidsLearning #shorts #youtubeshorts #NewYear #HappyNewYear #गिनती #ToddlerLearning #HindiForKids #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = "new year countdown for kids, ulti ginti 10 se 1, उल्टी गिनती, counting backwards 10 to 1, countdown for kids, happy new year kids, naya saal mubarak, गिनती, hindi counting for kids, numbers 10 to 1, cartoon for kids hindi, golu and dost"
IG_CAP = ("New Year countdown for kids in Hindi & English 🎈 उल्टी गिनती 10 से 1!\n"
  "Bunny shouts “One! New Year!” way too early 😄 — so Golu teaches the countdown: दस, नौ, आठ… and Bunny waits for her turn to say the last three!\n"
  "Count down with your little one tonight — तीन, दो, एक… नया साल मुबारक! Happy New Year! ✨\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#Countdown #NewYear #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("उल्टी गिनती 10 से 1 🎈 | New Year Countdown for Kids in Hindi & English | Golu & Dost\n"
  "Bunny shouts “एक! नया साल!” too early — first the countdown! Golu counts दस, नौ, आठ…, the kids answer Ten, Nine, Eight…, and Bunny gets the last three after asking “मेरी बारी?” 🙌\n"
  "Count down together tonight — नया साल मुबारक! Happy New Year! ✨\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#Countdown #NewYear #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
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
