LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-30"   # WEDNESDAY morning slot 11:00 IST (traditional rhyme day)
YT_TITLE = "One Two Buckle My Shoe 👞 गिनती 1 से 10 | Counting Rhyme for Kids | Golu & Dost #shorts"
YT_DESC = ("One Two Buckle My Shoe — गिनती 1 से 10 की कविता हिंदी और इंग्लिश में! A counting rhyme for kids with Golu the baby elephant.\n"
  "Numbers 1 to 10 for toddlers — ginti 1 se 10, एक दो तीन, counting song in Hindi and English, nursery rhymes hindi, बच्चों की कविता.\n\n"
  "ठक-ठक! गेट पर कौन है? गोलू नए लाल जूते पहनता है और गाता है: “एक, दो — जूते पहनो! तीन, चार — ठक-ठक, खोलो द्वार!” बनी अपनी बारी का इंतज़ार करती है और लकड़ियाँ सीधी रखती है… और नौ, दस — मुर्गी मौसी आ जाती है! 🐔\n"
  "Knock knock! Who's at the gate? Golu puts on his new red shoes and sings the counting rhyme. Bunny waits for her turn and lays the sticks straight — and on nine, ten, Aunty Hen comes in with a rainbow streamer for Mithu!\n"
  "एक One · दो Two · तीन Three · चार Four · पाँच Five · छह Six · सात Seven · आठ Eight · नौ Nine · दस Ten\n"
  "\"One, two, buckle my shoe; three, four, knock at the door…\" — a traditional rhyme (1805) with our own new melody. Count along with your child!\n"
  "गोलू की कविता #18 · Golu's Rhymes — रोज़ नई कहानी / A new cartoon every day.\n"
  "Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n"
  "Counting playlist: https://www.youtube.com/playlist?list=PLeekzJ37JFe0\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #Counting #shorts #youtubeshorts #OneTwoBuckleMyShoe #गिनती #KidsLearning #ToddlerLearning #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = "one two buckle my shoe, counting rhyme for kids, ginti 1 se 10, गिनती 1 से 10, numbers 1 to 10, ek do teen, counting song hindi, hindi rhymes for kids, बच्चों की कविता, nursery rhymes hindi, hindi english rhymes, golu and dost"
IG_CAP = ("One Two Buckle My Shoe — counting 1 to 10 for kids in Hindi & English 👞🐔\n"
  "ठक-ठक! Who's at the gate? Golu puts on his new red shoes, Bunny waits for her turn and lays the sticks straight — and on nine, ten… Aunty Hen comes in! 🌈\n"
  "Your child counts एक-दो-तीन… दस and One to Ten with Golu — and gets a turn to count at the end 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#OneTwoBuckleMyShoe #Counting #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("One Two Buckle My Shoe 👞 | गिनती 1 से 10 — Counting Rhyme for Kids in Hindi & English | Golu & Dost\n"
  "Knock knock! Who's at the gate? Golu puts on his red shoes, Bunny asks “मेरी बारी?” and lays the sticks straight — and nine, ten, here comes Aunty Hen! 🐔\n"
  "एक-दो-तीन… दस · One to Ten — count along with your little one 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#OneTwoBuckleMyShoe #Counting #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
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
