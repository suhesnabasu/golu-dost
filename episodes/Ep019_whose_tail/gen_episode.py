"""Golu & Dost Ep 19 — गोलू की पहेली #3: किसकी पूँछ? | Whose Tail? (soft-3D glossy; Golu's frosty winter-morning BACKYARD:
Ep13 meadow re-lit + NEW golden HAYSTACK; NEW glossy गिलहरी Indian palm squirrel, पिल्ला puppy, मोर peacock — tails peek out of the
haystack, heads pop over it; Mithu's 12th hat = a peacock feather).
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template + glossy Mithu + v2 Bunny
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU, cloud, flower = ns["rg"], ns["GOLU"], ns["cloud"], ns["flower"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()

def espot(x, y, r):  # peacock eye-spot (gold ring, teal, navy heart)
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.2:.1f}" fill="#f2c94c"/><ellipse cx="{x}" cy="{y+r*.08:.1f}" rx="{r*.72:.1f}" ry="{r*.9:.1f}" fill="#19b3a6"/>'
            f'<ellipse cx="{x}" cy="{y+r*.18:.1f}" rx="{r*.42:.1f}" ry="{r*.52:.1f}" fill="#1e2f8a"/><circle cx="{x-r*.2:.1f}" cy="{y-r*.15:.1f}" r="{r*.14:.1f}" fill="#fff" opacity=".8"/>')
def feather(len_=230, w=46, spot=30):  # one peacock feather pointing UP from 0,0
    return (f'<path d="M0,0 L0,{-len_+20}" stroke="#7fb07a" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M0,{-len_*.45:.0f} C{-w},{-len_*.6:.0f} {-w},{-len_-10} 0,{-len_-26} C{w},{-len_-10} {w},{-len_*.6:.0f} 0,{-len_*.45:.0f}Z" fill="url(#gFeath)"/>'
            + espot(0, -len_ + 8, spot))
# Mithu's 12th hat: a peacock feather (drawn ≥1.5× so it reads on a phone)
HAT = ('<g id="m-hat" opacity="0"><g transform="translate(22,-150) rotate(-32) scale(.95)">' + feather(200, 58, 40) + '</g></g>')
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gHay", [(0, "#fff2b0"), (.5, "#f6cf5c"), (1, "#c98f2a")], "40%", "28%", "78%"),
    rg("gSq", [(0, "#e8b98a"), (.55, "#b9784a"), (1, "#7e4a2a")], "38%", "30%", "75%"),
    rg("gSqTail", [(0, "#f0c79a"), (.6, "#b9784a"), (1, "#7e4a2a")], "40%", "35%", "75%"),
    rg("gPup", [(0, "#fff4e0"), (.55, "#f3d2a2"), (1, "#d79a5a")], "38%", "30%", "75%"),
    rg("gPupEar", [(0, "#d99a62"), (1, "#8a5228")], "40%", "30%", "80%"),
    rg("gPea", [(0, "#7fb2ff"), (.55, "#2f6fe0"), (1, "#173a9e")], "38%", "30%", "75%"),
    rg("gFeath", [(0, "#a8f0a0"), (.55, "#2fae6a"), (1, "#0f6e44")], "40%", "40%", "75%"),
    rg("gCanopy", [(0, "#b8e6a0"), (.6, "#5aa65a"), (1, "#2f6e3e")], "40%", "30%", "75%"),
    rg("gSunW", [(0, "#fffbe0"), (.6, "#ffe48a"), (1, "#ffc94a")], "40%", "35%", "70%"),
    lg("gSkyW", [(0, "#a9cdee"), (.6, "#d7e8f8"), (1, "#f3f7ff")]),
    lg("gTrunkT", [(0, "#b07a4a"), (1, "#7a4a24")], 1, 0),
    lg("gFence", [(0, "#f6d6a6"), (1, "#d6a66a")]),
    lg("gGround", [(0, "#7fc46a"), (1, "#5aa64e")]),
])

def eyes(x, y, r=17):
    return "".join(f'<g class="apup"><ellipse cx="{sx*x}" cy="{y}" rx="{r}" ry="{r*1.25:.1f}" fill="#2b1d3a"/><circle cx="{sx*x+r*.35:.1f}" cy="{y-r*.45:.1f}" r="{r*.38:.1f}" fill="#fff"/><circle cx="{sx*x-r*.3:.1f}" cy="{y+r*.35:.1f}" r="{r*.16:.1f}" fill="#fff"/></g>' for sx in (-1, 1))
def blush(x, y): return f'<ellipse cx="{-x}" cy="{y}" rx="20" ry="12" fill="#ff9eb1" opacity=".75"/><ellipse cx="{x}" cy="{y}" rx="20" ry="12" fill="#ff9eb1" opacity=".75"/>'

# ---- NEW animals (head centred at 0,0; ~r105), glossy, no outlines, front-facing
SQ = ('<g id="sq">'
      '<path d="M-92,-50 L-74,-124 L-34,-80Z" fill="url(#gSq)"/><path d="M-80,-66 L-72,-108 L-48,-82Z" fill="#f5b8c8"/><path d="M-74,-124 q-6,-14 4,-22 q2,12 2,20Z" fill="#7e4a2a"/>'
      '<path d="M92,-50 L74,-124 L34,-80Z" fill="url(#gSq)"/><path d="M80,-66 L72,-108 L48,-82Z" fill="#f5b8c8"/><path d="M74,-124 q6,-14 -4,-22 q-2,12 -2,20Z" fill="#7e4a2a"/>'
      '<ellipse cx="0" cy="0" rx="104" ry="96" fill="url(#gSq)"/>'
      '<ellipse cx="-38" cy="38" rx="44" ry="36" fill="#fbead2"/><ellipse cx="38" cy="38" rx="44" ry="36" fill="#fbead2"/>' + eyes(40, -12, 17) + blush(66, 28) +
      '<ellipse cx="0" cy="20" rx="11" ry="8" fill="#e07a90"/><path d="M0,28 q-10,14 -20,4 M0,28 q10,14 20,4" stroke="#5a3a40" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="-12" y="36" width="11" height="17" rx="3" fill="#fff"/><rect x="1" y="36" width="11" height="17" rx="3" fill="#fff"/>'
      '<ellipse cx="-44" cy="-56" rx="26" ry="10" fill="#fff" opacity=".45"/>'
      '<ellipse cx="-34" cy="92" rx="22" ry="16" fill="url(#gSq)"/><ellipse cx="34" cy="92" rx="22" ry="16" fill="url(#gSq)"/></g>')
SQWRAP = ('<g id="sqwrap" opacity="0">'  # the bushy tail wrapped round the squirrel like a blanket
          '<path d="M-118,96 C-180,-10 -130,-150 10,-160" stroke="#d8c8b4" stroke-width="96" fill="none" stroke-linecap="round"/>'
          '<path d="M-118,96 C-180,-10 -130,-150 10,-160" stroke="url(#gSqTail)" stroke-width="70" fill="none" stroke-linecap="round"/>'
          '<path d="M-130,40 C-150,-30 -120,-100 -60,-128" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".35"/></g>')
PUP = ('<g id="pup">'
       '<ellipse cx="-104" cy="6" rx="36" ry="76" fill="url(#gPupEar)" transform="rotate(16 -104 6)"/>'
       '<ellipse cx="104" cy="6" rx="36" ry="76" fill="url(#gPupEar)" transform="rotate(-16 104 6)"/>'
       '<ellipse cx="0" cy="0" rx="108" ry="100" fill="url(#gPup)"/>'
       '<ellipse cx="42" cy="-22" rx="40" ry="34" fill="#d99a5e" opacity=".85"/>'
       '<ellipse cx="0" cy="42" rx="62" ry="44" fill="#fff6e6"/>' + eyes(42, -16, 17) + blush(70, 26) +
       '<ellipse cx="0" cy="22" rx="22" ry="15" fill="#4a2e2a"/><ellipse cx="-7" cy="17" rx="7" ry="4" fill="#fff" opacity=".7"/>'
       '<path d="M0,36 q-14,18 -28,6 M0,36 q14,18 28,6" stroke="#4a2e2a" stroke-width="5" fill="none" stroke-linecap="round"/>'
       '<g id="pup-tongue" opacity="0"><ellipse cx="0" cy="58" rx="13" ry="15" fill="#ff7a9a"/></g>'
       '<ellipse cx="-46" cy="-62" rx="26" ry="10" fill="#fff" opacity=".6"/>'
       '<ellipse cx="-40" cy="96" rx="24" ry="17" fill="url(#gPup)"/><ellipse cx="40" cy="96" rx="24" ry="17" fill="url(#gPup)"/></g>')
PEA = ('<g id="pea">'
       '<ellipse cx="0" cy="112" rx="46" ry="86" fill="url(#gPea)"/>'
       + "".join(f'<path d="M0,-74 L{x},{-140+abs(x)*.4:.0f}" stroke="#2f6fe0" stroke-width="4" stroke-linecap="round"/><ellipse cx="{x}" cy="{-146+abs(x)*.4:.0f}" rx="9" ry="11" fill="#19b3a6"/>' for x in (-26, 0, 26)) +
       '<ellipse cx="0" cy="0" rx="74" ry="82" fill="url(#gPea)"/>'
       '<ellipse cx="-30" cy="-12" rx="25" ry="20" fill="#ffffff" opacity=".92"/><ellipse cx="30" cy="-12" rx="25" ry="20" fill="#ffffff" opacity=".92"/>'
       + eyes(28, -12, 14) + blush(50, 24) +
       '<path d="M-14,14 Q0,4 14,14 Q4,38 0,44 Q-4,38 -14,14Z" fill="#f0bd5a"/>'
       '<ellipse cx="-28" cy="-52" rx="20" ry="9" fill="#fff" opacity=".45"/></g>')
NF = 9; FAN_R = 236
FAN_ANG = [-80 + 160 * i / (NF - 1) for i in range(NF)]
FAN = ('<g id="fan" opacity="0">' + "".join(
        f'<g class="fth" id="fth{i}" transform="rotate(0) scale(.45)">{feather(FAN_R, 44, 30)}</g>' for i in range(NF)) + '</g>')

# tails that peek out of the haystack's LEFT side (drawn pointing left/up from the base at 0,0)
TAIL_SQ = ('<g id="tsq"><g id="tsqr" transform="scale(1.15)">'
           '<path d="M0,0 C-70,-20 -110,-100 -78,-170 C-56,-220 0,-240 34,-206" stroke="#f3d6b4" stroke-width="104" fill="none" stroke-linecap="round"/>'
           '<path d="M0,0 C-70,-20 -110,-100 -78,-170 C-56,-220 0,-240 34,-206" stroke="url(#gSqTail)" stroke-width="80" fill="none" stroke-linecap="round"/>'
           + ''.join(f'<path d="M{x},{y} l{dx},{dy}" stroke="#f3d6b4" stroke-width="9" stroke-linecap="round"/>' for x, y, dx, dy in [(-118,-96,-24,-6),(-126,-150,-24,-10),(-104,-214,-18,-20),(-56,-262,-6,-24),(10,-268,10,-22),(60,-236,22,-12)])
           + '<path d="M-80,-120 C-84,-170 -50,-206 -14,-210" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".35"/></g></g>')
TAIL_PUP = ('<g id="tpup"><g transform="scale(1.7)"><g id="tpupr">'
            '<path d="M16,6 C-30,2 -70,-44 -58,-104 C-54,-114 -44,-112 -44,-100 C-44,-60 -18,-32 18,-24Z" fill="url(#gPupEar)"/>'
            '<path d="M-58,-104 C-56,-118 -42,-116 -46,-98 C-50,-96 -56,-98 -58,-104Z" fill="#fff6e6"/>'
            '<path d="M-40,-60 l-10,-4 M-30,-40 l-10,-2 M-50,-82 l-10,-6" stroke="#e8b07a" stroke-width="4" stroke-linecap="round"/></g></g></g>')
TAIL_PEA = ('<g id="tpea"><g transform="rotate(58) scale(1.05)"><g id="tpear">'
            '<path d="M20,-34 C-100,-46 -230,-30 -330,4 C-230,30 -100,40 20,30Z" fill="url(#gFeath)"/>'
            '<path d="M0,-20 C-100,-26 -200,-16 -300,2" stroke="#c8ffc0" stroke-width="5" fill="none" opacity=".45" stroke-linecap="round"/>'
            + espot(-70, 0, 17) + espot(-150, 0, 15) + espot(-225, 2, 12) + espot(-290, 3, 9) + '</g></g></g>')

# ---- layout (world coords inside the group shifted up 170 px)
GX, GY, GS = 345, 1830, .78          # Golu left-centre
HX, HY = 790, 1560                   # haystack centre (top ≈1325)
AH = 1840                            # animal hidden y (below the clip line)
UP = {"sq": 1262, "pup": 1262, "pea": 1250}
TX, TY = 615, 1450                   # tail base (inside the haystack's left shoulder); tails rise UP out of the hay
TAIL_HID = {"tsq": 340, "tpup": 260, "tpea": 420}
BUN = (112, 1712); BS = .5; BUN_OFF = (-160, 1712)
MI = (236, 1196); MS = .7           # Mithu on the mango-tree branch

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wWhose", "किसकी पूँछ?", "Whose tail?", "#6a1fc2", "#1565c0"),
    ("wSq", "गिलहरी", "Squirrel", "#7a5a40", "#1565c0"),
    ("wWarm", "पूँछ = कंबल", "Tail = blanket!", "#7a5a40", "#2e7d32"),
    ("wPup", "पिल्ला", "Puppy", "#c46a1a", "#1565c0"),
    ("wWell", "शाबाश, बनी!", "Well done, Bunny!", "#d81b60", "#2e7d32"),
    ("wWag", "ख़ुश → पूँछ हिलाता है", "Happy = wag wag!", "#c46a1a", "#2e7d32"),
    ("wPea", "मोर", "Peacock", "#1b6fd0", "#2e7d32"),
    ("wFan", "पंख = पंखा", "Feathers open like a fan!", "#0f8a5a", "#1565c0"),
    ("wPull", "देखो, खींचो मत!", "Look, don't pull!", "#d81b60", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]
RECAP = [("rc1", "गिलहरी", "Squirrel", "#7a5a40"), ("rc2", "पिल्ला", "Puppy", "#c46a1a"), ("rc3", "मोर", "Peacock", "#1b6fd0")]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    w += '<div class="moral" id="wRecap">' + "".join(f'<div class="mw" id="{i}"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div>' for i, hi, en, c in RECAP) + '</div>'
    w += '<div class="xmark" id="xm">✗</div>'
    return w + '<div class="badge">गोलू की पहेली #3 · Golu\'s Riddles</div>'

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.045,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=60): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_wobble(t, n=6, a=3): tl(f'tl.fromTo("#rgolu",{{rotation:0}},{{rotation:{a},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:{n-1},immediateRender:false}},{f(t)});')
def golu_arm(side, rot, t, hold, d=.22):
    o = "-138 -170" if side == "L" else "138 -170"
    tl(f'tl.to("#g-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#g-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-10 -130",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def b_hop(t, h=46, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def hay_shake(t, n=6, a=2.2):
    tl(f'tl.fromTo("#hay",{{rotation:0}},{{rotation:{a},svgOrigin:"{HX} {HY+200}",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#hay",{{rotation:0,svgOrigin:"{HX} {HY+200}"}},{f(t + n*.06 + .01)});')
    tl(f'tl.fromTo("#straw",{{opacity:1,y:0}},{{opacity:0,y:-80,duration:.6,ease:"power2.out",immediateRender:false}},{f(t)});')
def a_move(k, t, y0, y1, d=.3, ease="back.out(1.8)"):
    tl(f'tl.fromTo("#a{k}",{{y:{y0 - AH}}},{{y:{y1 - AH},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def a_wiggle(k, t, n=4):
    tl(f'tl.fromTo("#a{k} > g",{{rotation:0}},{{rotation:5,transformOrigin:"50% 100%",duration:.12,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def tail(k, t, x0, x1, d=.35, ease="back.out(1.6)"):
    tl(f'tl.fromTo("#{k}",{{y:{x0}}},{{y:{x1},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def wag(k, t, n, a, dd=.1):
    tl(f'tl.fromTo("#{k}r",{{rotation:0}},{{rotation:{a},transformOrigin:"100% 100%",duration:{dd},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def xmark(t):
    tl(f'tl.fromTo("#xm",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.22,ease:"back.out(3)",immediateRender:false}},{f(t)}); tl.to("#xm",{{opacity:0,duration:.2}},{f(t+.9)});')
def think(t0, t1):
    tl(f'tl.fromTo("#think",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t0)}); tl.to("#think",{{opacity:0,duration:.2}},{f(t1-.15)});')

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set(".mw",{opacity:0,scale:.3},0); tl.set("#wRecap",{opacity:1},0); tl.set("#xm",{opacity:0},0);')
    tl('tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to(".flw",{{rotation:8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut",stagger:.1}},0);')
    tl(f'tl.to("#sunface",{{rotation:360,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    for i, d in enumerate([90, -70, 60]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.to("#mbob",{{y:-10,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.fromTo(".mote",{{y:0,opacity:.0}},{{y:-260,opacity:.9,duration:{DUR/3:.2f},repeat:2,ease:"none",stagger:{{each:.9}}}},0);')
    for k, x in TAIL_HID.items(): tl(f'tl.set("#{k}",{{y:{x}}},0);')
    # resting look = at the haystack (frame 1 == last frame for the loop)
    tl('tl.set("#gwrap .pup",{x:9,y:-2},0);')
    # ---------- HOOK: hay rustles, a fluffy tail swishes out and tickles Golu's trunk
    tl('tl.set("#tsq",{y:60},0);')
    hay_shake(0.0, 8, 2.4)
    tl(f'tl.fromTo("#tsq",{{y:60}},{{y:0,duration:.4,ease:"back.out(2)",immediateRender:false}},0.05);')
    wag("tsq", 0.1, 8, -14, .14)
    tl(f'tl.fromTo("#punch",{{scale:1.06}},{{scale:1,duration:.6,ease:"power2.out",immediateRender:false}},0);')
    card("wWhose", 0.12, T["b1"] + .1, punch=False)
    happy(T["h1"] + .1, END("h1")); trunk(-34, T["h1"] + .1, .2); g_wobble(T["h1"] + .1, 10, 2.5)
    tl(f'tl.to("#g-ear2",{{rotation:18,duration:.15,yoyo:true,repeat:3}},{f(T["h1"]+.2)});')
    trunk(30, T["q1"]); look(0, T["q1"], 4); look(9, END("q1") - .2, -2)
    # Bunny zooms in TOO FAST from the left (running gag) and guesses "बिल्ली!" (Ep13 callback)
    tl(f'tl.fromTo("#pbunny",{{attr:{{transform:"translate({BUN_OFF[0]},{BUN_OFF[1]}) scale({BS})"}}}},{{attr:{{transform:"translate({BUN[0]+40},{BUN[1]}) scale({BS})"}},duration:.18,ease:"power3.out",immediateRender:false}},{f(T["bun_in"])});')
    tl(f'tl.to("#pbunny",{{attr:{{transform:"translate({BUN[0]},{BUN[1]}) scale({BS})"}},duration:.25,ease:"back.out(3)"}},{f(T["bun_in"]+.18)});')
    tl(f'tl.fromTo("#speedb",{{opacity:.9}},{{opacity:0,duration:.35,immediateRender:false}},{f(T["bun_in"])});')
    b_hop(T["b1"], 50); look(-10, T["b1"], 3)
    xmark(T["x1"])
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(T["x1"])}); tl.set("#b-sad",{{opacity:1}},{f(T["x1"])}); tl.set("#b-sad",{{opacity:0}},{f(T["x1"]+1.0)}); tl.set("#b-smile",{{opacity:1}},{f(T["x1"]+1.0)});')
    # ---------- RIDDLE 1: squirrel (fluffy tail curls)
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-5,svgOrigin:"0 -240",duration:.16,yoyo:true,repeat:3,immediateRender:false}},{f(T["c1"])});')
    look(9, T["c1"] + .6, -2); trunk(32, T["c1"] + .6); trunk(0, END("c1") + .2)
    wag("tsq", T["c1"] + .3, 6, -20, .22)
    think(END("c1") + .05, T["r1"])
    tail("tsq", T["r1"] - .3, 0, TAIL_HID["tsq"], .3, "power2.in")
    a_move("sq", T["r1"] - .1, AH, UP["sq"], .38)
    card("wSq", T["r1"], T["f1"] - .05)
    happy(T["r1"], T["r1"] + 1.1); g_hop(T["r1"], 50); golu_arm("R", -70, T["r1"], .9)
    mithu_talk(CUE["m1"], D["m1"]); m_wing(CUE["m1"])
    tl(f'tl.to("#wSq .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m1"])});')
    # fact: the squirrel wraps its fluffy tail round itself like a blanket
    tl(f'tl.fromTo("#sqwrap",{{opacity:0,scale:.5,transformOrigin:"20% 90%"}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.8)",immediateRender:false}},{f(T["f1"])});')
    card("wWarm", T["f1"] + .1, T["hide1"] + .1)
    tl(f'tl.set("#sq .apup",{{scaleY:.15,transformOrigin:"50% 50%"}},{f(T["f1"]+.5)}); tl.set("#sq .apup",{{scaleY:1}},{f(T["hide1"]-.1)});')
    trunk(-20, T["f1"]); trunk(0, END("f1"))
    a_move("sq", T["hide1"], UP["sq"], AH, .32, "power2.in")
    tl(f'tl.set("#sqwrap",{{opacity:0}},{f(T["hide1"]+.35)});')
    # ---------- RIDDLE 2: puppy — short tail wagging fast; Bunny waits and is RIGHT
    hay_shake(T["peek2"] - .1, 6, 2)
    tail("tpup", T["peek2"], TAIL_HID["tpup"], 0, .3)
    wag("tpup", T["peek2"] + .2, 2 * int((T["b2b"] - T["peek2"]) / .16), -22, .08)
    look(9, T["peek2"], -2)
    tl(f'tl.to("#pbunny",{{attr:{{transform:"translate({BUN[0]+30},{BUN[1]}) scale({BS})"}},duration:.12,ease:"power2.out"}},{f(T["b2a"]-.25)}); tl.to("#pbunny",{{attr:{{transform:"translate({BUN[0]},{BUN[1]}) scale({BS})"}},duration:.25,ease:"back.out(2)"}},{f(T["b2a"]-.1)});')
    tl(f'tl.to("#b-armR",{{rotation:-120,svgOrigin:"60 -146",duration:.22,ease:"back.out(2)"}},{f(T["b2a"])}); tl.to("#b-armR",{{rotation:0,svgOrigin:"60 -146",duration:.3}},{f(T["b2b"]+.5)});')
    tl(f'tl.to("#rbunny",{{rotation:-8,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1}},{f(T["b2a"])});')
    look(-10, T["b2a"], 3); look(9, T["c2"] + .5, -2); trunk(32, T["c2"] + .5); trunk(0, END("c2") + .2)
    think(END("c2") + .05, T["b2b"])
    tail("tpup", T["b2b"] - .25, 0, TAIL_HID["tpup"], .25, "power2.in")
    a_move("pup", T["b2b"] - .05, AH, UP["pup"], .35)
    b_hop(T["b2b"], 70); b_hop(T["b2b"] + .45, 50)
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(T["b2b"])}); tl.set("#b-happy",{{opacity:1}},{f(T["b2b"])}); tl.set("#b-eyes",{{opacity:1}},{f(END("r2"))}); tl.set("#b-happy",{{opacity:0}},{f(END("r2"))});')
    tl(f'tl.fromTo("#b-stars",{{opacity:0,scale:.3}},{{opacity:1,scale:1,svgOrigin:"0 -200",duration:.3,ease:"back.out(2)",immediateRender:false}},{f(T["b2b"])}); tl.to("#b-stars",{{opacity:0,duration:.3}},{f(END("r2"))});')
    card("wPup", T["b2b"], T["r2"] + .05)
    tl(f'tl.set("#pup-tongue",{{opacity:1}},{f(CUE["s2"])}); tl.set("#pup-tongue",{{opacity:0}},{f(END("s2")+.1)});')
    a_wiggle("pup", CUE["s2"], 4)
    card("wWell", T["r2"] + .05, T["m2"] - .05, punch=False)
    happy(T["r2"], END("r2")); g_hop(T["r2"], 50); golu_arm("L", 70, T["r2"], 1.0); look(-10, T["r2"] + .5, 3)
    mithu_talk(CUE["m2"], D["m2"]); m_wing(CUE["m2"])
    card("wPup", T["m2"], T["f2"] - .05, punch=False)
    tl(f'tl.to("#wPup .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m2"])});')
    # fact: a happy puppy wags its tail — Golu wiggles along
    card("wWag", T["f2"], T["hide2"] + .1)
    a_wiggle("pup", T["f2"], 10); g_wobble(T["f2"] + .2, 10, 3); happy(T["f2"] + .2, END("f2"))
    tl(f'tl.set("#pup-tongue",{{opacity:1}},{f(T["f2"])}); tl.set("#pup-tongue",{{opacity:0}},{f(T["hide2"])});')
    a_move("pup", T["hide2"], UP["pup"], AH, .32, "power2.in")
    # ---------- RIDDLE 3: peacock — a long feather train slides out; Mithu thinks it's HIS tail
    hay_shake(T["peek3"] - .1, 6, 2)
    tail("tpea", T["peek3"], TAIL_HID["tpea"], 0, .55, "power2.out")
    wag("tpea", T["peek3"] + .6, 4, 4, .3)
    look(4, T["peek3"] + .2, 5)
    # Mithu checks his own tail: "मेरी पूँछ!"
    tl(f'tl.to("#m-head",{{rotation:24,svgOrigin:"18 -140",duration:.2,ease:"back.out(2)"}},{f(T["m3a"]-.15)});')
    tl(f'tl.fromTo("#mithu",{{rotation:0}},{{rotation:-22,transformOrigin:"50% 100%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(T["m3a"]-.15)}); tl.to("#mithu",{{rotation:0,transformOrigin:"50% 100%",duration:.3}},{f(END("m3a"))});')
    mithu_talk(CUE["m3a"] + .1, D["m3a"]); m_wing(CUE["m3a"], 4)
    tl(f'tl.to("#m-head",{{rotation:0,svgOrigin:"18 -140",duration:.25}},{f(END("m3a"))});')
    look(-12, T["m3a"], -6)
    # Golu chuckles WITH Mithu, then follows the long train with his trunk
    happy(T["c3"], T["c3"] + .9); g_wobble(T["c3"], 6, 2)
    look(6, T["c3"] + 1.0, 6); trunk(38, T["c3"] + 1.0, .5, "power2.inOut"); trunk(0, END("c3") + .3)
    think(END("c3") + .05, T["r3"])
    tail("tpea", T["r3"] - .35, 0, TAIL_HID["tpea"], .3, "power2.in")
    # BIG reveal: the train fans open over the haystack + head pops up
    tl(f'tl.set("#fan",{{opacity:1}},{f(T["r3"]-.08)});')
    a_move("pea", T["r3"] - .1, AH, UP["pea"], .45, "back.out(1.4)")
    for i, a in enumerate(FAN_ANG):
        tl(f'tl.fromTo("#fth{i}",{{attr:{{transform:"rotate(0) scale(.45)"}}}},{{attr:{{transform:"rotate({a:.1f}) scale(1)"}},duration:.55,ease:"back.out(1.5)",immediateRender:false}},{f(T["r3"]+.05+abs(i-(NF-1)/2)*.03)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.07,duration:.5,ease:"power2.out",immediateRender:false}},{f(T["r3"])}); tl.to("#punch",{{scale:1,duration:.6,ease:"power2.inOut"}},{f(T["r3"]+1.4)});')
    card("wPea", T["r3"], T["f3"] - .05, punch=False)
    happy(T["r3"], T["r3"] + 1.2); g_hop(T["r3"], 60); golu_arm("R", -80, T["r3"], 1.0); golu_arm("L", 60, T["r3"] + .12, 1.0)
    mithu_talk(CUE["m3"], D["m3"]); m_wing(CUE["m3"])
    tl(f'tl.to("#wPea .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m3"])});')
    # fact: feathers open like a fan — the fan shimmers wider
    card("wFan", T["f3"], T["m4"] + .2)
    for i, a in enumerate(FAN_ANG):
        tl(f'tl.to("#fth{i}",{{attr:{{transform:"rotate({a*1.12:.1f}) scale(1.06)"}},duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(T["f3"]+.2+i*.02)});')
    a_wiggle("pea", T["f3"] + .3, 4)
    # one feather floats down (nobody plucks it) onto Mithu's head → hat #12
    tl(f'tl.fromTo("#flyfeather",{{opacity:1,x:0,y:0,rotation:0}},{{x:{MI[0]-HX+20},y:{MI[1]-130-(UP["pea"]-200)},rotation:-30,duration:.8,ease:"sine.inOut",immediateRender:false}},{f(T["feather"])}); tl.set("#flyfeather",{{opacity:0}},{f(T["feather"]+.8)});')
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["feather"]+.8)});')
    tl(f'tl.fromTo("#m-hat",{{y:-40}},{{y:0,duration:.25,ease:"bounce.out",immediateRender:false}},{f(T["feather"]+.8)});')
    mithu_talk(CUE["m4"], D["m4"]); m_wing(CUE["m4"], 4); look(-12, T["m4"], -6)
    tl(f'tl.to("#fan",{{opacity:0,duration:.3}},{f(T["hide3"])});')
    a_move("pea", T["hide3"], UP["pea"], AH, .35, "power2.in")
    # ---------- LESSON: look, don't pull
    card("wPull", T["l1"], T["k1"] - .1)
    look(0, T["l1"], 4)
    tl(f'tl.to("#g-trunk",{{rotation:-16,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(T["l1"]+1.0)});')
    trunk(0, END("l1") + .1)
    tail("tsq", T["l1"] + .1, TAIL_HID["tsq"], 0, .4); tail("tsq", T["k1"] - .3, 0, TAIL_HID["tsq"], .25, "power2.in")
    # ---------- RECAP: the three heads pop up one by one with the 3 pills
    for j, (k, rc) in enumerate((("sq", "rc1"), ("pup", "rc2"), ("pea", "rc3"))):
        t = T["k1"] + D["k1"] * (.05 + .3 * j)
        a_move(k, t, AH, UP[k], .28)
        if j < 2: a_move(k, t + D["k1"] * .3, UP[k], AH, .2, "power2.in")
        tl(f'tl.fromTo("#{rc}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.28,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
        trunk(30, t, .2)
        tl(f'tl.to(".mw",{{scale:1.08,duration:.15,yoyo:true,repeat:1,stagger:{D["k2"]/3:.2f}}},{f(T["k2"])});')
    happy(T["k2"], END("k2") + .2); g_hop(T["k2"] + .1, 40); trunk(0, T["k2"])
    tl(f'tl.to(".mw",{{opacity:0,scale:.6,duration:.2}},{f(T["g2"]-.1)});')
    a_move("pea", T["g2"] - .1, UP["pea"], AH, .3, "power2.in")
    # ---------- BYE + loop back to the rustling hay + fluffy tail
    card("wBye", T["g2"], DUR - .45, punch=False)
    tl(f'tl.to("#g-trunk",{{rotation:-26,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(T["g2"])});')
    look(0, T["g2"], 4)
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(DUR-.3)});')
    look(9, DUR - .6, -2)
    tl(f'tl.set("#gwrap .pup",{{x:9,y:-2}},{f(DUR-.35)}); tl.set("#g-trunk",{{rotation:0}},{f(DUR-.35)});')
    hay_shake(DUR - .5, 8, 2.4)
    tail("tsq", DUR - .45, TAIL_HID["tsq"], 60, .4, "power2.out")
    tl(f'tl.to("#pbunny",{{attr:{{transform:"translate({BUN_OFF[0]},{BUN_OFF[1]}) scale({BS})"}},duration:.2,ease:"power3.in"}},{f(DUR-.75)});')
    tl(f'tl.fromTo("#speedb",{{opacity:.9}},{{opacity:0,duration:.3,immediateRender:false}},{f(DUR-.7)});')
    tl(f'tl.to("#punch",{{scale:1.06,duration:.45,ease:"power2.in"}},{f(DUR-.5)});')
    # everyone together on the chorus lines
    for lid in ("a1", "a2", "a3", "l2", "k2"):
        mithu_talk(CUE[lid], D[lid]); b_hop(CUE[lid], 30, .2)
    # blinks
    t = 1.7
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".apup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.9)});')
        t += 3.1
    # lip-sync (pre-drawn mouths toggled by opacity, scale only with svgOrigin)
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            t = round(i / lips["fps"], 3)
            if v == prev: continue
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{t});tl.set("{rest}",{{opacity:1}},{t});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{t});tl.set("{rest}",{{opacity:0}},{t});')
            prev = v
    g = [max(a, b) for a, b in zip(lips["golu"], lips["kids"])]
    bl = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]
    lipsync(g, "#g-mouth", "#g-smile", "-62 -314", [0, .5, .8, 1.1])
    lipsync(bl, "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

def haystack():
    s = (f'<path d="M{HX-262},{HY+205} C{HX-280},{HY-10} {HX-190},{HY-238} {HX},{HY-242} C{HX+190},{HY-238} {HX+280},{HY-10} {HX+262},{HY+205}Z" fill="url(#gHay)"/>')
    import random
    R = random.Random(19)
    for _ in range(46):
        x = HX + R.uniform(-215, 215); y = HY + R.uniform(-190, 180)
        if ((x - HX) / 250) ** 2 + ((y - HY + 10) / 230) ** 2 > .9: continue
        a = R.uniform(-35, 35); l = R.uniform(30, 60)
        c = R.choice(["#fff3b8", "#e3ad3e", "#ffe27a", "#d39a30"])
        s += f'<path d="M{x:.0f},{y:.0f} l{l*math.sin(math.radians(a)):.0f},{-l*math.cos(math.radians(a)):.0f}" stroke="{c}" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
    # straw tufts on the rim + frost cap + gloss
    s += "".join(f'<path d="M{HX+x},{HY+y} l{dx},-34" stroke="#f6cf5c" stroke-width="7" stroke-linecap="round"/>' for x, y, dx in [(-170, -150, -14), (-90, -222, -6), (10, -238, 4), (110, -214, 10), (190, -140, 16)])
    s += f'<path d="M{HX-150},{HY-180} C{HX-80},{HY-246} {HX+80},{HY-246} {HX+150},{HY-180} C{HX+80},{HY-200} {HX-80},{HY-200} {HX-150},{HY-180}Z" fill="#ffffff" opacity=".7"/>'
    s += f'<ellipse cx="{HX-110}" cy="{HY-110}" rx="46" ry="20" fill="#fff" opacity=".35" transform="rotate(-35 {HX-110} {HY-110})"/>'
    straw = "".join(f'<path d="M{HX+x},{HY-230+y} l{dx},-26" stroke="#ffd95a" stroke-width="6" stroke-linecap="round"/>' for x, y, dx in [(-130, 20, -10), (-40, -10, 6), (60, 0, -8), (140, 30, 12), (0, 10, 2)])
    return f'<g id="hay" filter="url(#f3d)">{s}</g><g id="straw" opacity="0">{straw}</g>'

def tree():
    return ('<g id="tree">'
            '<path d="M180,1640 C190,1400 170,1250 200,1120 L270,1120 C290,1260 280,1420 300,1640Z" fill="url(#gTrunkT)"/>'
            '<path d="M240,1200 C300,1170 330,1180 360,1190" stroke="#8a5a30" stroke-width="22" fill="none" stroke-linecap="round"/>'
            '<g filter="url(#f3d)"><circle cx="110" cy="960" r="150" fill="url(#gCanopy)"/><circle cx="300" cy="900" r="160" fill="url(#gCanopy)"/>'
            '<circle cx="220" cy="1040" r="150" fill="url(#gCanopy)"/><circle cx="400" cy="1010" r="110" fill="url(#gCanopy)"/><circle cx="30" cy="1060" r="110" fill="url(#gCanopy)"/></g>'
            '<g fill="#ffffff" opacity=".75"><ellipse cx="300" cy="752" rx="90" ry="22"/><ellipse cx="110" cy="822" rx="80" ry="20"/><ellipse cx="410" cy="910" rx="50" ry="14"/></g>'
            '</g>')

def fence():
    posts = "".join(f'<rect x="{x}" y="1560" width="34" height="140" rx="10" fill="url(#gFence)"/><circle cx="{x+17}" cy="1562" r="17" fill="#f6d6a6"/><ellipse cx="{x+17}" cy="1550" rx="16" ry="7" fill="#fff" opacity=".8"/>' for x in range(-10, 1100, 110))
    return f'<g id="fence" opacity=".95"><rect x="0" y="1590" width="1080" height="20" rx="8" fill="#e8c08a"/><rect x="0" y="1648" width="1080" height="20" rx="8" fill="#e8c08a"/>{posts}</g>'

def html():
    build()
    flowers = "".join(flower(x, y, c, i) for i, (x, y, c) in enumerate([(60, 1880, "#ff6b9a"), (640, 1890, "#a66bff"), (1010, 1880, "#ff6b6b"), (160, 2000, "#a66bff"), (420, 2040, "#ff6b9a"), (760, 2010, "#ffc51c"), (980, 2050, "#ff6b6b")]))
    sunrays = "".join(f'<path d="M0,-96 L12,-124 L-12,-124Z" fill="#ffe27a" transform="rotate({a})"/>' for a in range(0, 360, 30))
    # peacock fan lives inside the peacock group (rises/hides with him), behind his head
    animals = "".join(f'<g transform="translate({HX},{AH})"><g id="a{k}">{pre}<g filter="url(#f3d)">{art}</g>{post}</g></g>'
                      for k, pre, art, post in (("sq", "", SQ, SQWRAP), ("pup", "", PUP, ""),
                                                 ("pea", f'<g transform="translate(0,96)">{FAN}</g>', PEA, "")))
    tails = (f'<g clip-path="url(#clipTail)"><g transform="translate({TX},{TY})">{TAIL_SQ}</g><g transform="translate({TX+10},{TY})">{TAIL_PUP}</g>'
             f'<g transform="translate({TX+30},{TY+20})">{TAIL_PEA}</g></g>')
    flyf = (f'<g transform="translate({HX},{UP["pea"]-200})"><g id="flyfeather" opacity="0"><g transform="scale(.55)">{feather(230, 50, 34)}</g></g></g>')
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob">{MITHU}</g></g></g>'
    speedb = '<g id="speedb" opacity="0">' + "".join(f'<path d="M{-10+i*14},{1590+i*36} l-120,0" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>' for i in range(4)) + '</g>'
    think = (f'<g transform="translate({GX+150},{GY-640})"><g id="think" opacity="0"><circle cx="-60" cy="70" r="12" fill="#fff"/><circle cx="-34" cy="40" r="18" fill="#fff"/>'
             f'<ellipse cx="20" cy="-20" rx="70" ry="54" fill="#fff"/><text x="20" y="4" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="76" fill="#6a1fc2">?</text></g></g>')
    motes = "".join(f'<circle class="mote" cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in [(120, 1500, 4), (420, 1380, 3), (620, 1560, 4), (880, 1420, 3), (980, 1600, 4), (300, 1640, 3), (720, 1300, 3)])
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipAn"><rect x="0" y="0" width="1080" height="1712"/></clipPath><clipPath id="clipTail"><rect x="0" y="0" width="1080" height="1430"/></clipPath></defs>
<rect width="1080" height="1920" fill="url(#gSkyW)"/>
<g transform="translate(965,440)"><circle r="150" fill="#fff6c8" opacity=".35"/><g id="sunface">{sunrays}</g><circle r="80" fill="url(#gSunW)"/>
  <ellipse cx="-24" cy="-10" rx="7" ry="10" fill="#7a4a00"/><ellipse cx="24" cy="-10" rx="7" ry="10" fill="#7a4a00"/>
  <path d="M-26,16 q26,24 52,0" stroke="#7a4a00" stroke-width="6" fill="none" stroke-linecap="round"/></g>
{cloud("cl0", 150, 690, .9)}{cloud("cl1", 700, 760, .7)}{cloud("cl2", 420, 240, .55)}
<g transform="translate(0,-170)">
<g filter="url(#fblurH)"><ellipse cx="200" cy="1600" rx="720" ry="300" fill="#9cc7a0"/><ellipse cx="960" cy="1620" rx="680" ry="320" fill="#8fbfa6"/>
<rect x="0" y="1380" width="1080" height="120" fill="#ffffff" opacity=".35"/></g>
{tree()}
{fence()}
<rect x="0" y="1720" width="1080" height="400" fill="url(#gGround)"/>
<g fill="#ffffff" opacity=".55">{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="5"/>' for x, y, rx in [(80,1760,40),(330,1790,30),(560,1850,46),(900,1800,36),(1000,1900,30),(200,1950,40)])}</g>
<ellipse cx="{HX}" cy="1772" rx="290" ry="28" fill="#2f6a34" opacity=".35"/>
{tails}
<g clip-path="url(#clipAn)">{animals}</g>
{haystack()}
{flyf}
{flowers}
{mithu}
<ellipse cx="{GX}" cy="{GY+6}" rx="120" ry="20" fill="#1f4f24" opacity=".25"/>
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>
{speedb}
<g id="bale" filter="url(#f3d)"><rect x="22" y="1700" width="190" height="108" rx="26" fill="url(#gHay)"/><path d="M40,1730 h150 M40,1760 h150 M40,1786 h150" stroke="#d39a30" stroke-width="5" opacity=".6"/><rect x="22" y="1700" width="190" height="16" rx="8" fill="#fff" opacity=".55"/></g>
<g id="pbunny" transform="translate({BUN_OFF[0]},{BUN_OFF[1]}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>
{think}
{motes}
</g>
</svg>'''
    svg = svg.replace("<defs>", '<defs><filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>', 1)
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfe3f6}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:60% 70%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:20px;width:860px;top:400px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:132px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:86px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.moral{position:absolute;left:40px;width:880px;top:430px;display:flex;justify-content:center;gap:18px}
.mw{background:rgba(255,255,255,.94);border-radius:34px;padding:8px 22px;text-align:center;line-height:1.05;white-space:nowrap;box-shadow:0 8px 0 rgba(20,20,60,.2)}
.mw .hi{font-size:76px;font-weight:800}
.mw .en{font-size:46px;font-weight:800}
.word,.mw,.xmark{opacity:0}
.xmark{position:absolute;left:40px;top:1170px;font-size:150px;font-weight:800;color:#ff3b4e;-webkit-text-stroke:10px #fff;paint-order:stroke fill;line-height:1}
.badge{position:absolute;top:300px;left:150px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 700 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(J)
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam"><div id="punch">{svg}</div></div><div id="ovl">{overlays()}</div></div>
</div>
<script>
{fit}
const tl = gsap.timeline({{paused:true}});
{js}
tl.set({{}},{{}},{DUR});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''

open(f"{PROJ}/index.html", "w").write(html())
print("ok", len(J), "DUR", DUR)
