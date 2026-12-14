"""Golu & Dost Ep 36 — अच्छी आदतें #2: खिलौने समेटो | Tidy Up Toys
(soft-3D glossy, Golu's PLAYROOM on a sunny WINTER MORNING: toy box, cupboard cubby, toys on the rug).
usage: python3 gen_episode.py <project dir>   (needs timing.json, mithu_src.txt, bunny_v2.svg.txt next to this file and <proj>/assets/lips.json)
Built from src_Ep027 (playroom, helpers, Bunny v2, Mithu, Golu scarf tail) + src_Ep021 (teddy) + src_Ep033 (striped ball)."""
import json, math, sys, os, random, re
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU = ns["rg"], ns["GOLU"]
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '</g>')
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU   # signature YELLOW bow-knot left of the collar + Ep26 scarf tail
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

# ---------------- NEW props (glossy, no outlines) ----------------
def top_svg(s=1.0):      # लट्टू spinning top (Mithu's hat #29)
    return (f'<g transform="scale({s})">'
            '<rect x="-10" y="-86" width="20" height="30" rx="8" fill="#b07a52"/><rect x="-6" y="-84" width="6" height="22" rx="3" fill="#e0b08a"/>'
            '<path d="M0,-62 C48,-62 64,-22 54,4 C42,32 16,52 0,78 C-16,52 -42,32 -54,4 C-64,-22 -48,-62 0,-62Z" fill="url(#gTop)"/>'
            '<path d="M-60,-16 Q0,6 60,-16" stroke="#ffd23f" stroke-width="13" fill="none" stroke-linecap="round"/>'
            '<path d="M-44,22 Q0,40 44,22" stroke="#4fc3f7" stroke-width="11" fill="none" stroke-linecap="round"/>'
            '<path d="M-7,72 L0,96 L7,72Z" fill="#9aa3b5"/>'
            '<ellipse cx="-24" cy="-36" rx="16" ry="9" fill="#ffffff" opacity=".55" transform="rotate(-25 -24 -36)"/></g>')
def car_svg(s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="34" rx="76" ry="9" fill="#3a2e4a" opacity=".18"/>'
            '<path d="M-44,-30 C-36,-64 30,-64 40,-30Z" fill="url(#gCar)"/><path d="M-30,-32 C-24,-54 -4,-56 -4,-32Z M6,-32 C6,-56 24,-54 28,-32Z" fill="#d8f2ff"/>'
            '<rect x="-74" y="-34" width="148" height="50" rx="24" fill="url(#gCar)"/>'
            '<rect x="-60" y="-28" width="96" height="10" rx="5" fill="#ffffff" opacity=".45"/>'
            '<circle cx="66" cy="-10" r="8" fill="#fff3a0"/>'
            '<circle cx="-42" cy="18" r="19" fill="#3a3550"/><circle cx="42" cy="18" r="19" fill="#3a3550"/>'
            '<circle cx="-42" cy="18" r="7" fill="#f3e2c0"/><circle cx="42" cy="18" r="7" fill="#f3e2c0"/></g>')
SYM = {"star": '<path d="M0,-16 L5,-5 L16,-4 L8,4 L10,15 L0,9 L-10,15 L-8,4 L-16,-4 L-5,-5Z" fill="#ffffff"/>',
       "dot": '<circle r="13" fill="#ffffff"/>',
       "heart": '<path d="M0,14 C-22,-2 -14,-18 0,-8 C14,-18 22,-2 0,14Z" fill="#ffffff"/>'}
def block_svg(c1, c2, sym, s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="36" rx="40" ry="7" fill="#3a2e4a" opacity=".16"/>'
            f'<rect x="-34" y="-34" width="68" height="68" rx="14" fill="{c2}"/><rect x="-34" y="-34" width="68" height="58" rx="14" fill="{c1}"/>'
            f'<rect x="-26" y="-28" width="30" height="9" rx="4" fill="#ffffff" opacity=".45"/>{SYM[sym]}</g>')
def ball_svg(s=1.0):
    return (f'<g transform="scale({s})"><circle r="34" fill="url(#gBall)"/>'
            '<path d="M-33,-8 Q0,6 33,-8 L32,6 Q0,20 -32,6Z" fill="#ffd23f"/>'
            '<path d="M-26,22 Q0,32 26,22 L20,29 Q0,36 -20,29Z" fill="#4a8fe0"/>'
            '<ellipse cx="-12" cy="-18" rx="11" ry="6" fill="#ffffff" opacity=".6" transform="rotate(-25 -12 -18)"/></g>')
def bow_shape(s=1.0):
    return (f'<g transform="scale({s})"><path d="M0,0 C-20,-34 -66,-40 -70,-6 C-72,26 -26,26 0,0Z" fill="#4a8fe0"/><path d="M0,0 C20,-34 66,-40 70,-6 C72,26 26,26 0,0Z" fill="#4a8fe0"/>'
            '<path d="M-6,6 l-22,40 l16,-4 l6,14 l8,-44z M6,6 l22,40 l-16,-4 l-6,14 l-8,-44z" fill="#2a62b8"/>'
            '<circle r="15" fill="#2a62b8"/><circle cx="-4" cy="-5" r="5" fill="#9fd0ff"/></g>')
