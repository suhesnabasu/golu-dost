LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-12"   # Saturday evening slot 18:00 IST = next_post_date_18 (YouTube 0/2 that day)
YT_TITLE = "दोस्ती की कहानी 🤝 आओ साथ खेलो | Friendship Story for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("दोस्ती की कहानी — आओ, साथ खेलो! A friendship story for kids in Hindi and English: feeling left out and inviting a friend to play.\n"
  "Moral story in Hindi for kids, hindi kahani, kindness story — a bilingual preschool cartoon.\n\n"
  "गोलू और बनी बॉल खेल रहे हैं… पर हम्प्टी दीवार पर अकेला रह गया। गोलू ने देखा और बोला — आओ, साथ खेलो! हम्प्टी नीचे नहीं आ सकता, तो खेल ऊपर आ गया!\n"
  "Golu and Bunny play catch, but Humpty is left out on the wall. Golu notices and says: Come, play with us! Humpty throws, everyone catches — all together!\n"
  "कोई अकेला हो, तो बोलो — आओ, साथ खेलो! / If a friend is alone, say: Come, play with us!\n"
  "गोलू की कहानियाँ #9 · Golu's Stories — रोज़ नई कहानी / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#MoralStory #KidsLearning #shorts #youtubeshorts #HindiKahani #HindiForKids #ToddlerLearning #FriendshipStory #बच्चोंकीकहानी #GoluAndDost #creator #smallcreator")
IG_CAP = ("Friendship story for kids in Hindi & English 🤝🏐\n"
  "Golu and Bunny are playing catch… but Humpty is left out on the wall (अकेला 🥺). Golu notices and says the magic line: 'आओ, साथ खेलो! — Come, play with us!' Humpty can't come down, so the game comes to him 💛\n"
  "Ask your little one at the pause: 'Have you ever felt left out?' 👶 Then practise the line together.\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS +
  "\n\n#FriendshipStory #MoralStory #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #HindiKahani #ParentingIndia #बच्चोंकीकहानी #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("दोस्ती की कहानी | Friendship Story for Kids in Hindi & English | Golu & Dost\n"
  "Humpty is left out on the wall 🥺 — Golu notices and invites him: 'आओ, साथ खेलो! Come, play with us!' Watch how the friends change the game so everyone can play 🏐💛\n"
  "कोई अकेला हो, तो बोलो — आओ, साथ खेलो! Watch with your little one 👶 and send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#FriendshipStory #MoralStory #KidsLearning #ToddlerLearning #KidsVideos #HindiForKids #HindiKahani #ParentingIndia #बच्चोंकीकहानी #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I)
    print(len(YT_TITLE), len(YT_DESC), len(IG_CAP), len(FB_CAP), IG_CAP.count("#"))
