"""assembles gen_episode.py for Ep39 from the Ep25 source (cast, kitchen, helpers) + Ep36 props + new code"""
import re
S="/home/claude/src/"
a=open(S+"a/src_Ep025_feeling_shy/gen_episode.py").read(); b=open(S+"b/src_Ep036_tidy_up/gen_episode.py").read()
def cut(s,x,y): return s[s.index(x):s.index(y)]
head=a[a.index("import json, math"):a.index("# ---- layout (scene coords")]
doc='"""Golu & Dost Ep 39 — गोलू की पहेली #8: थैले में क्या है? | What\'s in the Bag? (touch riddle; Ep25 kitchen at winter evening, no clock)\nusage: python3 gen_episode.py <project dir>  (built by build39.py from src_Ep025 + src_Ep036 props)"""\n'
# golu scarf tail
tail=cut(b,"TAIL = (","GOLU = GOLU.replace(FLAP, TAIL")
head=head.replace("GOLU = GOLU.replace(FLAP, FLAP +",tail+"GOLU = GOLU.replace(FLAP, TAIL + FLAP +")
# hat: coir wig
i=head.index("HAT = f'"); j=head.index("\n",i)
props=cut(b,"def ball_svg(","def teddy_svg():")+cut(b,"def teddy_svg():","MITHU = open")
props+='''
def wig_svg(s=1.0):   # coconut coir tuft = Mithu's hat #32 "मेरे बाल!" (a fluffy golden-brown mop)
    fr = "M-50,8 C-56,-44 -30,-56 0,-56 C30,-56 56,-44 50,8 " + " ".join(f"L{x},{y}" for x, y in ((44,-4),(38,14),(30,-2),(22,12),(14,-4),(6,10),(-2,-4),(-10,12),(-18,-3),(-26,13),(-34,-3),(-42,14))) + "Z"
    st = "".join(f'<path d="M{x*.18:.0f},-52 Q{x*1.05:.0f},-44 {x},{4 if k%2 else -4}" stroke="{("#a86d33","#f7dca8")[k%2]}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>' for k, x in enumerate(range(-42, 43, 12)))
    return f'<g transform="scale({s})"><path d="{fr}" fill="url(#gWig)" stroke="#c98f4c" stroke-width="5" stroke-linejoin="round"/>{st}</g>'
def coco_svg():   # नारियल: brown hairy shell + a cut white piece in front (no "face")
    random.seed(39); fib = ""
    for k in range(30):
        an = random.uniform(0, 2*math.pi); r = 52*math.sqrt(random.random())*.9; x, y = r*math.cos(an), r*math.sin(an)
        fib += f'<path d="M{x:.0f},{y:.0f} q{random.uniform(-8,8):.0f},{random.uniform(6,10):.0f} {random.uniform(-4,4):.0f},{random.uniform(16,24):.0f}" stroke="{random.choice(("#7a4a22","#e6bd86","#8f5c2a"))}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".65"/>'
    edge = "".join(f'<path d="M{52*math.cos(t):.0f},{52*math.sin(t):.0f} q{6*math.cos(t+.8):.0f},{6*math.sin(t+.8):.0f} {10*math.cos(t+.4):.0f},{10*math.sin(t+.4):.0f}" stroke="#a87340" stroke-width="4" fill="none" stroke-linecap="round"/>' for t in [q*math.pi/9 + .1*((q*7)%3) for q in range(18)])
    piece = ('<g transform="translate(34,38) rotate(-14)"><path d="M-40,-10 A40,40 0 0 0 40,-10 Z" fill="#8f5c2a"/><path d="M-34,-10 A34,33 0 0 0 34,-10 Z" fill="#ffffff"/><path d="M-20,-10 A20,15 0 0 0 20,-10 Z" fill="#e9f3fb"/><ellipse cx="0" cy="-10" rx="40" ry="5" fill="#fffdf6"/></g>')
    return (f'{edge}<circle r="58" fill="url(#gCoco)"/><g clip-path="url(#clipCoco)">{fib}</g><ellipse cx="-22" cy="-28" rx="18" ry="10" fill="#fff0d4" opacity=".5" transform="rotate(-30 -22 -28)"/>{piece}')
'''
head=head[:i]+props+"HAT = f'<g id=\"m-hat\" opacity=\"0\"><g transform=\"translate(14,-226) rotate(-4)\">{wig_svg(1.25)}</g></g>'"+head[j:]
head=head.replace('    lg("gWall"','''    rg("gBall", [(0, "#ff9a8a"), (.55, "#ff5a4e"), (1, "#c8231c")], "38%", "30%", "75%"),
    rg("gTed", [(0, "#f2c58e"), (.55, "#c98a4e"), (1, "#8f5a2c")], "38%", "30%", "75%"),
    rg("gTedIn", [(0, "#ffe6c8"), (1, "#f0c08c")], "45%", "40%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gWig", [(0, "#f9dfa6"), (.6, "#e0ad62"), (1, "#c08442")], "40%", "30%", "75%"),
    rg("gCoco", [(0, "#e6b97e"), (.55, "#ad7540"), (1, "#774820")], "38%", "30%", "75%"),
    rg("gBag", [(0, "#d6b4ff"), (.5, "#9a68ea"), (1, "#6236b4")], "36%", "24%", "85%"),
    rg("gStool", [(0, "#ff9fc4"), (.6, "#ff6fa5"), (1, "#d8437c")], "40%", "30%", "75%"),
    lg("gWall"''')