def teddy_svg():   # Ep21 teddy (blue bow)
    return ('<g><ellipse cx="0" cy="74" rx="70" ry="14" fill="#2a1a10" opacity=".18"/>'
            '<ellipse cx="-34" cy="66" rx="22" ry="16" fill="url(#gTed)"/><ellipse cx="34" cy="66" rx="22" ry="16" fill="url(#gTed)"/>'
            '<ellipse cx="-44" cy="10" rx="16" ry="26" fill="url(#gTed)" transform="rotate(30 -44 10)"/><ellipse cx="44" cy="10" rx="16" ry="26" fill="url(#gTed)" transform="rotate(-30 44 10)"/>'
            '<ellipse cx="0" cy="24" rx="46" ry="50" fill="url(#gTed)"/><ellipse cx="0" cy="30" rx="26" ry="28" fill="url(#gTedIn)"/>'
            '<circle cx="-30" cy="-84" r="17" fill="url(#gTed)"/><circle cx="30" cy="-84" r="17" fill="url(#gTed)"/><circle cx="-30" cy="-84" r="8" fill="#f0c08c"/><circle cx="30" cy="-84" r="8" fill="#f0c08c"/>'
            '<circle cx="0" cy="-50" r="42" fill="url(#gTed)"/><ellipse cx="0" cy="-36" rx="19" ry="14" fill="url(#gTedIn)"/><ellipse cx="0" cy="-42" rx="7" ry="5" fill="#4a2a14"/>'
            '<circle cx="-15" cy="-58" r="5" fill="#2a1a10"/><circle cx="15" cy="-58" r="5" fill="#2a1a10"/><circle cx="-13" cy="-60" r="1.8" fill="#fff"/><circle cx="17" cy="-60" r="1.8" fill="#fff"/>'
            '<path d="M-6,-32 q6,6 12,0" stroke="#4a2a14" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(0,-8)">{bow_shape(.42)}</g></g>')

MITHU = open(f"{HERE}/mithu_src.txt").read()
# Mithu's 29th hat: the spinning TOP (upright, small knob up, clear of his eyes)
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(6,-300) rotate(-8)">{top_svg(1.0)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gSun", [(0, "#fffbe0"), (.6, "#ffe27a"), (1, "#ffc93c")], "40%", "35%", "70%"),
    rg("gPouf", [(0, "#ffb3cf"), (.6, "#f06a9a"), (1, "#c83f70")], "40%", "30%", "75%"),
    rg("gTop", [(0, "#ff9a8a"), (.55, "#ff4b3e"), (1, "#c8231c")], "38%", "30%", "75%"),
    rg("gCar", [(0, "#bfe8ff"), (.55, "#4fb3f7"), (1, "#2a7fd0")], "38%", "25%", "80%"),
    rg("gBall", [(0, "#ff9a8a"), (.55, "#ff5a4e"), (1, "#c8231c")], "38%", "30%", "75%"),
    rg("gTed", [(0, "#f2c58e"), (.55, "#c98a4e"), (1, "#8f5a2c")], "38%", "30%", "75%"),
    rg("gTedIn", [(0, "#ffe6c8"), (1, "#f0c08c")], "45%", "40%", "70%"),
    rg("gSunPatch", [(0, "#fff6d0aa"), (1, "#fff6d000")], "50%", "50%", "50%"),
    lg("gBox", [(0, "#ffe98f"), (.55, "#ffc51c"), (1, "#e09400")]),
    lg("gWall", [(0, "#fff6e4"), (.7, "#ffeccf"), (1, "#f8ddb8")]),
    lg("gWin", [(0, "#a9cdee"), (.6, "#d6e8f8"), (1, "#f3f7ff")]),
    lg("gFloor", [(0, "#f0c08c"), (1, "#dca06a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gCurt", [(0, "#ffffff"), (1, "#e3dcff")]),
    lg("gCup", [(0, "#7fd6c8"), (1, "#3fa79b")]),
])

# ---- layout (screen coords, no world zoom)
GX, GY, GS = 410, 1792, .78
BUN = (880, 1652); BS = .55                    # Bunny on her pink pouf
MI = (148, 1006); MS = .62                     # Mithu on the toy cupboard, facing right
HAT_W = (MI[0] + 6 * MS, MI[1] - 300 * MS)
BOXX, BOXY = 150, 1820                         # toy box (base centre)
# toy start (messy) positions: (x, y, rot, scale)
P0 = {"tR": (566, 1846, -12, .8), "tB": (626, 1872, 8, .78), "tY": (246, 1872, 14, .8),
      "tTop": (322, 1850, 28, .62), "tCar": (500, 1806, 0, .74), "tTed": (692, 1786, 0, .9), "tBall": (692, 1832, 0, .9)}
