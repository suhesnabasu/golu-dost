LINKS = "▶️ YouTube: https://youtube.com/@golu_dost1\n📸 Instagram: https://www.instagram.com/____golu__dost\n👍 Facebook: https://www.facebook.com/profile.php?id=61596727383088"
DATE = "2026-12-29"   # TUESDAY evening slot 18:00 IST (YouTube that day holds Ep39 -> IG/FB only; YouTube via pending_posts)
YT_TITLE = "शरीर के अंग पहेली 👃 | Body Parts for Kids in Hindi | Golu & Dost #shorts"
YT_DESC = ("शरीर के अंग पहेली — नाक, कान, आँखें! Learn body parts for kids in Hindi and English with a fun riddle.\n"
  "Sharir ke ang, naak kaan aankh, body parts name in Hindi and English — a bilingual preschool cartoon paheli.\n\n"
  "मिठू के खिलौना कैमरे से क्लिक! फ़ोटो में कुछ बहुत पास से दिखता है — सूँड़? लंबे कान? चमकती आँखें? बताओ, क्या है!\n"
  "Mithu's toy camera takes super close-up photos — guess the body part before the photo zooms out! Golu's trunk is his nose, Bunny finds her own ears.\n"
  "नाक Nose — सूँघो Smell · कान Ears — सुनो Hear · आँखें Eyes — देखो See\n"
  "गोलू की पहेली #13 · Golu's Riddles — नए वीडियो रोज़ / A new cartoon every day.\n"
  "Channel: https://www.youtube.com/@golu_dost1\nRiddles & Quiz: https://www.youtube.com/playlist?list=PLTUd80s0yrUk\n\n" + LINKS +
  "\n\n#BodyParts #KidsLearning #shorts #youtubeshorts #शरीरकेअंग #HindiForKids #ToddlerLearning #KidsRiddles #बच्चोंकीकविता #GoluAndDost #creator #smallcreator")
YT_TAGS = "body parts for kids, body parts name in hindi and english, शरीर के अंग, sharir ke ang, naak kaan aankh, नाक कान आँख, riddles for kids in hindi, paheli for kids, guess the body part, face parts for kids, hindi cartoon for kids, kids learning hindi english, golu and dost"
IG_CAP = ("Body parts for kids in Hindi & English 👃👂👀\n"
  "Click! 📸 Mithu's toy camera takes a super close-up photo — is it a trunk? long ears? shiny eyes? Guess before it zooms out!\n"
  "Your child learns नाक Nose, कान Ears, आँखें Eyes — and what they do: सूँघो Smell, सुनो Hear, देखो See 💛\n"
  "Play it at home: point and ask “यह क्या है? What is it?”\n"
  "Know a parent of a toddler? Send this to them 📩\n"
  "New Golu cartoon every day — full episodes on YouTube (link in bio 👆)\n\n" + LINKS + "\nLink in bio 👆" +
  "\n\n#BodyParts #शरीरकेअंग #KidsRiddles #KidsLearning #ToddlerLearning #HindiForKids #KidsVideos #NurseryRhymes #बच्चोंकीकविता #KidsSongs #ParentingIndia #GoluAndDost #instareels #reelsinstagram #explorepage #creator #smallcreator")
FB_CAP = ("शरीर के अंग पहेली 👃 | Body Parts Riddle for Kids in Hindi & English | Golu & Dost\n"
  "क्लिक! 📸 A super close-up photo — guess the body part before it zooms out: नाक (Nose), कान (Ears), आँखें (Eyes)! Golu's trunk is his nose, and Bunny waits for her turn and finds her own ears 🐰\n"
  "Play it at home: point and ask your little one “यह क्या है? What is it?” 🧡\n"
  "Send it to a parent of a toddler 📩\n"
  "👉 YouTube: https://www.youtube.com/@golu_dost1\n\n" + LINKS +
  "\n\n#BodyParts #KidsLearning #ToddlerLearning #KidsVideos #KidsQuiz #बच्चोंकीकविता #HindiForKids #KidsSongs #ParentingIndia #GoluAndDost #fbreels #facebookreels #creator #smallcreator")
if __name__ == "__main__":
    import re
    for t in (YT_TITLE + YT_DESC, IG_CAP, FB_CAP): assert not re.search(r"#(viral|views|1m|1Million)", t, re.I), t
    assert not re.search(r"subscribe|follow", YT_TITLE + YT_DESC, re.I); print(len(YT_TITLE), YT_DESC.count("#"), IG_CAP.count("#"), FB_CAP.count("#"))
