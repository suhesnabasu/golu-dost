"""Ep16 post texts (YouTube / Instagram / Facebook). No 'viral'/'1m'/'views' tags (owner's rule 26 Nov); no subscribe/follow wording for kids; no 'now/tonight' timing in the title (posts at 11:00)."""
LINKS = ("▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n"
         "👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088")
YT_TITLE = "टिम-टिम नन्हा तारा ⭐ Twinkle Twinkle Little Star | Hindi Rhymes for Kids #shorts"
YT_TAGS = ["twinkle twinkle little star", "twinkle twinkle little star hindi", "टिमटिम तारा", "तारा कविता", "बच्चों की कविता",
           "hindi rhymes for kids", "nursery rhymes hindi english", "hindi rhymes", "kids songs hindi", "chand tare rhyme",
           "star moon sky for kids", "golu elephant cartoon", "गोलू और दोस्त", "Golu and Dost", "bedtime rhyme"]
YT_DESC = f"""टिम-टिम नन्हा तारा — बच्चों की कविता (हिंदी राइम) गोलू और दोस्तों के साथ! Twinkle Twinkle Little Star nursery rhyme for kids, sung in Hindi and English.
Twinkle twinkle little star hindi | hindi rhymes for kids | nursery rhymes | बच्चों की कविता | तारा, चाँद, आसमान — Star, Moon, Sky.

⭐ टिम-टिम-टिम-टिम नन्हा तारा, कितना प्यारा, सबसे न्यारा! आसमान में ऊपर-ऊपर, हीरे जैसा, सुंदर-सुंदर!
🎵 Twinkle, twinkle, little star, how I wonder what you are! Up above the world so high, like a diamond in the sky!
🌙 A starry night at Golu's hut: Golu, Oonie the lamb and Mithu learn तारा — Star, चाँद — Moon, आसमान — Sky, and count एक, दो, तीन तारे — One, two, three stars! And when Golu reaches up… the little star smiles back.
गोलू की कविता #3 · Golu's Rhymes #3 — a traditional rhyme (Jane Taylor, 1806) with our own new tune and animation.
नए वीडियो रोज़ — a new cartoon every day! Channel: https://www.youtube.com/@golu_dost1
Hindi Rhymes playlist: https://www.youtube.com/playlist?list=PLU_6cS2QtwHs

{LINKS}

#HindiRhymes #NurseryRhymes #shorts #youtubeshorts #KidsLearning #बच्चोंकीकविता #TwinkleTwinkleLittleStar #ToddlerLearning #HindiForKids #KidsSongs #GoluAndDost #creator #smallcreator"""
IG = f"""Twinkle Twinkle Little Star in Hindi & English ⭐ टिम-टिम नन्हा तारा | Nursery rhymes for kids
तारों भरी रात, गोलू की झोंपड़ी! तारा, चाँद, आसमान — Star, Moon, Sky! एक, दो, तीन तारे गिनो — and watch the little star smile back at Golu 🌙
Sing it with your little one: one verse in Hindi, one in English — then count the stars from your window tonight.
Know a parent of a toddler? Send this to them 📩
New Golu cartoon every day — full episodes on YouTube (link in bio)

{LINKS}
Link in bio 👆

#HindiRhymes #TwinkleTwinkleLittleStar #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #BedtimeRhymes #instareels #reelsinstagram #explorepage #creator #smallcreator"""
FB = f"""टिम-टिम नन्हा तारा ⭐ Twinkle Twinkle Little Star — Hindi Rhymes for Kids | Golu & Dost
तारों भरी रात! तारा, चाँद, आसमान — Star, Moon, Sky! एक, दो, तीन तारे — One, two, three stars! And the little star smiles back at Golu 🌙
Sing along with your little one in Hindi and English. Know a parent of a toddler? Share this with them 📩
👉 YouTube: https://www.youtube.com/@golu_dost1

{LINKS}

#HindiRhymes #TwinkleTwinkleLittleStar #KidsLearning #ToddlerLearning #KidsVideos #NurseryRhymes #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator"""
if __name__ == "__main__":
    import re
    print(len(YT_TITLE), YT_TITLE)
    for t in (YT_DESC, IG, FB):
        assert not re.search(r"#(viral|views|1m|1Million)", t, re.I)
    assert not re.search(r"subscribe|follow", YT_DESC + YT_TITLE, re.I)
    print(len(YT_DESC), len(IG), len(FB), IG.count('#'))