CAR_ZIP = (772, 1866, 0, .74)
IN_BOX = {"tR": (112, 1750, 6, .72), "tB": (190, 1748, -8, .72), "tY": (150, 1760, 4, .72), "tTop": (150, 1752, 0, .5)}
SHELF = {"tCar": (196, 1430, 0, .62), "tTed": (106, 1404, 0, .6)}
TIP = (636, 1330, 0, .9)                       # teddy held at Golu's trunk tip
BALL_B = (764, 1856, 0, .85)
PAWS = (872, 1612, 0, .62)                   # ball in front of Bunny's pouf
HAT_P = (*HAT_W, -8, 1.0 * MS)
def gp(x, y): return (GX + GS * x, GY + GS * y)

WORDS = [
    ("wUh", "अरे-अरे!", "Uh-oh!", "#e65100", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wBall", "गेंद कहाँ?", "Where's my ball?", "#d81b60", "#1565c0"),
    ("wTidy", "खिलौने समेटो!", "Tidy up toys!", "#6a1fc2", "#1565c0"),
    ("wBox", "डिब्बा", "Box", "#c77700", "#1565c0"),
    ("wCup", "अलमारी", "Cupboard", "#00796b", "#1565c0"),
    ("wWell", "शाबाश!", "Well done!", "#e65100", "#1565c0"),
    ("wFound", "मिल गई!", "Found it!", "#d81b60", "#1565c0"),
    ("wClean", "साफ़!", "Clean!", "#2e7d32", "#1565c0"),
    ("wLesson", "खेलो, फिर समेटो!", "Play, then tidy up!", "#6a1fc2", "#1565c0"),
    ("wYou", "तुम्हारे खिलौने कहाँ?", "Where do your toys live?", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
PILLS = [("pBox", "डिब्बा", "Box", "#b87800"), ("pCup", "अलमारी", "Cupboard", "#00897b"), ("pClean", "साफ़", "Clean", "#2e9d3a")]
def overlays():
    w = '<div class="badge">अच्छी आदतें #2 · Good Habits</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    w += '<div class="word" id="hdr" style="top:392px;padding-top:18px"><div class="hi" style="color:#d81b60;font-size:70px">चलो फिर से!</div><div class="en" style="font-size:46px;color:#1565c0">Let\'s do it again!</div></div>'
    w += '<div id="pills">' + "".join(f'<div class="pill" id="{i}"><span class="dot" style="background:{c}"></span><div><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div></div>' for i, hi, en, c in PILLS) + '</div>'
    w += '<div id="zoomw">ज़ूम!</div>'
    return w

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def pulse(i, t): tl(f'tl.fromTo("#{i} .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def swap(a, b, t0, t1=None):
    tl(f'tl.set("{a}",{{opacity:0}},{f(t0)}); tl.set("{b}",{{opacity:1}},{f(t0)});')
    if t1 is not None: tl(f'tl.set("{a}",{{opacity:1}},{f(t1)}); tl.set("{b}",{{opacity:0}},{f(t1)});')
def happy(t0, t1): swap("#g-eyes", "#g-happy", t0, t1)
def bhappy(t0, t1): swap("#b-eyes", "#b-happy", t0, t1)
def lhappy(t0, t1): swap("#l-eyes", "#l-happy", t0, t1)
def mhappy(t0, t1): swap("#mo-eyes", "#mo-happy", t0, t1)
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def llook(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.25,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def alllook(t, g=(0, -30), b=(-14, -12), l=(16, -10), m=(14, -8)):
    look(*g[:1], t, g[1]); blook(b[0], t + .05, b[1]); llook(l[0], t + .1, l[1]); mlook(m[0], t + .08, m[1])
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def garm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#g-armL", "-138 -170") if side == "L" else ("#g-armR", "138 -170")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_squash(t, amt=.1): tl(f'tl.fromTo("#rgolu",{{scaleX:1,scaleY:1}},{{scaleX:{1+amt},scaleY:{1-amt},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def cam(t, s, x=0, y=0, d=.45, ease="power2.inOut"):
    x = max(min(x, 0), round(1080 * (1 - s))); y = max(min(y, 0), round(1920 * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x},y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def cam_on(t, s, sx, sy, tx, ty, d=.45): cam(t, s, round(tx - sx * s), round(ty - sy * s), d)
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def l_ears(t, a, d=.35):   # Oonie ears: positive a = droop, negative = perk up
    tl(f'tl.to("#l-earL",{{rotation:{-a},svgOrigin:"-96 -8",duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#l-earR",{{rotation:{a},svgOrigin:"96 -8",duration:{d+.06},ease:"power2.out"}},{f(t+.07)});')
def l_earwave(t, n=3):
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:-48,svgOrigin:"96 -8",duration:.2,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def attr_to(sel, t, a, b, d, ease="power2.inOut"):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*a)}"}}}},{{attr:{{transform:"{tfr(*b)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
def sparkle(t, x, y, sid="spk"):
    tl(f'tl.set("#{sid}",{{attr:{{transform:"translate({x},{y})"}}}},{f(t)}); tl.fromTo("#{sid}",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')

def alllook(t, g=(0, -30), b=(-14, -12), l=None, m=(5, 3)):   # Ep36: no Oonie
    look(*g[:1], t, g[1]); blook(b[0], t + .05, b[1]); mlook(m[0], t + .08, m[1])
_mlook = mlook
def mlook(x, t, y=0):   # Ep34 QA rule: Mithu pupil offsets within +-5 px
    _mlook(max(-5, min(5, x)), t, max(-5, min(5, y)))

# ---- toys: every toy is <g id=tX transform=...> moved ONLY by attr-transform tweens (state tracked here)
POS = dict(P0)
def tmove(tid, t, p, d, ease="power2.inOut", lift=None):
    if lift is None: attr_to(f"#{tid}", t, POS[tid], p, d, ease)
    else:
        a = POS[tid]; mid = ((a[0] + p[0]) / 2, min(a[1], p[1]) - lift, (a[2] + p[2]) / 2, (a[3] + p[3]) / 2)
        attr_to(f"#{tid}", t, a, mid, d / 2, "power2.out"); attr_to(f"#{tid}", t + d / 2, mid, p, d / 2, "power2.in")
    POS[tid] = p
def box_bump(t):
    tl(f'tl.fromTo("#boxs",{{attr:{{transform:"translate({BOXX},{BOXY}) scale(1,1)"}}}},{{attr:{{transform:"translate({BOXX},{BOXY}) scale(1.06,.9)"}},duration:.08,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_wobble(t, n=6, a=6):
    tl(f'tl.fromTo("#rgolu",{{rotation:{-a}}},{{rotation:{a},svgOrigin:"0 0",duration:.13,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.15}},{f(t+.13*n)});')
def b_ears(t, a, d=.3):
    tl(f'tl.to("#b-earL",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#b-earR",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#spk, #spk2, #streak, #zoomw",{opacity:0});')
    tl('gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#cam",{transformOrigin:"0px 0px"}); gsap.set("#gwrap .pup",{x:-4,y:14}); gsap.set(".mpup",{x:5,y:3}); gsap.set(".bpup",{x:-14,y:6});')
    # frame-1 pose: tiptoe, arms out, trunk up a little
    tl('gsap.set("#g-armL",{rotation:70,svgOrigin:"-138 -170"}); gsap.set("#g-armR",{rotation:-70,svgOrigin:"138 -170"}); gsap.set("#g-trunk",{rotation:-40,svgOrigin:"0 -352"}); gsap.set("#g-ear",{rotation:-14}); gsap.set("#g-ear2",{rotation:14});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:7,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#sunface",{{rotation:6,svgOrigin:"1000 830",duration:1.5,yoyo:true,repeat:{int(DUR/1.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#flags",{{skewX:2,transformOrigin:"50% 0%",duration:1.0,yoyo:true,repeat:{int(DUR/1.0)-1},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3.3)):
        t = 3.4 + k * 3.3
        if t > DUR - 1.5: break
        ear_flap(t)
    # ===== HOOK: foot on the car -> car zips right, Golu wobbles; the top flips up onto Mithu
    tl('tl.set("#wUh",{opacity:1,scale:.9},0); tl.to("#wUh",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tmove("tCar", .08, CAR_ZIP, .45, "power3.out")
    g_wobble(.1, 6, 6); ears(.1, 18, .2)
    look(14, .15, 16); blook(-30, .2, 8)
    tmove("tTop", T["top"], HAT_P, T["hat"] - T["top"], lift=260)
    tl(f'tl.fromTo("#tTopz",{{rotation:0}},{{rotation:720,svgOrigin:"0 0",duration:{T["hat"]-T["top"]},ease:"power1.out",immediateRender:false}},{f(T["top"])});')
    tl(f'tl.set("#tTop",{{opacity:0}},{f(T["hat"])}); tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    mlook(0, T["top"], -5); look(-20, T["top"] + .1, -30); blook(-30, T["top"] + .1, -12)
    word_out("wUh", CUE["m1"] - .1)
    garm("L", 0, END("h1") + .1, .35, "power2.inOut"); garm("R", 0, END("h1") + .15, .35, "power2.inOut")
    trunk(-30, END("h1"), .3, "power2.inOut"); ears(END("h1"), 0, .4)
    card("wHat", CUE["m1"], END("m1") + .2); mithu_talk(CUE["m1"], D["m1"])
    tl(f'tl.fromTo("#mlean",{{scaleX:1}},{{scaleX:1.08,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["m1"])});')
    happy(CUE["m1"] + .3, END("m1"))
    # Bunny: where's my ball? (ears droop, looks around)
    card("wBall", CUE["b1"], END("b1") + .4)
    b_ears(CUE["b1"] - .1, 22, .35); blook(-26, CUE["b1"], 10); blook(10, CUE["b1"] + .6, 12); blook(-20, END("b1"), 8)
    look(24, CUE["b1"], 0)
    # Golu: let's tidy up! (looks at the mess, hop, arms up)
    card("wTidy", CUE["g1"], END("k1") + .3)
    look(-20, CUE["g1"], 18); look(20, CUE["g1"] + .5, 18)
    g_hop(CUE["g1"] + .7, 30); garm("L", 110, CUE["g1"] + .65); garm("R", -110, CUE["g1"] + .7)
    garm("L", 0, END("g1") + .2, .3, "power2.inOut"); garm("R", 0, END("g1") + .26, .3, "power2.inOut")
    pulse("wTidy", CUE["k1"]); b_ears(CUE["k1"], 0, .3); bhappy(CUE["k1"], END("k1") + .2)
    # blocks hop into the box (trunk dips each time)
    card("wBox", CUE["g2"], END("m2") + .2)
    tl(f'tl.to("#rgolu",{{rotation:-5,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(CUE["g2"])});')
    look(-28, CUE["g2"], 20); blook(-30, CUE["g2"], 10)
    for k, tid in enumerate(("tR", "tY", "tB")):
        tb = T["blk"] + k * .45
        trunk(10, tb - .12, .14, "power2.out"); trunk(-34, tb + .05, .2)
        tmove(tid, tb, IN_BOX[tid], .42, lift=200); box_bump(tb + .42)
        sparkle(tb + .42, BOXX, 1660, "spk" if k % 2 == 0 else "spk2")
    tl(f'tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["blk"]+1.4)});')
    trunk(-30, T["blk"] + 1.4, .3, "power2.inOut")
    mithu_talk(CUE["m2"], D["m2"]); pulse("wBox", CUE["m2"]); mlook(0, CUE["m2"], 5)
    # Bunny: may I? paw up, WAITS for the nod
    b2 = CUE["b2"]
    barm("R", -150, b2 - .15, .22); blook(-24, b2, 0); look(26, b2, 4)
    nd = T["nod"]
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:5,svgOrigin:"0 -240",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(nd)});')
    happy(nd, nd + .5); bhappy(nd + .2, nd + .7)
    # ZOOM: Bunny off right with the car, streak along the back wall, car pops on the cubby shelf, Bunny back
    zm = T["zoom"]
    barm("R", 0, zm - .05, .1)
    tl(f'tl.to("#rbunny",{{x:900,duration:.16,ease:"power3.in"}},{f(zm)});')
    tmove("tCar", zm + .05, (1180, 1890, 0, .74), .14, "power3.in")
    tl(f'tl.set("#zoomw",{{opacity:1}},{f(zm+.1)}); tl.fromTo("#zoomw",{{scale:.4}},{{scale:1,duration:.25,ease:"back.out(2)",immediateRender:false}},{f(zm+.1)}); tl.to("#zoomw",{{opacity:0,duration:.2}},{f(zm+.95)});')
    tl(f'tl.fromTo("#streak",{{opacity:1,x:500}},{{opacity:1,x:-620,duration:.4,ease:"none",immediateRender:false}},{f(zm+.2)}); tl.to("#streak",{{opacity:0,duration:.1}},{f(zm+.6)});')
    tl(f'tl.set("#tCar",{{attr:{{transform:"{tfr(*SHELF["tCar"])}"}}}},{f(zm+.55)});'); POS["tCar"] = SHELF["tCar"]
    tl(f'tl.fromTo("#tCarz",{{attr:{{transform:"scale(0.3)"}}}},{{attr:{{transform:"scale(1)"}},duration:.35,ease:"back.out(2.5)",immediateRender:false}},{f(zm+.55)});')
    sparkle(zm + .6, 196, 1420, "spk")
    tl(f'tl.fromTo("#rbunny",{{x:900}},{{x:0,duration:.22,ease:"power3.out",immediateRender:false}},{f(zm+.7)});')
    tl(f'tl.fromTo("#rbunny",{{scaleX:1,scaleY:1}},{{scaleX:1.12,scaleY:.88,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zm+.92)});')
    alllook(zm + .2, (-30, -10), (0, 0), (0, 0), (5, 5)); look(-30, zm + .55, -6)
    card("wCup", CUE["b3"], T["well"] - .05)
    card("wWell", T["well"], T["wellend"] + .15, False)
    mithu_talk(CUE["m3"], D["m3"]); mlook(3, CUE["m3"], 5)
    tl(f'tl.to("#g-trunk",{{rotation:-46,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(T["well"])}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(T["well"]+.85)});')
    look(26, T["well"], 4); happy(T["well"], T["well"] + .8); bhappy(T["well"] + .1, T["well"] + 1.0)
    # teddy: trunk LIFTS it, carries it over and PLACES it in the cubby -> the BALL is revealed
    lf = T["lift"]
    look(30, CUE["g4"] - .1, 24); trunk(10, lf - .1, .25, "power2.out")
    tmove("tTed", lf, TIP, .4, "power2.out")
    trunk(-44, lf + .3, .4, "power2.inOut")
    tmove("tTed", lf + .45, SHELF["tTed"], .75, lift=60)
    trunk(-30, lf + 1.2, .3, "power2.inOut")
    tl(f'tl.fromTo("#tTedz",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.08,.92)"}},duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(lf+1.2)});')
    look(-24, lf + .5, -14); look(10, T["ball"] + .9, 20)
    # Bunny finds the ball
    sparkle(T["ball"] + .1, 692, 1838, "spk2")
    card("wFound", CUE["b4"], END("b4") + .3)
    bhappy(CUE["b4"], END("m4")); b_hop(CUE["b4"], 40)
    tmove("tBall", CUE["b4"] + .2, (872, 1612, 0, .62), .5, lift=200)
    tl(f'tl.set("#tBall",{{opacity:0}},{f(CUE["b4"]+.7)}); tl.set("#tBallB",{{opacity:1}},{f(CUE["b4"]+.7)});')
    blook(-20, CUE["b4"] - .3, 14); look(30, CUE["b4"], 14)
    # Mithu tidies his own hat: bows, the top drops into the box
    dp = T["drop"]
    mithu_talk(CUE["m4"], D["m4"])
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:24,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(dp-.1)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(dp+.15)}); tl.set("#tTop",{{opacity:1}},{f(dp+.15)});')
    POS["tTop"] = HAT_P
    tmove("tTop", dp + .15, (60, 800, -30, .62 * .8), .14, "power2.out"); tmove("tTop", dp + .29, (70, 1300, 0, .5), .2, "power2.in")
    tmove("tTop", dp + .49, IN_BOX["tTop"], .12, "power2.in")
    tl(f'tl.to("#tTop",{{opacity:0,duration:.06}},{f(dp+.58)});')
    box_bump(dp + .6); sparkle(dp + .62, BOXX, 1660, "spk")
    mlook(-2, dp, 5); look(-24, dp, -10)
    # सब साफ़! sparkle sweep across the rug
    sw = T["sweep"]
    card("wClean", CUE["g5"], END("m5") + .2)
    garm("L", 100, CUE["g5"], .25); garm("R", -100, CUE["g5"] + .06, .25)
    garm("L", 0, END("g5") + .1, .3, "power2.inOut"); garm("R", 0, END("g5") + .16, .3, "power2.inOut")
    happy(CUE["g5"] + .2, END("g5"))
    for k, x in enumerate(range(160, 900, 120)):
        sparkle(sw + k * .1, x, 1840 + (k % 2) * 30, f"sw{k}")
    mithu_talk(CUE["m5"], D["m5"]); pulse("wClean", CUE["m5"])
    # lesson
    card("wLesson", CUE["g6"], END("k4") + .3)
    trunk(-44, CUE["g6"], .25); trunk(-30, END("g6") + .2, .3, "power2.inOut")
    happy(CUE["g6"] + .1, END("k4")); bhappy(CUE["k4"], END("k4") + .2); pulse("wLesson", CUE["k4"])
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g6"])});')
    look(0, CUE["g6"], 0)
    # recap pills
    r1, dr = CUE["r1"], D["r1"]
    word_in("hdr", r1 - .1, False); word_out("hdr", END("r2") + .15)
    for k, (pid, *_r) in enumerate(PILLS):
        tl(f'tl.fromTo("#{pid}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(r1 + .35 + k * (dr - .35) / 3)});')
    r2, dr2 = CUE["r2"], D["r2"]
    for k, (pid, *_r) in enumerate(PILLS):
        tl(f'tl.fromTo("#{pid} .pen",{{scale:1}},{{scale:1.18,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(r2 + .4 + k * (dr2 - .4) / 3)});')
    tl(f'tl.to(".pill",{{opacity:0,scale:.6,duration:.2,ease:"power2.in"}},{f(END("r2")+.15)});')
    bhappy(r2, END("r2")); happy(r1, END("r2"))
    barm("L", 120, r2, .18); barm("R", -120, r2 + .06, .18); barm("L", 0, END("r2"), .3, "power2.inOut"); barm("R", 0, END("r2") + .06, .3, "power2.inOut")
    random.seed(36)
    for k in range(26):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .8); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.0,ease:"power1.in",immediateRender:false}},{f(r2+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(r2+dly+2.0)});')
    # ask the child (pause with small idle motion)
    yo = T["you"]
    card("wYou", yo, T["bye"] - .05)
    look(0, yo, 4); blook(-20, yo, 0); mlook(5, yo, 4)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["bye"]-.2)});')
    tl(f'tl.fromTo("#m-head",{{rotation:0}},{{rotation:-12,svgOrigin:"18 -140",duration:.3,yoyo:true,repeat:1,immediateRender:false}},{f(T["pause"]+.1)});')
    b_ears(T["pause"] + .2, 10, .2); b_ears(T["pause"] + .5, 0, .2)
    # bye + Bunny's ball bounce -> bonk the box -> magic reset (loop to frame 1)
    by = CUE["e2"]
    word_in("wBye", by); word_out("wBye", T["reset"] - .05)
    happy(by + .05, END("e2"))
    tl(f'tl.to("#g-trunk",{{rotation:-46,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    bhappy(CUE["e3"], END("e3")); mithu_talk(CUE["e3"], min(D["e3"], 1.0))
    bo = T["bounce"]
    tl(f'tl.fromTo("#tBallBy",{{y:0}},{{y:-60,duration:.17,yoyo:true,repeat:3,ease:"power2.out",immediateRender:false}},{f(bo)});')
    b_hop(bo, 18, .17); alllook(bo, (20, 10), (0, -12), (0, 0), (5, 5))
    rs = T["reset"]
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.03,duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(rs-.05)});')
    tl(f'tl.set("#tBallB",{{opacity:0}},{f(rs)});')
    for tid in ("tR", "tY", "tB", "tTop", "tCar", "tTed", "tBall"):
        tl(f'tl.set("#{tid}",{{opacity:1}},{f(rs)});')
        tmove(tid, rs, P0[tid], .45, "back.out(1.6)")
    for k, x in enumerate((246, 566, 626, 322, 500, 692)):
        sparkle(rs - .1 + k * .02, x, 1830, f"sw{k}")
    tl(f'tl.to("#rgolu",{{rotation:-6,svgOrigin:"0 0",duration:.3}},{f(rs)});')
    garm("L", 70, rs, .3); garm("R", -70, rs + .05, .3); trunk(-40, rs, .3); ears(rs, 14, .3)
    look(-4, rs, 14); blook(-14, rs, 6); mlook(5, rs, 3)
    tl(f'tl.fromTo("#wUh",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.3:.2f});')
    # blinks (offset, never in unison)
    t = 2.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.5)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if v == prev: continue
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = v
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    bk = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]
    lipsync(bk, "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

# ---------------- set: Golu's PLAYROOM on a sunny WINTER MORNING ----------------
def room():
    planks = "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#c88a52" opacity=".4"/>' for y in range(1560, 1920, 70))
    seams = "".join(f'<rect x="{(i*263 + (y//70)*131) % 1080}" y="{y}" width="4" height="70" fill="#c88a52" opacity=".35"/>' for y in range(1500, 1920, 70) for i in range(4))
    sun = ('<g id="sunface"><circle cx="1000" cy="830" r="44" fill="url(#gSun)"/>'
           '<circle cx="987" cy="824" r="4.5" fill="#7a4a1a"/><circle cx="1013" cy="824" r="4.5" fill="#7a4a1a"/>'
           '<path d="M986,840 q14,12 28,0" stroke="#7a4a1a" stroke-width="4" fill="none" stroke-linecap="round"/>'
           '<circle cx="978" cy="836" r="6" fill="#ffb0a0" opacity=".7"/><circle cx="1022" cy="836" r="6" fill="#ffb0a0" opacity=".7"/></g>')
    clouds = '<g fill="#ffffff" opacity=".9"><ellipse cx="950" cy="960" rx="44" ry="16"/><ellipse cx="975" cy="948" rx="26" ry="16"/></g>'
    win = ('<g><rect x="896" y="748" width="184" height="330" rx="24" fill="url(#gWood)"/><rect x="912" y="764" width="168" height="298" rx="14" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)">{sun}{clouds}</g>'
           '<path d="M890,740 Q930,850 912,1080 L884,1080 Z" fill="url(#gCurt)"/><rect x="880" y="730" width="200" height="20" rx="10" fill="#7b5cd6"/></g>')
    patch = '<ellipse cx="760" cy="1700" rx="300" ry="90" fill="url(#gSunPatch)" style="mix-blend-mode:screen"/>'
    flags = "".join(f'<path d="M{x},596 l30,0 l-15,40z" fill="{c}"/>' for x, c in zip(range(250, 860, 56), ["#ff5a4e", "#ffc51c", "#4a8fe0", "#47c46a", "#ff8fb3", "#ff8a3d"] * 2))
    bunting = f'<g id="flags"><path d="M232,590 Q550,620 868,590" stroke="#a8693a" stroke-width="4" fill="none"/>{flags}</g>'
    lamp = ('<g transform="translate(560,770)">'
            '<rect x="-7" y="-60" width="14" height="40" fill="#a8693a"/><path d="M-50,30 L50,30 L30,-26 L-30,-26Z" fill="#ffe7a8"/>'
            '<ellipse cx="0" cy="34" rx="30" ry="9" fill="#f6e7c4"/></g>')
    cupboard = ('<g><rect x="30" y="1010" width="236" height="500" rx="22" fill="url(#gCup)"/><rect x="30" y="1000" width="236" height="26" rx="12" fill="#2f8a80"/>'
                '<rect x="52" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/><rect x="154" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/>'
                '<circle cx="128" cy="1146" r="8" fill="#ffd23f"/><circle cx="168" cy="1146" r="8" fill="#ffd23f"/>'
                '<rect x="52" y="1262" width="192" height="200" rx="14" fill="#2a7a70"/><rect x="60" y="1270" width="176" height="20" rx="8" fill="#226b62"/>'
                '<rect x="46" y="1452" width="204" height="18" rx="8" fill="#f3e2c0"/>'
                '<rect x="44" y="1030" width="20" height="440" rx="10" fill="#ffffff" opacity=".18"/></g>')
    rug = ('<g><ellipse cx="520" cy="1830" rx="520" ry="86" fill="#3fa79b"/><ellipse cx="520" cy="1826" rx="490" ry="74" fill="#5fc4b8"/>'
           '<ellipse cx="520" cy="1826" rx="400" ry="56" fill="none" stroke="#9fe3da" stroke-width="8" stroke-dasharray="20 14"/></g>')
    walls = (f'<rect width="1080" height="1500" fill="url(#gWall)"/>'
             '<g opacity=".16">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ff9f6b"/>' for x in range(40, 1080, 110) for y in range(120, 1480, 110)) + '</g>'
             f'{win}{lamp}{bunting}'
             '<rect x="0" y="1488" width="1080" height="22" fill="#f3c9a0"/>'
             f'<rect x="0" y="1508" width="1080" height="412" fill="url(#gFloor)"/>{planks}{seams}{rug}{patch}')
    return walls, cupboard
