"""Ep18 post texts (YouTube / Instagram / Facebook). No 'viral'/'1m'/'views' tags (owner's rule 26 Nov); no subscribe/follow wording for kids."""
LINKS = ("▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n"
         "👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088")
YT_TITLE = "मछली जल की रानी है 🐟 Machli Jal Ki Rani Hai | Hindi Rhymes for Kids #shorts"
YT_TAGS = ["machli jal ki rani hai", "मछली जल की रानी है", "machhli jal ki rani", "मछली जल की रानी", "hindi rhymes for kids",
           "बच्चों की कविता", "hindi balgeet", "nursery rhymes hindi", "fish rhyme hindi", "fish song for kids", "kids songs hindi",
           "hindi rhymes", "golu elephant cartoon", "गोलू और दोस्त", "Golu and Dost"]
YT_DESC = f"""मछली जल की रानी है — बच्चों की कविता (हिंदी बालगीत) गोलू और दोस्तों के साथ! Machli Jal Ki Rani Hai Hindi rhyme for kids, sung in Hindi and English.
Hindi rhymes for kids | nursery rhymes hindi | बच्चों की कविता | मछली — Fish, पानी — Water.

🐟 मछली जल की रानी है, जीवन उसका पानी है! हाथ लगाओ, डर जाएगी — दूर से देखो, मुस्काएगी!
🎵 Little fish, the water queen, water is her home — so clean! Touch her? Oh, she'll get a fright! Wave hello — she smiles so bright!
🪷 At the village pond, Golu, Pari, Chintu and Mithu meet the Fish Queen. Golu learns to wave instead of touching — "इसे पानी में रहने दो! Let her stay in the water!" — and we count एक, दो, तीन मछलियाँ — One, two, three fish!
गोलू की कविता #4 · Golu's Rhymes #4 — a traditional Hindi folk rhyme with a kind new ending, our own tune and animation.
नए वीडियो रोज़ — a new cartoon every day! Channel: https://www.youtube.com/@golu_dost1
Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs

{LINKS}

#HindiRhymes #KidsLearning #shorts #youtubeshorts #बच्चोंकीकविता #MachliJalKiRaniHai #NurseryRhymes #ToddlerLearning #HindiForKids #KidsSongs #GoluAndDost #creator #smallcreator"""
IG = f"""Machli Jal Ki Rani Hai 🐟 मछली जल की रानी है | Hindi rhymes for kids in Hindi & English
गाँव के तालाब पर मछली रानी! मछली — Fish, पानी — Water. Golu learns to wave hello instead of touching: "इसे पानी में रहने दो — Let her stay in the water!" 🪷 Then count 1, 2, 3 baby fish!
Sing it with your little one: one verse in Hindi, one in English — a gentle lesson about being kind to animals.
Know a parent of a toddler? Send this to them 📩
New Golu cartoon every day — full episodes on YouTube (link in bio)

{LINKS}
Link in bio 👆

#HindiRhymes #MachliJalKiRaniHai #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #FishRhyme #instareels #reelsinstagram #explorepage #creator #smallcreator"""
FB = f"""मछली जल की रानी है 🐟 Machli Jal Ki Rani Hai — Hindi Rhymes for Kids | Golu & Dost
गाँव के तालाब पर मछली रानी! मछली — Fish, पानी — Water. Golu waves hello instead of touching: "इसे पानी में रहने दो — Let her stay in the water!" Then count एक, दो, तीन मछलियाँ — One, two, three fish! 🪷
Sing along with your little one in Hindi and English. Know a parent of a toddler? Share this with them 📩
👉 YouTube: https://www.youtube.com/@golu_dost1

{LINKS}

#HindiRhymes #MachliJalKiRaniHai #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator"""
if __name__ == "__main__":
    import re
    print(len(YT_TITLE), YT_TITLE)
    for t in (YT_DESC, IG, FB, YT_TITLE):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I)
    assert not re.search(r"subscribe|follow", YT_DESC + YT_TITLE, re.I)
    print(len(YT_DESC), len(IG), len(FB), IG.count('#'))