helpers=cut(a,"J = []\ndef tl","def build():")
lips_=a[a.index("    def lipsync("):a.index("# ---------------- set: Golu's kitchen")]
blink=a[a.index("    # blinks (offset"):a.index("    def lipsync(")]
kit=cut(a,"def kitchen():","def plate():")
kit=kit.replace("range(0, 600, 60)","range(0, 1080, 60)").replace('width="610" height="34"','width="1080" height="34"').replace('width="600" height="80"','width="1080" height="80"').replace('width="600" height="10"','width="1080" height="10"')
kit=kit.replace("{lamp}{glow}{cool}","{decor()}{glow}")
cssjs=a[a.index('    css = """'):a.index('open(f"{PROJ}/index.html"')]
cssjs=cssjs.replace('.word{position:absolute;left:60px;width:780px;top:428px;','.word{position:absolute;left:90px;width:780px;top:404px;')
cssjs=cssjs.replace('.badge{','.word .pill{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:10px 34px 16px}\n.word svg{height:96px;width:96px;vertical-align:-14px;margin-right:18px}\n.pills{display:flex;gap:18px;justify-content:center}.pills .p{background:rgba(255,255,255,.95);border-radius:40px;padding:12px 10px 16px;width:258px;opacity:0;box-shadow:0 8px 0 rgba(20,20,60,.18)}\n.pills svg{height:76px;width:76px;margin:0;display:block;margin:0 auto}.pills .ph{font-size:64px;font-weight:800;line-height:1.12}.pills .pe{font-size:50px;font-weight:800;line-height:1.05}\n.badge{').replace(".word > div').","#NO"  )
cssjs=cssjs.replace("document.querySelectorAll('#NOforEach","document.querySelectorAll('.word .hi,.word .en').forEach").replace("el.offsetWidth > 700 ","el.offsetWidth > 690 ")
new=open("part39.py").read()
p1,p2,p3=new.split("#@@SPLIT@@")
out=doc+head+p1+helpers+p2+blink+lips_+p3.replace("#@@KITCHEN@@",kit)+cssjs+'open(f"{PROJ}/index.html", "w").write(html())\nprint("ok", len(J), "DUR", DUR)\n'
open("gen_episode.py","w").write(out); print(len(out))