def box_back():
    return (f'<g><ellipse cx="{BOXX}" cy="{BOXY+6}" rx="128" ry="16" fill="#3a2e4a" opacity=".2"/>'
            f'<rect x="{BOXX-108}" y="{BOXY-176}" width="216" height="40" rx="12" fill="#b87800"/></g>')
def box_front():
    star = "M0,-30 L9,-10 L30,-9 L14,5 L19,27 L0,15 L-19,27 L-14,5 L-30,-9 L-9,-10Z"
    return (f'<g id="boxs" transform="translate({BOXX},{BOXY}) scale(1,1)"><g filter="url(#f3d)">'
            '<rect x="-112" y="-152" width="224" height="152" rx="20" fill="url(#gBox)"/>'
            '<rect x="-118" y="-166" width="236" height="26" rx="12" fill="#fff1c0"/>'
            '<rect x="-96" y="-130" width="60" height="12" rx="6" fill="#ffffff" opacity=".45"/>'
            f'<path d="{star}" fill="#ff7fb0" transform="translate(0,-70) scale(1.3)"/>'
            '<rect x="-122" y="-110" width="16" height="40" rx="8" fill="#e09400"/><rect x="106" y="-110" width="16" height="40" rx="8" fill="#e09400"/></g></g>')
def pouf():
    return (f'<g transform="translate({BUN[0]},{BUN[1]})"><ellipse cx="0" cy="118" rx="120" ry="18" fill="#3a2e4a" opacity=".2"/>'
            '<rect x="-108" y="0" width="216" height="112" rx="44" fill="url(#gPouf)"/><ellipse cx="0" cy="6" rx="108" ry="30" fill="#ffc4dc"/>'
            '<ellipse cx="-40" cy="0" rx="40" ry="10" fill="#ffffff" opacity=".45"/><path d="M-80,60 Q0,80 80,60" stroke="#ffd6e6" stroke-width="8" fill="none" opacity=".6"/></g>')
