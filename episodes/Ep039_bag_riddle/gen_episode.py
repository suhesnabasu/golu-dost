"""Golu & Dost Ep 39 — गोलू की पहेली #8: थैले में क्या है? | What's in the Bag? (touch riddle; Ep25 kitchen at winter evening, no clock)
usage: python3 gen_episode.py <project dir>  (built by build39.py from src_Ep025 + src_Ep036 props)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/golu_pipeline")
import props22 as P
import oonie as O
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
assert FLAP in GOLU   # signature YELLOW bow-knot left of the collar (Ep21 fix, reads on a phone)
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
# Mithu's 18th hat: the lacy PAPER DOILY from under the biscuits
def doily(s=1.0, flat=.42):
    holes = "".join(f'<circle cx="{34*math.cos(a):.1f}" cy="{34*math.sin(a):.1f}" r="5" fill="#e8d8ef"/>' for a in [k * math.pi / 6 for k in range(12)])
    scal = "".join(f'<circle cx="{52*math.cos(a):.1f}" cy="{52*math.sin(a):.1f}" r="11" fill="#ffffff"/>' for a in [k * math.pi / 8 for k in range(16)])
    return (f'<g transform="scale({s},{s*flat:.3f})">{scal}<circle r="52" fill="#ffffff"/><circle r="40" fill="#fff7fb"/>{holes}'
            '<circle r="18" fill="none" stroke="#f2c6da" stroke-width="4" stroke-dasharray="5 5"/><ellipse cx="-16" cy="-22" rx="18" ry="8" fill="#ffffff"/></g>')
MITHU = open(f"{HERE}/mithu_src.txt").read()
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
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-226) rotate(-4)">{wig_svg(1.25)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')
# Chunmun: shy paws over the eyes, stronger blush, a biscuit in his paw
MOUSE = P.mouse()
SHY = ('<g id="mo-shy" opacity="0"><ellipse cx="-17" cy="-94" rx="15" ry="13" fill="url(#gMouse)"/><ellipse cx="17" cy="-94" rx="15" ry="13" fill="url(#gMouse)"/>'
       '<ellipse cx="-17" cy="-92" rx="7" ry="5" fill="#ffb3c1"/><ellipse cx="17" cy="-92" rx="7" ry="5" fill="#ffb3c1"/></g>'
       '<g id="mo-blush" opacity="0"><ellipse cx="-28" cy="-76" rx="12" ry="7" fill="#ff7f9a"/><ellipse cx="28" cy="-76" rx="12" ry="7" fill="#ff7f9a"/></g>')
k = MOUSE.index('<g id="mo-happy"'); MOUSE = MOUSE[:k] + SHY + MOUSE[k:]
BISC_M = '<g id="mo-bisc" opacity="0"><circle cx="-44" cy="-50" r="16" fill="url(#gBisc)"/><circle cx="-48" cy="-54" r="2.5" fill="#b0702a"/><circle cx="-40" cy="-46" r="2.5" fill="#b0702a"/><path d="M-30,-58 a6,6 0 0 1 0,12" fill="#fff7e8"/></g>'
k = MOUSE.index('<g id="mo-head">'); MOUSE = MOUSE[:k] + BISC_M + MOUSE[k:]

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + P.DEFS + O.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gMoon", [(0, "#fffbe6"), (.7, "#fff0b0"), (1, "#f2d77a")], "40%", "35%", "70%"),
    rg("gLamp", [(0, "#fff4c8"), (.45, "#ffe08a66"), (1, "#ffe08a00")], "50%", "50%", "50%"),
    rg("gPool", [(0, "#ffe7a8"), (.6, "#ffd98a55"), (1, "#ffd98a00")], "50%", "50%", "50%"),
    rg("gCool", [(0, "#8a86d0"), (1, "#8a86d000")], "50%", "50%", "50%"),
    rg("gPlate", [(0, "#ffffff"), (.7, "#eef4ff"), (1, "#c9d6ee")], "45%", "35%", "70%"),
    rg("gBisc", [(0, "#ffe7b0"), (.6, "#f2c26a"), (1, "#c98a3a")], "40%", "35%", "70%"),
    rg("gShade", [(0, "#ffd36a"), (.6, "#ff9a3c"), (1, "#e0702a")], "40%", "30%", "75%"),
    rg("gBall", [(0, "#ff9a8a"), (.55, "#ff5a4e"), (1, "#c8231c")], "38%", "30%", "75%"),
    rg("gTed", [(0, "#f2c58e"), (.55, "#c98a4e"), (1, "#8f5a2c")], "38%", "30%", "75%"),
    rg("gTedIn", [(0, "#ffe6c8"), (1, "#f0c08c")], "45%", "40%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gWig", [(0, "#f9dfa6"), (.6, "#e0ad62"), (1, "#c08442")], "40%", "30%", "75%"),
    rg("gCoco", [(0, "#e6b97e"), (.55, "#ad7540"), (1, "#774820")], "38%", "30%", "75%"),
    rg("gBag", [(0, "#d6b4ff"), (.5, "#9a68ea"), (1, "#6236b4")], "36%", "24%", "85%"),
    rg("gStool", [(0, "#ff9fc4"), (.6, "#ff6fa5"), (1, "#d8437c")], "40%", "30%", "75%"),
    lg("gWall", [(0, "#fbe9cc"), (.7, "#f9e6c8"), (1, "#f2d6ae")]),
    lg("gWin", [(0, "#2d3f8e"), (.55, "#5b6fb8"), (1, "#f2a89a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gCounter", [(0, "#4fc0b4"), (1, "#2fb5a8")]),
    rg("gJar", [(0, "#ffffff"), (.5, "#d8f1ff"), (1, "#9fcde8")], "35%", "30%", "75%"),
    rg("gChow", [(0, "#e8b27a"), (.6, "#c47f45"), (1, "#8f5528")], "40%", "30%", "75%"),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fmist" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>',
])

# ---- layout (scene coords; world zoom 1.1)
GX, GY, GS = 374, 1846, .76
OX, OY, OS = 140, 1850, .42
BUN = (852, 1804); BS = .56
MI = (250, 1240); MS = .7
P.clock(830, 1720); G = P.G                    # only for helper compatibility (clock not drawn)
BX, BY = 634, 1874                             # the mystery bag: base centre
HOLE = (BX, BY - 144); MS_C = MS_G = 1.1; INHOLE = 184; EARS = 70
SPOT = {"oT": (628, 1330, 0, .84), "oB": (768, 1358, 0, 1.38), "oC": (886, 1346, 0, 1.0)}   # on the counter
INBAG = (BX, 1806, 0, .55)
def gp(x, y): return (GX + GS * x, GY + GS * y)
HAT_W = (MI[0] + 14 * MS, MI[1] - 226 * MS)
TUFT_P = (SPOT["oC"][0], SPOT["oC"][1] - 54)
ic_soft = '<svg viewBox="-50 -50 100 100"><g fill="#ffb7d2"><circle cx="-20" cy="6" r="22"/><circle cx="20" cy="6" r="22"/><circle cx="0" cy="-14" r="24"/><circle cx="0" cy="16" r="22"/></g><g fill="#fff" opacity=".7"><circle cx="-10" cy="-18" r="9"/><circle cx="-24" cy="0" r="6"/></g></svg>'
ic_smooth = '<svg viewBox="-50 -50 100 100"><circle r="40" fill="#3fb4ff"/><path d="M-26,-8 Q-20,-28 2,-30" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="16" cy="-26" r="5" fill="#fff"/></svg>'
ic_rough = '<svg viewBox="-50 -50 100 100"><path d="M0,-44 L10,-30 L26,-36 L28,-19 L44,-12 L34,2 L42,18 L26,22 L22,38 L6,32 L-8,44 L-16,30 L-34,32 L-32,14 L-45,2 L-33,-10 L-36,-27 L-19,-28 L-12,-42Z" fill="#a06a36"/><path d="M-16,-8 l8,12 M4,-14 l6,14 M-6,14 l10,8 M18,4 l4,12" stroke="#5a3518" stroke-width="5" stroke-linecap="round"/></svg>'
ic_ears = '<svg viewBox="-50 -50 100 100"><circle cx="-29" cy="-22" r="19" fill="#b9773c"/><circle cx="29" cy="-22" r="19" fill="#b9773c"/><circle cx="-29" cy="-22" r="10" fill="#ffd9b0"/><circle cx="29" cy="-22" r="10" fill="#ffd9b0"/><circle cx="0" cy="10" r="34" fill="#fff6e8" stroke="#b9773c" stroke-width="5" stroke-dasharray="9 7"/><path d="M-9,2 C-9,-12 11,-12 10,3 C9,11 0,11 0,20" stroke="#b9773c" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="0" cy="31" r="4" fill="#b9773c"/></svg>'
ic_bounce = '<svg viewBox="-50 -50 100 100"><path d="M-44,32 Q-30,-38 -12,32 Q4,-14 22,30" stroke="#e8430f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="10" r="15" fill="#8a8fa8"/><path d="M-46,45 H46" stroke="#8a5628" stroke-width="8" stroke-linecap="round"/></svg>'
ic_drop = '<svg viewBox="-50 -50 100 100"><path d="M0,-44 C18,-14 30,2 30,18 A30,30 0 0 1 -30,18 C-30,2 -18,-14 0,-44Z" fill="#35b0f5"/><path d="M-16,16 a16,16 0 0 0 12,16" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
WORDS = [
    ("wHook", "थैले में क्या है?", "What's in the bag?", "#6a1fc2", "#1565c0", ""),
    ("wSoft", "नरम", "Soft", "#d81b60", "#1565c0", ic_soft),
    ("wG1", "तुम बताओ!", "You tell!", "#e65100", "#1565c0", ic_ears),
    ("wTed", "नरम टेडी", "Soft teddy", "#d81b60", "#1565c0", ""),
    ("wSmooth", "चिकना", "Smooth", "#0277bd", "#1565c0", ic_smooth),
    ("wG2", "तुम बताओ!", "You tell!", "#e65100", "#1565c0", ic_bounce),
    ("wBall", "चिकनी गेंद", "Smooth ball", "#0277bd", "#1565c0", ""),
    ("wRough", "खुरदरा", "Rough", "#8a4a12", "#1565c0", ic_rough),
    ("wG3", "तुम बताओ!", "You tell!", "#e65100", "#1565c0", ic_drop),
    ("wCoco", "खुरदरा नारियल", "Rough coconut", "#8a4a12", "#1565c0", ""),
    ("wHair", "मेरे बाल!", "My hair!", "#2e7d32", "#1565c0", ""),
    ("wWho", "कौन है?", "Who is it?", "#6a1fc2", "#1565c0", ""),
    ("wChun", "चुनमुन!", "Chunmun!", "#d81b60", "#1565c0", ""),
    ("wYou", "तुम्हारे घर में नरम क्या है?", "What's soft at your home?", "#d81b60", "#1565c0", ""),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0", ""),
]
def overlays():
    w = '<div class="badge">गोलू की पहेली #8 · Golu\'s Riddles</div>'
    for i, hi, en, hc, ec, ic in WORDS:
        w += f'<div class="word" id="{i}"><div class="pill"><div class="hi" style="color:{hc}">{ic}{hi}</div><div class="en" style="color:{ec}">{en}</div></div></div>'
    w += '<div class="word" id="wRec" style="left:40px;width:880px"><div class="pills">' + "".join(
        f'<div class="p" id="rp{k}">{ic}<div class="ph" style="color:{c}">{h}</div><div class="pe" style="color:#1565c0">{e}</div></div>'
        for k, (ic, h, e, c) in enumerate(((ic_soft, "नरम", "Soft", "#d81b60"), (ic_smooth, "चिकना", "Smooth", "#0277bd"), (ic_rough, "खुरदरा", "Rough", "#8a4a12")))) + '</div></div>'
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
def mo_o(t0, t1): swap("#mo-smile", "#mo-o", t0, t1)
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def llook(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.25,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur, hat=False):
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
Z, ZO = 1.1, (-48, -370)                       # world zoom: screen = Z*scene + ZO
def scr(x, y): return (Z * x + ZO[0], Z * y + ZO[1])
def cam(t, s, x=0, y=0, d=.45, ease="power2.inOut"):
    x = max(min(x, 0), round(1080 * (1 - s))); y = max(min(y, 0), round(1920 * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x},y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def cam_on(t, s, sx, sy, tx, ty, d=.45):
    """scale s so that SCENE point (sx,sy) lands at screen (tx,ty)"""
    sx, sy = scr(sx, sy)
    cam(t, s, round(tx - sx * s), round(ty - sy * s), d)
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def l_ears(t, a, d=.35):   # Oonie ears: positive a = droop
    tl(f'tl.to("#l-earL",{{rotation:{-a},svgOrigin:"-96 -8",duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#l-earR",{{rotation:{a},svgOrigin:"96 -8",duration:{d+.06},ease:"power2.out"}},{f(t+.07)});')
def l_earwave(t, n=3):     # Oonie waves with her right ear
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:-48,svgOrigin:"96 -8",duration:.2,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
# ---- Chunmun moves (outer #mz = attr transform only; inner #mzi = y in/out of the hole, squash, wobble)
MZ = {"p": HOLE, "r": 0, "s": MS_C}
def mz_to(t, p, d, s=None, r=0, ease="power2.inOut"):
    s = MZ["s"] if s is None else s
    tl(f'tl.fromTo("#mz",{{attr:{{transform:"{tfr(*MZ["p"], MZ["r"], MZ["s"])}"}}}},{{attr:{{transform:"{tfr(*p, r, s)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    MZ.update(p=p, r=r, s=s)
def scurry(t, d):
    n = max(1, int(d / .09))
    tl(f'tl.fromTo("#mzw",{{rotation:-7}},{{rotation:7,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:{n},ease:"none",immediateRender:false}},{f(t)}); tl.to("#mzw",{{rotation:0,svgOrigin:"0 0",duration:.08}},{f(t+d+.02)});')
def mz_path(t, pts, total, s=None, r=0, ease="none"):
    segs = [math.dist(a, b) for a, b in zip([MZ["p"]] + pts[:-1], pts)]; L = sum(segs) or 1
    tt = t
    for p, sg in zip(pts, segs):
        d = total * sg / L; mz_to(tt, p, d, s, r, ease); tt += d
    scurry(t, total); return tt
def m_squash(t, a=.18):
    tl(f'tl.fromTo("#mzs",{{scaleX:1,scaleY:1}},{{scaleX:{1+a},scaleY:{1-a},svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def mz_arc(t, p1, d, lift=140, s=None, r1=0):
    p0 = MZ["p"]; s = MZ["s"] if s is None else s
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    mz_to(t, mid, d / 2, (MZ["s"] + s) / 2, r1 / 2, "power2.out"); mz_to(t + d / 2, p1, d / 2, s, r1, "power2.in")
    m_squash(t + d)
def m_wave(t, hold=.8):
    tl(f'tl.to("#mo-armR",{{rotation:-130,svgOrigin:"36 -50",duration:.18,ease:"back.out(2)"}},{f(t)}); tl.to("#mo-armR",{{rotation:-105,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(t+.18)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.25}},{f(t+hold)});')
def pop_up(t, d=.28):   # out of the hole
    tl(f'tl.to("#mzi",{{y:0,duration:{d},ease:"back.out(1.8)"}},{f(t)});'); m_squash(t + d)
def duck(t, d=.22): tl(f'tl.to("#mzi",{{y:{INHOLE},duration:{d},ease:"power3.in"}},{f(t)});')
def shy(t0, t1=None):
    tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-shy",{{opacity:1}},{f(t0)}); tl.set("#mo-armL, #mo-armR",{{opacity:0}},{f(t0)}); tl.to("#mo-blush",{{opacity:1,duration:.2}},{f(t0)});')
    if t1 is not None:
        tl(f'tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-shy",{{opacity:0}},{f(t1)}); tl.set("#mo-armL, #mo-armR",{{opacity:1}},{f(t1)});')
def chime(t):
    cx, fy, R = G["cx"], G["face_y"], G["R"]
    tl(f'tl.set("#chime",{{opacity:1}},{f(t)}); tl.fromTo("#chring",{{attr:{{r:{R+14}}},opacity:1}},{{attr:{{r:{R+150}}},opacity:0,duration:.6,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#chime",{{opacity:0,duration:.35}},{f(t+.3)});')
def sparkle(t, x, y):
    tl(f'tl.set("#spk",{{attr:{{transform:"translate({x},{y})"}}}},{f(t)}); tl.fromTo("#spk",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')


# ---- the long feeling trunk (stroked path morph; same structure as the template trunk)
D0 = "M0,-352 C2,-300 0,-262 26,-240 C48,-222 74,-232 72,-258"
D1 = "M0,-352 C2,-300 50,-236 140,-280 C210,-320 282,-340 316,-268"
D2 = "M0,-352 C2,-300 44,-226 134,-262 C224,-300 330,-320 342,-96"
D3 = "M0,-352 C2,-300 44,-222 130,-256 C214,-296 306,-312 310,-92"
D4 = "M0,-352 C2,-300 44,-230 138,-268 C234,-306 356,-326 370,-100"
H0, H1, H2 = "M-10,-340 C-8,-300 -8,-270 12,-252", "M-10,-340 C-8,-296 34,-250 110,-282", "M-10,-340 C-8,-296 30,-242 104,-264"
def morph(t, a, b_, d, ease="power2.inOut", rep=0):
    r = f',yoyo:true,repeat:{rep}' if rep else ''
    tl(f'tl.fromTo("#ltp",{{attr:{{d:"{a}"}}}},{{attr:{{d:"{b_}"}},duration:{d},ease:"{ease}"{r},immediateRender:false}},{f(t)});')
def hmorph(t, a, b_, d): tl(f'tl.fromTo("#ltl",{{attr:{{d:"{a}"}}}},{{attr:{{d:"{b_}"}},duration:{d},ease:"power2.inOut",immediateRender:false}},{f(t)});')
def reach_in(t):
    trunk(0, t - .12, .1, "none")
    tl(f'tl.set("#g-trunk",{{opacity:0}},{f(t)}); tl.set("#lt",{{opacity:1}},{f(t)});')
    morph(t, D0, D1, .24, "power2.out"); hmorph(t, H0, H1, .24); morph(t + .24, D1, D2, .22, "power2.in"); hmorph(t + .24, H1, H2, .22)
    look(22, t, 20)
def rummage(t, t1):
    n = max(1, int((t1 - t) / .44)); bag_wig(t, t1 - t, 2.2)
    for k in range(n):
        u = t + k * .44
        morph(u, D2, D3 if k % 2 else D4, .2, "sine.inOut", 1)
def reach_out(t):
    morph(t, D2, D1, .2, "power2.out"); hmorph(t, H2, H1, .2); morph(t + .22, D1, D0, .24, "power2.inOut"); hmorph(t + .22, H1, H0, .24)
    tl(f'tl.set("#g-trunk",{{opacity:1}},{f(t+.47)}); tl.set("#lt",{{opacity:0}},{f(t+.47)});')
    trunk(-28, t + .49, .25)
def bag_wig(t, d, a=5):
    n = max(1, int(round(d / .13)))
    if n % 2 == 0: n += 1
    tl(f'tl.fromTo(".bagw",{{rotation:{-a}}},{{rotation:{a},svgOrigin:"{BX} {BY}",duration:.13,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to(".bagw",{{rotation:0,svgOrigin:"{BX} {BY}",duration:.1}},{f(t+.13*n+.01)});')
def bag_squash(t): tl(f'tl.fromTo(".bags",{{scaleX:1,scaleY:1}},{{scaleX:1.07,scaleY:.9,svgOrigin:"{BX} {BY}",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def fly2(sel, t, p0, p1, d, top, spin=0):
    mid = ((p0[0] + p1[0]) / 2, top, spin / 2, (p0[3] + p1[3]) / 2 * 1.12); e = (p1[0], p1[1], spin, p1[3])
    s = lambda p: tfr(*p)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{s(p0)}"}}}},{{attr:{{transform:"{s(mid)}"}},duration:{d*.5:.3f},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{s(mid)}"}}}},{{attr:{{transform:"{s(e)}"}},duration:{d*.5:.3f},ease:"power2.in",immediateRender:false}},{f(t+d*.5)});')
    tl(f'tl.fromTo("{sel}y",{{y:0}},{{y:-12,duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t+d)});')
def o_hop(sel, t, h=34): tl(f'tl.fromTo("{sel}y",{{y:0}},{{y:{-h},duration:.17,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def reveal(sel, t, spin=0):
    reach_out(t); bag_squash(t); fly2(sel, t + .08, INBAG, SPOT[sel[1:]], .62, 1190, spin)
    sparkle(t + .72, SPOT[sel[1:]][0], SPOT[sel[1:]][1]); g_hop(t + .1, 22)
def guess(i, t0, t1):      # "तुम बताओ!" + everyone leans in, the bag holds still
    card(i, t0, t1)
    tl(f'tl.to("#rgolu",{{rotation:-3,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(t0+.1)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(t1-.1)});')
    look(0, t0 + .1, 2); look(22, t1, 14)
def cheer(t0, t1):
    bhappy(t0, t1); lhappy(t0, t1); b_hop(t0 + .05, 34); barm("L", 118, t0, .18); barm("R", -118, t0 + .07, .18)
    barm("L", 0, t1, .3, "power2.inOut"); barm("R", 0, t1 + .07, .3, "power2.inOut")

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#spk",{opacity:0}); gsap.set("#lt",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-28}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl(f'gsap.set("#cam",{{transformOrigin:"0px 0px"}}); gsap.set("#gwrap .pup",{{x:22,y:18}}); gsap.set(".mpup",{{x:3,y:5}}); gsap.set(".bpup",{{x:-12,y:8}}); gsap.set(".lpup",{{x:8,y:3}}); gsap.set("#mzi",{{y:{INHOLE}}});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head, #ltb",{{y:7,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#l-head",{{y:-6,duration:{BEAT*1.5},yoyo:true,repeat:{int(DUR/(BEAT*1.5))-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#twinkle",{{opacity:.35,duration:.75,yoyo:true,repeat:{int(DUR/.75)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#lampglow",{{opacity:.6,duration:1.5,yoyo:true,repeat:{int(DUR/1.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0);')
    tl(f'tl.to("#mo-tail",{{rotation:10,svgOrigin:"30 -20",duration:.6,yoyo:true,repeat:{int(DUR/.6)},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 3.4 + k * 3.1
        if t > DUR - 1.5: break
        ear_flap(t)
    C = CUE
    # ===== HOOK: frame 1 = the bag is already wiggling, Golu jumps
    tl('tl.set("#wHook",{opacity:1,scale:.9},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    bag_wig(0, 1.5, 7); g_hop(.12, 30); trunk(-44, .1, .18); trunk(-28, 1.0, .35, "power2.inOut")
    tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-14,svgOrigin:"-40 -300",duration:.15,yoyo:true,repeat:3,immediateRender:false}},.1);')
    pulse("wHook", C["m1"]); mithu_talk(C["m1"], D["m1"]); bag_wig(C["m1"] + .5, .6, 5)
    word_out("wHook", T["t1"] - .05)
    cam(T["t1"] - .1, 1.06, -8, -95, .5)
    # ===== 1 SOFT -> teddy (Oonie answers)
    reach_in(T["t1"]); rummage(T["t1"] + .5, END("g2b"))
    card("wSoft", C["g2"] + D["g2"] * .5, T["p1"] - .02); pulse("wSoft", C["k1"])
    happy(C["k1"], END("k1") + .2); look(22, END("k1") + .25, 20)
    guess("wG1", T["p1"], C["o1"])
    llook(0, T["p1"], -8); tl(f'tl.to("#l-head",{{rotation:-7,svgOrigin:"0 60",duration:.3}},{f(T["p1"]+.1)}); tl.to("#l-head",{{rotation:0,svgOrigin:"0 60",duration:.25}},{f(C["o1"]-.1)});')
    l_earwave(C["o1"], 2); look(-24, C["o1"], 4); llook(8, C["o1"], 3)
    reveal("#oT", T["r1"]); blook(-8, T["r1"], -16); llook(12, T["r1"] + .3, -14); mlook(5, T["r1"] + .2, 3)
    card("wTed", T["r1"] + .5, END("k2") + .2); pulse("wTed", C["k2"]); happy(C["k2"], END("k2") + .1); cheer(C["k2"], END("k2")); lhappy(C["g3"] + .1, C["k2"] - .05)
    o_hop("#oT", C["k2"])
    # ===== 2 SMOOTH -> ball (Mithu answers)
    reach_in(T["t2"]); blook(-12, T["t2"], 8); llook(8, T["t2"], 3); rummage(T["t2"] + .5, END("g4"))
    card("wSmooth", C["g4"] + D["g4"] * .22, T["p2"] - .02); pulse("wSmooth", C["k3"])
    guess("wG2", T["p2"], C["m2"])
    mithu_talk(C["m2"], D["m2"]); look(-20, C["m2"], -26)
    reveal("#oB", T["r2"], 360); blook(-4, T["r2"], -16); llook(12, T["r2"] + .3, -14)
    card("wBall", T["r2"] + .5, END("k4") + .2); pulse("wBall", C["k4"]); happy(C["k4"], END("k4") + .1); cheer(C["k4"], END("k4"))
    o_hop("#oB", C["g5"] + .5, 60); o_hop("#oB", C["k4"], 60)
    # ===== 3 ROUGH -> coconut (Bunny waits for her turn)
    reach_in(T["t3"]); blook(-12, T["t3"], 8); llook(8, T["t3"], 3); rummage(T["t3"] + .5, END("g6"))
    ears(C["g6"], 12, .15); ears(C["g6"] + .5, 0, .3)
    card("wRough", C["g6"] + D["g6"] * .2, C["b1"] - .02); pulse("wRough", C["k5"])
    barm("R", -108, C["b1"] - .05, .2); b_hop(C["b1"], 26)
    tl(f'tl.to("#b-armR",{{rotation:-92,svgOrigin:"60 -148",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(C["b1"]+.2)});'); look(26, C["b1"], 0)
    guess("wG3", T["p3"], C["b2"])
    g_squash(T["p3"] + .35, .05); g_squash(T["p3"] + .62, .05)
    barm("R", 0, C["b2"], .2); b_hop(C["b2"], 46); bhappy(C["b2"], END("b2"))
    reveal("#oC", T["r3"], 0); blook(2, T["r3"], -18); llook(12, T["r3"] + .3, -14)
    card("wCoco", T["r3"] + .5, END("k6") + .2); pulse("wCoco", C["k6"]); happy(C["k6"], END("k6") + .1); cheer(C["k6"], END("k6"))
    # coir tuft floats to Mithu = hat #32
    tu = T["tuft"]
    o_hop("#oC", tu, 26)
    tl(f'tl.set("#tuftc",{{opacity:0}},{f(tu)});'); fly("#tuftf", tu, TUFT_P, HAT_W, 0, -24, .8, 1.25 * MS, T["hat"] - tu, 190)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    look(-16, tu + .2, -30); blook(-20, tu + .2, -18); llook(6, tu + .2, -18)
    card("wHair", C["m3"], END("h1") + .05); mithu_talk(C["m3"], D["m3"])
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:10,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(END("m3"))});')
    happy(C["h1"], END("h1")); cheer(C["h1"], END("h1")); g_hop(C["h1"] + .1, 18)
    # ===== TWIST: the bag STILL wiggles -> Chunmun
    w8 = C["g8"]
    cam(w8 - .1, 1.08, -25, -130, .5)
    bag_wig(w8 + .1, T["pop"] - w8 - .2, 6); look(22, w8, 20); blook(-14, w8, 10); llook(9, w8, 4); mlook(5, w8, 5)
    trunk(-40, w8 + .1, .3); ears(w8, -6, .3)
    card("wWho", w8 + .5, T["pop"])
    pp = T["pop"]
    bag_squash(pp - .12); pop_up(pp, .26); mo_o(pp, pp + .45); ears(pp, 10, .15); ears(pp + .6, 0, .3); g_hop(pp + .02, 30); b_hop(pp + .04, 40)
    sparkle(pp + .1, BX, BY - 250)
    card("wChun", C["g9"], T["rec"] - .1)
    happy(C["g9"] + .2, END("g9") + .3); bhappy(pp + .3, END("g9") + .3); lhappy(pp + .35, END("g9") + .3)
    mhappy(pp + .45, C["k8"]); m_wave(pp + .4, 1.2)
    random.seed(39)
    for k in range(26):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .7); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:680,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:1.9,ease:"power1.in",immediateRender:false}},{f(pp+.1+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(pp+dly+2.0)});')
    # ===== RECAP pills, objects hop with their word
    rc = T["rec"]; cam(rc - .1, 1.0, 0, 0, .5)
    tl(f'tl.set("#wRec",{{opacity:1,scale:1}},{f(rc)});'); word_out("wRec", T["you"] - .05)
    look(24, rc, -18); blook(-4, rc, -16); llook(12, rc, -12); trunk(-36, rc, .3)
    for k, o in enumerate(("#oT", "#oB", "#oC")):
        u = T["rw"][k]; tl(f'tl.fromTo("#rp{k}",{{opacity:0,y:40,scale:.6}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(u)});'); o_hop(o, u, 44)
        v = C["k7"] + D["k7"] * k / 3; tl(f'tl.fromTo("#rp{k}",{{scale:1}},{{scale:1.1,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(v)});'); o_hop(o, v, 30)
    bhappy(C["k7"], END("k7")); lhappy(C["k7"], END("k7"))
    # ===== ASK the child
    yo = T["you"]; card("wYou", yo, T["bye"] - .05); look(0, yo, 4); blook(-14, yo, 0); llook(10, yo, 0)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["bye"]-.2)});')
    # ===== BYE + reset: the things hop back into the bag, Chunmun dives last (ears on top), bag wiggles
    by = C["e1"]; word_in("wBye", by); word_out("wBye", T["loop"] - .02); happy(by + .05, END("e1"))
    tl(f'tl.to("#g-trunk",{{rotation:-46,svgOrigin:"0 -352",duration:.22,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)});')
    bhappy(C["k8"], END("k8")); lhappy(C["k8"], END("k8")); barm("R", -125, by, .2); barm("R", 0, END("k8"), .25, "power2.inOut"); l_earwave(C["k8"], 2)
    bk = T["back"]
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(bk-.5)}); tl.set("#m-hat",{{opacity:0}},{f(bk-.3)});')
    fly("#tuftf", bk - .3, HAT_W, TUFT_P, -24, 0, 1.25 * MS, .8, .55, 50); tl(f'tl.set("#tuftc",{{opacity:1}},{f(bk+.25)});')
    for k, o in enumerate(("#oT", "#oB", "#oC")):
        u = bk + k * .16; sp = SPOT[o[1:]]
        fly2(o, u, sp, INBAG, .5, 1230); tl(f'tl.set("{o}",{{opacity:0}},{f(u+.52)});')
    bag_squash(bk + .5); bag_squash(bk + .82)
    look(22, bk, 14); blook(-12, bk + .3, 8); llook(8, bk + .3, 3); mlook(3, bk + .5, 5)
    dv = T["dive"]
    tl(f'tl.to("#mzi",{{y:{EARS},duration:.18,ease:"power2.in"}},{f(dv)}); tl.to("#mzi",{{y:{INHOLE},duration:.16,ease:"power2.in"}},{f(dv+.42)});')
    tl(f'tl.set("#mo-smile",{{opacity:1}},{f(dv)});')
    lp = T["loop"]; trunk(-28, lp - .1, .25, "power2.out"); bag_wig(DUR - .4, .38, 7)
    tl(f'tl.fromTo("#wHook",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
    # blinks (offset, never in unison)
    t = 2.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.5)});')
        tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.7)});')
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
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
    lipsync(lips["nar"], "#l-mouth", "#l-smile", "0 82", [0, .55, .8, 1.05])
    # chorus: Bunny + Oonie mouths on the kids' lines (Oonie 2 frames late)
    lipsync(lips["kids"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
    lipsync([0, 0] + lips["kids"][:-2], "#l-mouth", "#l-smile", "0 82", [0, .55, .8, 1.05])


def decor():
    n = 13; pts = [(x, 560 + 70 * math.sin(math.pi * ((x % 360) / 360))) for x in range(0, 1081, 45)]
    wire = "M" + " L".join(f"{x},{y:.0f}" for x, y in pts); cols = ["#ffd23f", "#ff6fa5", "#4fb3ff", "#5fd66f"]
    bulbs = "".join(f'<g class="{"bulbA" if i%2 else "bulbB"}"><circle cx="{x}" cy="{y+18:.0f}" r="24" fill="{cols[i%4]}" opacity=".25"/><circle cx="{x}" cy="{y+16:.0f}" r="12" fill="{cols[i%4]}"/><circle cx="{x-4}" cy="{y+11:.0f}" r="4" fill="#fff" opacity=".8"/></g>' for i, (x, y) in enumerate(pts))
    lights = f'<path d="{wire}" stroke="#4a6a5a" stroke-width="5" fill="none"/>{bulbs}'
    sh = '<rect x="690" y="1130" width="300" height="18" rx="7" fill="url(#gWood)"/><rect x="720" y="1146" width="14" height="30" rx="5" fill="#a8693a"/><rect x="946" y="1146" width="14" height="30" rx="5" fill="#a8693a"/>'
    cup = lambda x, c: f'<path d="M{x+30},1094 q26,0 20,20 q-6,12 -24,8" stroke="{c}" stroke-width="8" fill="none"/><rect x="{x-32}" y="1078" width="64" height="53" rx="16" fill="{c}"/><rect x="{x-24}" y="1086" width="12" height="34" rx="6" fill="#fff" opacity=".5"/>'
    plates = '<g><circle cx="905" cy="1076" r="54" fill="url(#gPlate)"/><circle cx="905" cy="1076" r="36" fill="none" stroke="#9ec8f5" stroke-width="5"/></g>'
    return lights + sh + cup(750, "#ff8f6b") + cup(826, "#5bc8bb") + plates
def kitchen():
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{"#e3f1ee" if (x//60 + y//60) % 2 else "#cfe6e2"}"/>' for x in range(0, 1080, 60) for y in range(1290, 1400, 60))
    floor = "".join(f'<rect x="{x}" y="{y}" width="118" height="78" fill="{"#f2d3a2" if (x//120 + y//80) % 2 else "#e4a86a"}"/>' for x in range(0, 1080, 120) for y in range(1500, 1920, 80))
    random.seed(7)
    stars = "".join(f'<circle cx="{random.uniform(84,350):.0f}" cy="{random.uniform(895,1110):.0f}" r="{random.choice((2.5,3,3.5))}" fill="#fff6c8"/>' for _ in range(14))
    moon = '<g transform="translate(300,950)"><circle r="34" fill="url(#gMoon)"/><circle cx="16" cy="-8" r="30" fill="#3d4e9c"/></g>'
    win = ('<g><rect x="56" y="866" width="320" height="372" rx="26" fill="url(#gWood)"/><rect x="74" y="884" width="284" height="336" rx="16" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)"><g id="twinkle">{stars}</g>{moon}'
           '<g filter="url(#fblur)"><ellipse cx="130" cy="1200" rx="100" ry="34" fill="#6a5fa8"/><ellipse cx="300" cy="1206" rx="120" ry="36" fill="#8a6fb0"/></g>'
           '<g filter="url(#fmist)" opacity=".45"><rect x="40" y="1140" width="300" height="40" rx="20" fill="#f6d0e0"/></g></g>'
           '<rect x="210" y="884" width="12" height="336" fill="url(#gWood)"/><rect x="74" y="1046" width="284" height="12" fill="url(#gWood)"/>'
           '<path d="M50,862 Q120,960 92,1210 L44,1210 Z" fill="#c98fd6"/><path d="M382,862 Q312,960 340,1210 L388,1210 Z" fill="#c98fd6"/>'
           '<rect x="40" y="848" width="356" height="22" rx="11" fill="#8a5fb8"/><rect x="40" y="1230" width="356" height="22" rx="10" fill="url(#gWood)"/></g>')
    jars = ('<g transform="translate(470,1290)"><rect x="-30" y="-92" width="60" height="92" rx="16" fill="url(#gJar)"/><rect x="-34" y="-104" width="68" height="18" rx="7" fill="#ff7a59"/><rect x="-24" y="-40" width="48" height="36" rx="10" fill="#ffd36a" opacity=".85"/></g>'
            '<g transform="translate(540,1290)"><rect x="-18" y="-62" width="36" height="62" rx="12" fill="url(#gJar)"/><rect x="-21" y="-72" width="42" height="14" rx="6" fill="#4fb3ff"/></g>')
    shelf = '<rect x="420" y="1288" width="170" height="16" rx="6" fill="url(#gWood)"/>'
    counter = ('<rect x="0" y="1400" width="1080" height="34" rx="8" fill="url(#gCounter)"/><rect x="0" y="1430" width="1080" height="80" fill="#2a9a90"/>'
               '<rect x="0" y="1430" width="1080" height="10" fill="#1f7a72" opacity=".6"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#f2c08a"/>' for x in range(60, 1080, 120) for y in range(560, 1280, 120) if not (40 < x < 400 and 840 < y < 1260))
    # warm pendant lamp over the party (no flame: an electric bulb in a glossy shade)
    lamp = ('<path d="M560,0 L560,760" stroke="#6b4a3a" stroke-width="5"/>'
            '<g transform="translate(560,800)"><path d="M-70,30 Q-60,-40 0,-44 Q60,-40 70,30Z" fill="url(#gShade)"/><ellipse cx="0" cy="30" rx="70" ry="12" fill="#c8602a"/>'
            '<circle cx="0" cy="40" r="18" fill="#fff6c8"/><ellipse cx="-26" cy="-14" rx="18" ry="8" fill="#ffe7b0" opacity=".7"/></g>')
    glow = ('<g id="lampglow" opacity=".8" style="mix-blend-mode:screen"><circle cx="560" cy="860" r="380" fill="url(#gLamp)"/>'
            '<ellipse cx="520" cy="1880" rx="420" ry="120" fill="url(#gPool)"/></g>')
    cool = '<ellipse cx="830" cy="1640" rx="200" ry="170" fill="url(#gCool)" opacity=".28"/>'
    return (f'<rect width="1080" height="1520" fill="url(#gWall)"/><g opacity=".35">{dots}</g>{tiles}{win}{shelf}{jars}{counter}'
            f'<rect x="0" y="1500" width="1080" height="420" fill="#f2d3a2"/>{floor}'
            f'<rect x="0" y="1500" width="1080" height="14" fill="#b07a55" opacity=".5"/>{decor()}{glow}')


def bag_back():
    return (f'<g class="bagw"><g class="bags"><g transform="translate({BX},{BY})"><ellipse cx="0" cy="2" rx="128" ry="22" fill="#3a2e4a" opacity=".22"/>'
            '<ellipse cx="0" cy="-174" rx="98" ry="28" fill="#b78cf2"/><ellipse cx="0" cy="-172" rx="88" ry="22" fill="#43246f"/></g></g></g>')
def bag_front():
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd86a"/>' for x, y, r in ((-86, -108, 8), (-96, -52, 9), (-58, -14, 7), (84, -112, 8), (98, -56, 9), (60, -12, 7), (0, -134, 7)))
    body = "M-96,-172 C-124,-116 -134,-34 -100,-4 Q0,22 100,-4 C134,-34 124,-116 96,-172 A96 26 0 0 1 -96,-172Z"
    return (f'<g class="bagw"><g class="bags"><g transform="translate({BX},{BY})"><g filter="url(#f3d)"><path d="{body}" fill="url(#gBag)"/>'
            '<path d="M-60,-140 C-78,-100 -82,-50 -70,-12 M62,-140 C80,-100 82,-50 70,-12" stroke="#5a2fa8" stroke-width="5" fill="none" opacity=".35" stroke-linecap="round"/></g>'
            f'{stars}<path d="M-96,-172 A96 26 0 0 0 96,-172" stroke="#e2c8ff" stroke-width="15" fill="none" stroke-linecap="round"/>'
            '<path d="M92,-150 C118,-140 124,-116 114,-96" stroke="#ffc53a" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="114" cy="-90" r="9" fill="#ffc53a"/>'
            '<rect x="-46" y="-116" width="92" height="92" rx="22" fill="#fff6e8"/><rect x="-39" y="-109" width="78" height="78" rx="17" fill="none" stroke="#e0609a" stroke-width="4" stroke-dasharray="9 7"/>'
            '<path d="M-17,-84 C-17,-104 19,-104 18,-82 C17,-70 0,-70 0,-56" stroke="#6a1fc2" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="0" cy="-38" r="7" fill="#6a1fc2"/></g></g></g>')
def obj(i, inner): return f'<g id="{i}" opacity="0" transform="{tfr(*INBAG)}"><g id="{i}y">{inner}</g></g>'

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(26))
    spk = ('<g id="spk" transform="translate(0,0)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({84*math.cos(a):.0f},{84*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    mouse = (f'<g clip-path="url(#clipMz)"><g id="mz" transform="{tfr(*HOLE, 0, MS_C)}"><g id="mzi"><g id="mzw"><g id="mzs"><g filter="url(#f3d)">{MOUSE}</g></g></g></g></g></g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    oonie = (f'<g transform="translate({OX},{OY - 370 * OS}) scale({OS})"><ellipse cx="0" cy="372" rx="170" ry="26" fill="#3a2e4a" opacity=".22"/>'
             f'<g id="roonie"><g filter="url(#f3d)">{O.oonie()}</g></g></g>')
    golu = f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
    ltr = (f'<g transform="translate({GX},{GY}) scale({GS})"><g id="lt" opacity="0"><g id="ltb" filter="url(#f3d)"><rect x="-140" y="-500" width="680" height="560" fill="none"/><path id="ltp" d="{D0}" stroke="#8eaaf0" stroke-width="54" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path id="ltl" d="{H0}" stroke="#e3ecff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/><path d="M-18,-318 q18,8 36,0" stroke="#6f8edb" stroke-width="5" fill="none" stroke-linecap="round"/></g></g></g>')
    stool = (f'<g><ellipse cx="{BUN[0]}" cy="{BUN[1]+62}" rx="90" ry="14" fill="#3a2e4a" opacity=".22"/><rect x="{BUN[0]-58}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/><rect x="{BUN[0]+40}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/>'
             f'<g filter="url(#f3d)"><ellipse cx="{BUN[0]}" cy="{BUN[1]+4}" rx="82" ry="22" fill="url(#gStool)"/></g></g>')
    bunny = f'<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    objs = obj("oT", teddy_svg()) + obj("oB", ball_svg(1.0)) + obj("oC", coco_svg() + f'<g id="tuftc" transform="translate(0,-54)">{wig_svg(.8)}</g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{P.clip_defs()}<clipPath id="clipWin"><rect x="74" y="884" width="284" height="336" rx="16"/></clipPath><clipPath id="clipCoco"><circle r="57"/></clipPath><clipPath id="clipMz"><rect x="0" y="0" width="1080" height="{BY-8}"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#e4a86a"/>
<g id="shiftall" transform="translate(-48,-370) scale(1.1)">
{kitchen()}
{mithu}
{oonie}
{golu}
{bag_back()}
{objs}
{mouse}
{ltr}
{bag_front()}
{stool}
{bunny}
<g id="tuftf" opacity="0" transform="{tfr(*TUFT_P, 0, .8)}">{wig_svg(1.0)}</g>
{spk}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f9e6c8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 55%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:90px;width:780px;top:404px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:112px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:72px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.word .pill{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:10px 34px 16px}
.word svg{height:96px;width:96px;vertical-align:-14px;margin-right:18px}
.pills{display:flex;gap:18px;justify-content:center}.pills .p{background:rgba(255,255,255,.95);border-radius:40px;padding:12px 10px 16px;width:258px;opacity:0;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.pills svg{height:76px;width:76px;margin:0;display:block;margin:0 auto}.pills .ph{font-size:64px;font-weight:800;line-height:1.12}.pills .pe{font-size:50px;font-weight:800;line-height:1.05}
.badge{position:absolute;top:296px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#d81b60;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .hi,.word .en').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 690 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
