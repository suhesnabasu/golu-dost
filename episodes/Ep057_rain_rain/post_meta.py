LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-27"   # SUNDAY morning slot 11:00 IST (traditional rhyme day)
YT_TITLE = "बारिश जाओ कविता 🌧️ | Rain Rain Go Away Rhyme for Kids | Golu & Dost #shorts"
YT_DESC = ("बारिश जाओ — बच्चों की कविता हिंदी और इंग्लिश में! Rain Rain Go Away nursery rhyme for kids with Golu the baby elephant.\n"
  "Rain rain go away rhyme, hindi rhymes for kids, बच्चों की कविता, nursery rhymes hindi english — a bilingual preschool cartoon for toddlers.\n\n"
  "बारिश आई, खेलें कैसे? गोलू गाता है: “बादल भैया, जाओ ना! फिर किसी दिन आओ ना!” फिर आया कोहरा… बनी गाती है “कोहरा-कोहरा, जाओ ना!” और धूप निकल आई! 🌈\n"
  "It rains, so Golu and friends sing to the sleepy cloud. Then thick fog rolls in! Bunny waits for her turn, sings, and the sun comes out.\n"
  "बारिश — Rain · कोहरा — Fog · धूप — Sun\n"
  "Rain, rain, go away, come again another day — a traditional rhyme with our own new melody.\n"
  "गोलू की कविता #16 · Golu's Rhymes — रोज़ नई कहानी / A new cartoon every day.\n"
  "Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#HindiRhymes #KidsSongs #shorts #youtubeshorts #RainRainGoAway #बच्चोंकीकविता #KidsLearning #ToddlerLearning #NurseryRhymes #HindiForKids #GoluAndDost #creator #smallcreator")
YT_TAGS = "rain rain go away, rain rain go away rhyme, बारिश जाओ, baarish kavita, बारिश वाली कविता, hindi rhymes for kids, बच्चों की कविता, nursery rhymes hindi, hindi english rhymes, baby rhymes, weather words for kids, kohra, golu and dost"
IG_CAP = ("Rain Rain Go Away rhyme for kids in Hindi & English 🌧️\n"
  "बारिश आई… Golu sings “बादल भैया, जाओ ना!” — then thick fog rolls in! Bunny waits for her turn, sings “कोहरा-कोहरा, जाओ ना!” and the sun comes out 🌈\n"
  "Your child learns बारिश Rain · कोहरा Fog · धूप Sun — and sings along: “Rain, rain, go away, come again another day!” 🙌\n"
  "Perfect for a rainy or foggy winter morning — sing it together.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#RainRainGoAway #WeatherForKids #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("बारिश जाओ कविता 🌧️ | Rain Rain Go Away — Rhyme for Kids in Hindi & English | Golu & Dost\n"
  "It rains, so Golu and friends sing to the sleepy cloud. Then thick fog rolls in! Bunny asks “मेरी बारी?”, waits, sings — and the sun comes out 🌈\n"
  "बारिश Rain · कोहरा Fog · धूप Sun · “Rain, rain, go away, come again another day!”\n"
  "Sing it with your little one on a rainy or foggy morning 🙌\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#RainRainGoAway #KidsLearning #HindiRhymes #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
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