def toy(tid, inner, f3d=True):
    p = P0[tid]
    body = f'<g filter="url(#f3d)">{inner}</g>' if f3d else inner
    return f'<g id="{tid}" transform="{tfr(*p)}"><g id="{tid}z" transform="scale(1)">{body}</g></g>'

def html():
    build()
    walls, cupboard = room()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(26))
    def spk(i): return (f'<g id="{i}" transform="translate(0,0)" opacity="0">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({60*math.cos(a):.0f},{60*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    golu = (f'<g transform="translate({GX},{GY})"><ellipse cx="0" cy="8" rx="{150*GS*1.4:.0f}" ry="22" fill="#3a2e4a" opacity=".2"/></g>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>')
    bunny = f'{pouf()}<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    blocks = (toy("tR", block_svg("#ff6a5e", "#d8403a", "star")) + toy("tB", block_svg("#5aa2f0", "#2f6fc0", "dot")) +
              toy("tY", block_svg("#ffd84a", "#e0a800", "heart")))
    top = toy("tTop", f'<g id="tTopr">{top_svg(1.0)}</g>', False).replace('<g id="tTopz" transform="scale(1)">', '<g id="tTopz">')
    car = toy("tCar", car_svg(1.0))
    ball = toy("tBall", ball_svg(1.0), False).replace('<g id="tBallz" transform="scale(1)">', '<g id="tBallz">')
    ted = toy("tTed", teddy_svg())
    ballB = f'<g id="tBallB" opacity="0" transform="{tfr(*PAWS)}"><g id="tBallBy">{ball_svg(1.0)}</g></g>'
    streak = ('<g id="streak">' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="#ffffff" opacity=".9"/>'
              for x, y, w in ((520, 1150, 260), (600, 1180, 320), (560, 1210, 220), (640, 1240, 180))) + '</g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipWin"><rect x="912" y="764" width="168" height="298" rx="14"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#dca06a"/>
<g id="shiftall">
{walls}
{cupboard}
{streak}
{mithu}
{box_back()}
{blocks}{car}
{golu}
{ball}{ted}
{box_front()}
{bunny}
{ballB}
{top}
{spk("spk")}{spk("spk2")}{"".join(spk(f"sw{k}") for k in range(7))}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#fff6e4}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 55%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:780px;top:410px;padding:4px 0 12px;text-align:center;line-height:1.08;white-space:nowrap;background:rgba(255,246,232,.88);border-radius:48px}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:66px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.badge{position:absolute;top:296px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#pills{position:absolute;top:580px;left:30px;width:900px;display:flex;justify-content:center;gap:14px}
.pill{display:flex;align-items:center;gap:10px;padding:12px 18px 12px 14px;border-radius:44px;background:rgba(255,255,255,.95);box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .dot{width:30px;height:30px;border-radius:50%;flex:none}
.pill .phi{font-size:60px;font-weight:800;line-height:1.05}
.pill .pen{font-size:40px;font-weight:800;color:#1565c0;line-height:1.05}
#zoomw{position:absolute;left:560px;top:1060px;font-size:84px;font-weight:800;color:#ff5a8a;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.25)}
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
