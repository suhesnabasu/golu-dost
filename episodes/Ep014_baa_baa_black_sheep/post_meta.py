"""Ep14 post texts (YouTube / Instagram / Facebook). No 'viral'/'1m'/'views' tags (owner's rule 26 Nov); no subscribe/follow wording for kids."""
LINKS = ("▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n"
         "👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088")
YT_TITLE = "मैं-मैं काली भेड़ 🐑 Baa Baa Black Sheep | Hindi Rhymes for Kids #shorts"
YT_DESC = f"""मैं-मैं काली भेड़ — बच्चों की कविता (हिंदी राइम) गोलू और दोस्तों के साथ! Baa Baa Black Sheep nursery rhyme for kids, sung in Hindi and English.
Baa baa black sheep hindi | hindi rhymes | nursery rhymes for kids | बच्चों की कविता | counting 1 2 3 4 | एक दो तीन चार गिनती.

🐑 मैं-मैं काली भेड़, ऊन है क्या पास? हाँ जी, हाँ जी, तीन थैले ख़ास! एक दादा को, एक दादी को, एक मुन्ने को, जो रहता पास!
🎵 Baa, baa, black sheep, have you any wool? Yes sir, yes sir, three bags full! One for the master, one for the dame, and one for the little boy who lives down the lane!
❄️ It's a frosty morning — Golu is cold, ब्ररर! Our new friend Oonie the lamb shares her wool: एक, दो, तीन, चार — One, two, three, four bags! Golu says धन्यवाद — Thank you! 🦜 And Mithu gets a woolly new hat.
गोलू की कविता #2 · Golu's Rhymes #2 — a traditional rhyme with our own new tune and animation.
नए वीडियो रोज़ — a new cartoon every day! Channel: https://www.youtube.com/@golu_dost1
Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs

{LINKS}

#HindiRhymes #NurseryRhymes #shorts #youtubeshorts #KidsLearning #बच्चोंकीकविता #BaaBaaBlackSheep #ToddlerLearning #HindiForKids #KidsSongs #Counting #GoluAndDost #creator #smallcreator"""
IG = f"""Baa Baa Black Sheep in Hindi & English 🐑 मैं-मैं काली भेड़ | Nursery rhymes for kids
ठंडी सुबह, गोलू को सर्दी! नई दोस्त ऊनी भेड़ ने ऊन बाँटी — एक, दो, तीन, चार थैले! And Golu says धन्यवाद — Thank you! ❄️
Sing it with your little one: one verse in Hindi, one in English — and count the bags together 1-2-3-4.
Know a parent of a toddler? Send this to them 📩
New Golu cartoon every day — full episodes on YouTube (link in bio)

{LINKS}
Link in bio 👆

#HindiRhymes #BaaBaaBlackSheep #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #Counting #instareels #reelsinstagram #explorepage #creator #smallcreator"""
FB = f"""मैं-मैं काली भेड़ 🐑 Baa Baa Black Sheep — Hindi Rhymes for Kids | Golu & Dost
ठंडी सुबह, गोलू को सर्दी! ऊनी भेड़ ने ऊन बाँटी — एक, दो, तीन, चार थैले! One, two, three, four! And a big धन्यवाद — Thank you! ❄️
Sing along with your little one in Hindi and English. Know a parent of a toddler? Share this with them 📩
👉 YouTube: https://www.youtube.com/@golu_dost1

{LINKS}

#HindiRhymes #BaaBaaBlackSheep #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #Counting #fbreels #facebookreels #creator #smallcreator"""
if __name__ == "__main__":
    import re
    print(len(YT_TITLE), YT_TITLE)
    for t in (YT_DESC, IG, FB):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I)
        assert not re.search(r"subscribe|follow", t, re.I) or t is not YT_DESC
    print(len(YT_DESC), len(IG), len(FB))
