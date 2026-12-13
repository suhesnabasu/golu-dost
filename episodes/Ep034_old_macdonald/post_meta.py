LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-14"   # Monday — morning slot 11:00 IST (rhyme day)
YT_TITLE = "जानवरों की आवाज़ 🐮 Old MacDonald Had a Farm | Hindi Rhymes for Kids | Golu & Dost #shorts"
YT_DESC = ("जानवरों की आवाज़ — Old MacDonald Had a Farm बच्चों की कविता हिंदी और इंग्लिश में! Animal sounds for kids in Hindi & English with Golu.\n"
  "Farm animals for kids: गाय म्बाँ Cow moo, बत्तख क्वैक Duck quack, पिल्ला भौं-भौं Puppy woof, भेड़ मैं-मैं Sheep baa. Hindi rhymes for kids, nursery rhymes Hindi, janwaron ki awaz.\n\n"
  "चलो चलें खेत पर, ई-आई-ई-आई-ओ! वहाँ मिली प्यारी गाय… इधर म्बाँ, उधर म्बाँ! बत्तख बोली क्वैक-क्वैक! पिल्ला बोला भौं-भौं! ऊनी बोली मैं-मैं!\n"
  "Old MacDonald had a farm, E-I-E-I-O! And on that farm he had a cow… with a moo-moo here and a moo-moo there! Quack-quack! Woof-woof! Baa-baa!\n"
  "हिंदी में म्बाँ, English में Moo! और हाथी? पूँ-पूँ! 🐘\n"
  "गोलू की कविता #9 · Golu's Rhymes — traditional rhyme with our own music. नए वीडियो रोज़ — A new cartoon every day.\n"
  "Hindi Rhymes for Kids playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs\n\n" + LINKS +
  "\n\n#HindiRhymes #AnimalSounds #shorts #youtubeshorts #KidsLearning #OldMacDonald #बच्चोंकीकविता #HindiForKids #NurseryRhymes #ToddlerLearning #KidsSongs #GoluAndDost #creator #smallcreator")
YT_TAGS = None
IG_CAP = ("Animal sounds for kids in Hindi & English 🐮 Old MacDonald Had a Farm with Golu!\n"
  "गाय — म्बाँ 🐄 बत्तख — क्वैक 🦆 पिल्ला — भौं-भौं 🐶 भेड़ — मैं-मैं 🐑 …और हाथी? पूँ-पूँ! 🐘\n"
  "Make the sounds with your little one — Hindi first, then English! 🙌\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#OldMacDonald #AnimalSounds #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #बच्चोंकीकविता #HindiForKids #KidsSongs #KidsVideos #FarmAnimals #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("जानवरों की आवाज़ | Old MacDonald Had a Farm | Hindi Rhymes for Kids | Golu & Dost\n"
  "Who's hiding in the haystack? A cow (म्बाँ / moo), a duck (क्वैक / quack), a puppy (भौं-भौं / woof) and Oonie the lamb (मैं-मैं / baa)! Learn farm animal sounds in Hindi & English with a sing-along rhyme — and Golu's own sound: पूँ-पूँ! 🐘\n"
  "Make the sounds together with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#OldMacDonald #AnimalSounds #HindiRhymes #NurseryRhymes #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #KidsSongs #ParentingIndia #बच्चोंकीकविता #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
