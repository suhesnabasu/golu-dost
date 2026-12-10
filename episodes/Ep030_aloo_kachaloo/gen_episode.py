"""Golu & Dost Ep 30 — गोलू की कविता #8: आलू कचालू बेटा कहाँ गए थे | Aloo Kachaloo (action words).
Base: Ep28 (hut + sky + Ep26 zoom, Golu v2 + Ep20 winter clothes + scarf tail, Bunny v2 on her crate, glossy Mithu on the hut roof).
NEW: winter VEGETABLE PATCH (soil bed + leafy tops + fence), wicker BASKET of glossy brinjals, silent prop-character
आलू कचालू / Aloo Kachaloo (our own glossy golden potato), Bunny's DHOLAK, wind gust, Z z z, brinjal-calyx hat #23.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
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
    rg("gCap", [(0, "#ffb3cc"), (.5, "#ff6f9f"), (1, "#d9406f")], "36%", "28%", "80%"),
    rg("gPom", [(0, "#ffffff"), (.6, "#ffe6ef"), (1, "#f4b6cb")], "38%", "30%", "75%"),
    rg("gSwt", [(0, "#9be8a8"), (.5, "#45b866"), (1, "#25864a")], "36%", "28%", "80%"),
    rg("gMitY", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#e59a10")], "36%", "28%", "78%"),
    rg("gSock", [(0, "#ff8a8a"), (.5, "#e94b4b"), (1, "#b82c2c")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff4cc"), (.45, "#fff0c088"), (1, "#fff0c000")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#c6d8ef"), (1, "#9fb6dc")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#d4dcef"), (1, "#aab8dc")], "60%", "20%", "80%"),
    rg("gWin", [(0, "#f4fbff"), (.6, "#d6ecff"), (1, "#a9d0f2")], "50%", "45%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    # NEW Ep30
    rg("gAloo", [(0, "#fbe2ae"), (.45, "#e8bd78"), (.85, "#d29e5a"), (1, "#b07a3e")], "36%", "28%", "80%"),
    rg("gSkinA", [(0, "#f6d7a6"), (1, "#d6a56a")], "40%", "30%", "80%"),
    rg("gBrinjal", [(0, "#c9a3f0"), (.35, "#8a55c8"), (.8, "#5c2f96"), (1, "#3e1d6e")], "34%", "26%", "82%"),
    rg("gCalyx", [(0, "#a8f07a"), (.6, "#4fbf3a"), (1, "#2a8a24")], "40%", "30%", "80%"),
    rg("gLeafR", [(0, "#a8f07a"), (.6, "#4fbf3a"), (1, "#2a8a24")], "40%", "30%", "80%"),
    rg("gHead", [(0, "#fffaf0"), (1, "#efdcbc")], "40%", "35%", "75%"),
    lg("gSkyG", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#fff4de")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGround", [(0, "#cfe3b0"), (1, "#a9c98a")]),
    lg("gWall", [(0, "#fff4dc"), (1, "#f0d6a8")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gSoil", [(0, "#a8724a"), (1, "#74462a")]),
    lg("gWicker", [(0, "#f2c27e"), (.5, "#d8964e"), (1, "#a86a32")]),
    lg("gDhol", [(0, "#e8795a"), (.5, "#c9462e"), (1, "#8e2a1e")]),
])

# ---- layout (WORLD coords inside the zoomed world group; Ep26 zoom)
GX, GY, GS = 285, 1730, .74                 # Golu, left in front of the hut
BK = (540, 1752)                            # basket centre-bottom (टोकरी)
RIM = 1668                                  # basket rim (world y)
AX = BK[0]                                  # Aloo x in the basket
AY_UP, AY_HID, AY_PEEK = 1694, 1900, 1728   # Aloo's bottom: popped up / hidden / just the eyes
AS = 1.0                                    # Aloo scale
BUN = (795, 1612); BS = .5                  # Bunny on her crate (dholak)
MI = (290, 1122); MS = .7                   # Mithu on the hut roof peak
HAT_W = (MI[0] + 18 * MS, MI[1] - 236 * MS)
Z, X0, Y0 = 1.3, 125, 423
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
CAL = (BK[0] + 104, RIM - 6)                # the brinjal whose calyx becomes Mithu's hat (stalk point)

WORDS = [
    ("wWhere", "आलू कहाँ?", "Where is Aloo?", "#b8650a", "#1565c0"),
    ("wSing", "चलो, गाएँ!", "Let's sing!", "#e65100", "#1565c0"),
    ("wTitle", "आलू कचालू", "Aloo Kachaloo", "#b8650a", "#1565c0"),
    ("wSleep", "सो रहे थे", "Sleeping", "#3f51b5", "#1565c0"),
    ("wShiver", "काँप रहे थे", "Shivering", "#0277bd", "#1565c0"),
    ("wLaugh", "हँस रहे थे", "Laughing", "#d81b60", "#1565c0"),
    ("wDance", "नाच रहे थे", "Dancing", "#2e7d32", "#1565c0"),
    ("wSleep2", "Sleeping!", "सो रहे थे", "#3f51b5", "#5d4037"),
    ("wShiver2", "Shivering!", "काँप रहे थे", "#0277bd", "#5d4037"),
    ("wLaugh2", "Laughing!", "हँस रहे थे", "#d81b60", "#5d4037"),
    ("wDance2", "Dancing!", "नाच रहे थे", "#2e7d32", "#5d4037"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wAgain", "चलो फिर से!", "Let's do it again!", "#2e7d32", "#1565c0"),
    ("wYou", "तुम भी नाचो!", "Dance with us!", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
RECAP = [("सोओ", "Sleep", "#3f51b5"), ("काँपो", "Shiver", "#0277bd"), ("हँसो", "Laugh", "#d81b60"), ("नाचो", "Dance", "#2e7d32")]
def overlays():
    w = '<div class="badge">गोलू की कविता #8 · Golu\'s Rhymes</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div></div>'
    w += '<div id="recap" class="recap">' + "".join(
        f'<div class="pill" id="rc{i}"><div class="ph" style="color:{c}">{hi}</div><div class="pe">{en}</div></div>'
        for i, (hi, en, c) in enumerate(RECAP)) + '</div>'
    return w

# ---------------- NEW prop-character: आलू कचालू / Aloo Kachaloo (our own glossy potato; silent) ----------------
def aloo(pfx="hd"):
    """local origin = his bottom. Rig ids: {pfx}-armL/-armR (svgOrigin ∓64 -70), {pfx}-eyes/-happy/-sleep, {pfx}-smile/-o, .hpup"""
    body = ('<path d="M0,2 C-58,4 -92,-20 -90,-66 C-88,-112 -60,-150 -14,-152 C30,-156 74,-136 86,-96 C98,-54 74,0 0,2Z" fill="url(#gAloo)"/>')
    spots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6:.1f}" fill="#a8753c" opacity=".55"/>' for x, y, r in
                    ((-66, -52, 5), (-50, -22, 4), (60, -40, 5), (70, -76, 4), (-30, -140, 4), (34, -138, 3.5), (8, -16, 4)))
    shine = '<ellipse cx="-40" cy="-122" rx="22" ry="12" fill="#fff" opacity=".55" transform="rotate(-24 -40 -122)"/><ellipse cx="66" cy="-58" rx="7" ry="22" fill="#fff" opacity=".2"/>'
    legs = "".join(f'<rect x="{x-7}" y="-6" width="14" height="30" rx="7" fill="url(#gSkinA)"/>'
                   f'<ellipse cx="{x + (7 if x > 0 else -7)}" cy="26" rx="18" ry="10" fill="#8a5a30"/><ellipse cx="{x + (3 if x > 0 else -9)}" cy="22" rx="6" ry="3" fill="#fff" opacity=".4"/>' for x in (-24, 24))
    def arm(side):
        s = "L" if side < 0 else "R"; sx = 82 * side
        return (f'<g id="{pfx}-arm{s}"><path d="M{sx},-70 Q{sx + 28*side},-56 {sx + 24*side},-28" stroke="url(#gSkinA)" stroke-width="14" fill="none" stroke-linecap="round"/>'
                f'<circle cx="{sx + 24*side}" cy="-26" r="11" fill="url(#gSkinA)"/></g>')
    eyes = (f'<g id="{pfx}-eyes">' + "".join(
        f'<ellipse cx="{x}" cy="-92" rx="16" ry="19" fill="#fff"/><g class="hpup"><circle cx="{x+1}" cy="-90" r="12" fill="#3a2450"/>'
        f'<circle cx="{x+5}" cy="-95" r="4.5" fill="#fff"/><circle cx="{x-3}" cy="-85" r="2" fill="#fff"/></g>' for x in (-26, 26)) + '</g>')
    happy = f'<g id="{pfx}-happy" opacity="0">' + "".join(f'<path d="M{x-13},-88 q13,-16 26,0" stroke="#3a2450" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (-26, 26)) + '</g>'
    sleep = f'<g id="{pfx}-sleep" opacity="0">' + "".join(f'<path d="M{x-13},-92 q13,12 26,0" stroke="#3a2450" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (-26, 26)) + '</g>'
    brows = '<path d="M-40,-120 q10,-8 22,-3 M16,-123 q12,-5 22,3" stroke="#8a5a30" stroke-width="5" fill="none" stroke-linecap="round"/>'
    cheeks = '<ellipse cx="-52" cy="-62" rx="14" ry="8" fill="#ff8f8f" opacity=".7"/><ellipse cx="52" cy="-62" rx="14" ry="8" fill="#ff8f8f" opacity=".7"/>'
    mouth = (f'<path id="{pfx}-smile" d="M-18,-60 q18,18 36,0" stroke="#7a2a2a" stroke-width="6" fill="#e5566e" stroke-linecap="round"/>'
             f'<ellipse id="{pfx}-o" cx="0" cy="-54" rx="10" ry="12" fill="#7a2a2a" opacity="0"/>')
    return f'{legs}{arm(-1)}{arm(1)}<g filter="url(#f3d)">{body}</g>{spots}{shine}{brows}{eyes}{happy}{sleep}{cheeks}{mouth}'

def hd_tf(x, y, r=0.0, sx=1.0, sy=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({sx*AS:.3f},{sy*AS:.3f})"
HD = {"s": (AX, AY_HID, 0, 1, 1)}
def hd_to(t, x=None, y=None, r=None, sx=None, sy=None, d=.3, ease="power2.inOut"):
    c = HD["s"]; n = (c[0] if x is None else x, c[1] if y is None else y, c[2] if r is None else r, c[3] if sx is None else sx, c[4] if sy is None else sy)
    tl(f'tl.fromTo("#hd",{{attr:{{transform:"{hd_tf(*c)}"}}}},{{attr:{{transform:"{hd_tf(*n)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    HD["s"] = n
def hd_face(t, mode):
    """smile | wow (O) | happy (closed ∩ + smile) | laugh (closed ∩ + O) | sleep (closed ∪ + small O)"""
    e = 1 if mode in ("smile", "wow") else 0
    hp = 1 if mode in ("happy", "laugh") else 0
    sl = 1 if mode == "sleep" else 0
    sm, o = (1, 0) if mode in ("smile", "happy") else (0, 1)
    tl(f'tl.set("#hd-eyes",{{opacity:{e}}},{f(t)}); tl.set("#hd-happy",{{opacity:{hp}}},{f(t)}); tl.set("#hd-sleep",{{opacity:{sl}}},{f(t)}); tl.set("#hd-smile",{{opacity:{sm}}},{f(t)}); tl.set("#hd-o",{{opacity:{o},scale:{.6 if mode=="sleep" else 1},svgOrigin:"0 -54"}},{f(t)});')
def hd_arm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#hd-armL", "-82 -70") if side == "L" else ("#hd-armR", "82 -70")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def hd_wave(t, n=3):
    hd_arm("R", -120, t, .2); tl(f'tl.to("#hd-armR",{{rotation:-95,svgOrigin:"82 -70",duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t+.2)});'); hd_arm("R", 0, t + .2 + .32 * n, .25, "power2.inOut")
def hd_land(t):
    x, y, r = HD["s"][:3]
    hd_to(t, x, y, 0, 1.15, .84, .09, "power2.out"); hd_to(t + .09, x, y, 0, .95, 1.06, .14, "power2.out"); hd_to(t + .23, x, y, 0, 1, 1, .2, "back.out(2)")

def basket_back():
    """back wall of the wicker basket + brinjals behind Aloo"""
    x, y = BK
    back = f'<path d="M{x-118},{RIM} Q{x},{RIM-26} {x+118},{RIM} L{x+110},{RIM+8} Q{x},{RIM-14} {x-110},{RIM+8}Z" fill="#a86a32"/>'
    return back + brinjal(x - 100, RIM + 6, -62, .72) + brinjal(x + 104, RIM + 6, 62, .72, cal_id="calB")
def brinjal(x, y, rot, s=1.0, cal_id=None):
    """glossy purple बैंगन, stalk point at (x,y), body hangs down-ish (rot tilts it)"""
    calyx = CALYX if not cal_id else f'<g id="{cal_id}">{CALYX}</g>'
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><g transform="rotate(180)">'
            '<path d="M0,-8 C-40,-8 -50,40 -44,86 C-38,132 -8,150 10,148 C40,144 54,112 46,70 C40,30 36,-8 0,-8Z" fill="url(#gBrinjal)"/>'
            '<ellipse cx="-18" cy="40" rx="9" ry="30" fill="#fff" opacity=".45" transform="rotate(8 -18 40)"/></g>'
            f'{calyx}</g>')
# star-shaped green calyx (5 pointed sepals) + stalk — hat #23 (not a leaf: hat #3 was a leaf)
CALYX = ('<g>' + "".join(f'<path d="M0,0 C-10,10 -12,26 0,40 C12,26 10,10 0,0Z" fill="url(#gCalyx)" transform="rotate({a}) translate(0,4)"/>' for a in (-150, -80, 0, 80, 150))
         + '<ellipse cx="0" cy="6" rx="22" ry="12" fill="#5fc048"/><rect x="-6" y="-30" width="12" height="34" rx="6" fill="#6aa83a"/><circle cx="-6" cy="2" r="5" fill="#d8ffb0" opacity=".7"/></g>')
def basket_front():
    x, y = BK
    weave = ""
    for row in range(4):
        yy = RIM + 10 + row * 20
        for k in range(-5, 6):
            xx = x + k * 21 + (10 if row % 2 else 0)
            weave += f'<ellipse cx="{xx}" cy="{yy}" rx="10" ry="7" fill="#f6d39a" opacity=".55"/>'
    return (f'<g id="basket"><ellipse cx="{x}" cy="{y+6}" rx="138" ry="16" fill="#3a4a2a" opacity=".22"/>'
            f'<clipPath id="bkClip"><path d="M{x-120},{RIM} Q{x-112},{y} {x-70},{y} L{x+70},{y} Q{x+112},{y} {x+120},{RIM}Z"/></clipPath>'
            f'<path d="M{x-120},{RIM} Q{x-112},{y} {x-70},{y} L{x+70},{y} Q{x+112},{y} {x+120},{RIM}Z" fill="url(#gWicker)"/>'
            f'<g clip-path="url(#bkClip)">{weave}</g>'
            f'<rect x="{x-128}" y="{RIM-8}" width="256" height="20" rx="10" fill="#c98a4e"/><rect x="{x-118}" y="{RIM-5}" width="150" height="6" rx="3" fill="#ffe2b0" opacity=".7"/>'
            + brinjal(x + 168, y - 14, 96, .62) + '</g>')

def dholak():
    """Bunny's little ढोलक (inserted into her rig BEFORE her arms so her paws drum on top)"""
    return ('<g id="dhol" transform="translate(0,-62)"><ellipse cx="0" cy="44" rx="100" ry="10" fill="#000" opacity=".12"/>'
            '<path d="M-78,-34 Q0,-46 78,-34 Q92,0 78,34 Q0,46 -78,34 Q-92,0 -78,-34Z" fill="url(#gDhol)"/>'
            '<path d="M-70,-30 L-40,30 L-10,-30 L20,30 L50,-30 L74,26" stroke="#ffe6a8" stroke-width="5" fill="none" stroke-linejoin="round"/>'
            '<ellipse cx="-80" cy="0" rx="14" ry="36" fill="url(#gHead)"/><ellipse cx="80" cy="0" rx="14" ry="36" fill="url(#gHead)"/>'
            '<path d="M-60,-28 Q0,-38 60,-28" stroke="#fff" stroke-width="6" fill="none" opacity=".4" stroke-linecap="round"/></g>')
BUNNY = BUNNY.replace('<g id="b-armL">', dholak() + '<g id="b-armL">', 1)
assert BUNNY.count('id="dhol"') == 1

def bed():
    y = 1590
    clods = "".join(f'<ellipse cx="{x}" cy="{y + 18 + (i%2)*12}" rx="{16 + (i%3)*5}" ry="8" fill="#8a5434" opacity=".7"/>' for i, x in enumerate(range(640, 990, 34)))
    tops = ""
    for i, x in enumerate(range(660, 980, 64)):
        tops += "".join(f'<g transform="translate({x},{y+4}) rotate({a})"><path d="M0,0 C-22,-26 -20,-78 0,-98 C20,-78 22,-26 0,0Z" fill="url(#gLeafR)"/><path d="M0,-4 V-90" stroke="#2f8a2a" stroke-width="4"/></g>' for a in (-30 + (i % 2) * 8, 6, 34))
    return (f'<g id="bed"><ellipse cx="810" cy="{y+60}" rx="200" ry="22" fill="#4a2a1a" opacity=".18"/>{tops}'
            f'<path d="M620,{y+58} Q620,{y} 670,{y+2} L960,{y+2} Q1010,{y} 1010,{y+58}Z" fill="url(#gSoil)"/>'
            f'<path d="M624,{y+8} Q810,{y-14} 1004,{y+8}" stroke="#c08a5e" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>{clods}</g>')
def fence():
    posts = "".join(f'<rect x="{x}" y="1478" width="22" height="104" rx="9" fill="url(#gWood)"/><path d="M{x},{1482} l11,-14 l11,14z" fill="#c98a4e"/>' for x in range(452, 1080, 70))
    return f'<g id="fence"><rect x="440" y="1500" width="640" height="16" rx="7" fill="url(#gWood)"/><rect x="440" y="1540" width="640" height="16" rx="7" fill="url(#gWood)"/>{posts}</g>'

HAT = f'<g id="m-hat"><g transform="translate(16,-250) rotate(180) scale(1.7)">{CALYX}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def mtalk(lid): mithu_talk(CUE[lid], D[lid])
exec(open(f"{HERE}/helpers28.py").read())

# ---- Golu acting helpers for the action words
def g_sleep(t, hold):
    """head tilt + closed eyes + Z z z"""
    tl(f'tl.to("#lean",{{rotation:-9,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(t)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
    garm("L", -25, t, .3, "power2.out"); garm("R", 25, t + .05, .3, "power2.out"); garm("L", 0, t + hold, .3, "power2.inOut"); garm("R", 0, t + hold, .3, "power2.inOut")
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t)}); tl.set("#g-happy",{{opacity:1}},{f(t)}); tl.set("#g-eyes",{{opacity:1}},{f(t+hold)}); tl.set("#g-happy",{{opacity:0}},{f(t+hold)});')
def g_shiver(t, hold):
    garm("L", -40, t, .15, "power2.out"); garm("R", 40, t + .04, .15, "power2.out")
    tl(f'tl.fromTo("#lean",{{x:-5}},{{x:5,duration:.05,yoyo:true,repeat:{max(1,int(hold/.05)//2*2-1)},ease:"none",immediateRender:false}},{f(t)}); tl.to("#lean",{{x:0,duration:.05}},{f(t+hold)});')
    garm("L", 0, t + hold, .25, "power2.inOut"); garm("R", 0, t + hold + .04, .25, "power2.inOut")
def g_laugh(t, hold):
    happy(t, t + hold); g_hop(t, 18)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:{max(1,int(hold/.1)//2*2-1)},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("#lean",{{rotation:0,duration:.1}},{f(t+hold)});')
def g_dance(t, hold, arms=True):
    n = max(1, int(round(hold / BEAT)))
    for k in range(n):
        tl(f'tl.to("#lean",{{rotation:{7 if k%2==0 else -7},svgOrigin:"0 0",duration:{BEAT*.9:.2f},ease:"sine.inOut"}},{f(t+k*BEAT)});')
        if arms:
            garm("L", 110 if k % 2 == 0 else 60, t + k * BEAT, .25); garm("R", -60 if k % 2 == 0 else -110, t + k * BEAT + .04, .25)
    tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(t+n*BEAT)});')
    if arms: garm("L", 0, t + n * BEAT, .25, "power2.inOut"); garm("R", 0, t + n * BEAT + .05, .25, "power2.inOut")
def a_dance(t, hold):
    n = max(1, int(round(hold / BEAT)))
    x, y = HD["s"][:2]
    for k in range(n):
        hd_to(t + k * BEAT, x, y - 26, 10 if k % 2 == 0 else -10, .96, 1.05, BEAT * .5, "power2.out")
        hd_to(t + k * BEAT + BEAT * .5, x, y, 0, 1.06, .95, BEAT * .5, "power2.in")
        hd_arm("L", 120 if k % 2 == 0 else 40, t + k * BEAT, .2); hd_arm("R", -40 if k % 2 == 0 else -120, t + k * BEAT, .2)
    hd_to(t + n * BEAT, x, y, 0, 1, 1, .2); hd_arm("L", 0, t + n * BEAT, .25); hd_arm("R", 0, t + n * BEAT, .25)
def a_shiver(t, hold):
    x, y = HD["s"][:2]
    hd_face(t, "wow"); hd_arm("L", -50, t, .12); hd_arm("R", 50, t, .12)
    k, tt = 0, t
    while tt < t + hold - .05:
        hd_to(tt, x + (6 if k % 2 == 0 else -6), y, d=.05, ease="none"); tt += .05; k += 1
    hd_to(tt, x, y, d=.05); hd_arm("L", 0, t + hold, .2); hd_arm("R", 0, t + hold, .2)
def a_sleep(t, hold, zz=0):
    hd_face(t, "sleep"); x, y = HD["s"][:2]
    hd_to(t, x, y, -12, 1.03, .97, .35, "power2.out"); hd_to(t + hold, x, y, 0, 1, 1, .3)
    zzz(zz, t + .1, hold)
def zzz(k, t, d):
    for i in range(3):
        tt = t + i * .3
        tl(f'tl.fromTo("#z{k}{i}",{{opacity:0,x:0,y:0,scale:.5}},{{opacity:1,x:{18+i*10},y:{-70-i*30},scale:1,transformOrigin:"50% 50%",duration:.6,ease:"power1.out",immediateRender:false}},{f(tt)}); tl.to("#z{k}{i}",{{opacity:0,duration:.25}},{f(min(t+d, tt+1.0))});')
def b_drum(t, hold, fast=True):
    st = .09 if fast else .14; k, tt = 0, t
    while tt < t + hold - st:
        barm("L", 50 if k % 2 == 0 else 18, tt, st, "power1.inOut"); barm("R", -18 if k % 2 == 0 else -50, tt, st, "power1.inOut"); tt += st; k += 1
    barm("L", 0, tt, .2); barm("R", 0, tt, .2)
    tl(f'tl.fromTo("#dhol",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:{st},yoyo:true,repeat:{max(1,int(hold/st)//2*2-1)},immediateRender:false}},{f(t)});')
def gust(t):
    tl(f'tl.fromTo("#gust",{{opacity:0,x:520}},{{opacity:1,x:120,duration:.35,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#gust",{{x:-700,opacity:0,duration:.8,ease:"power2.in"}},{f(t+.35)});')
def hug(t, hold):
    """Golu leans in and curls his trunk round Aloo (Aloo hops up out of the basket); hearts"""
    tl(f'tl.to("#lean",{{rotation:4,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(t)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(t+hold)});')
    trunk(38, t, .3, "power2.out"); trunk(-30, t + hold, .35, "power2.inOut")
    garm("R", -70, t + .05, .3); garm("R", 0, t + hold, .3, "power2.inOut")
    x, y = HD["s"][:2]
    hd_to(t + .05, AX - 8, AY_UP - 24, -12, d=.3, ease="back.out(2)"); hd_to(t + hold, AX, AY_UP, 0, d=.3)
    happy(t + .3, t + hold)
    for k in range(3):
        tt = t + .3 + k * .22
        tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(tt)}); tl.to("#ht{k}",{{opacity:0,duration:.25}},{f(tt+.9)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set(".heart",{opacity:0}); gsap.set(".zz",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#flyCal,#m-hat,#gust",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#mist",{{opacity:.85,y:0}},{{opacity:.25,y:-60,duration:8,ease:"sine.out"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.7}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.to(".lf",{{rotation:4,transformOrigin:"50% 100%",duration:{BEAT*2},yoyo:true,repeat:{int(DUR/BEAT/2)-1},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK (frame 1): Golu leans over the wobbling basket, card "आलू कहाँ?", Z z z rises; Aloo peeks (eyes only)
    tl(f'tl.set("#lean",{{rotation:5,svgOrigin:"0 0"}},0); tl.set("#g-trunk",{{rotation:20,svgOrigin:"0 -352"}},0); tl.set("#gwrap .pup",{{x:20,y:14}},0);')
    tl('tl.set("#wWhere",{opacity:1,scale:.92},0); tl.to("#wWhere",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:-16,y:6},0); tl.set(".mpup",{x:14,y:14},0);')
    hd_face(0, "sleep"); hd_to(0, AX, AY_PEEK, 0, d=.01)
    tl(f'tl.fromTo("#bkw",{{rotation:-3}},{{rotation:3,transformOrigin:"50% 100%",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},0);'); tl(f'tl.to("#bkw",{{rotation:0,duration:.15}},0.96);')
    zzz(0, 0.05, 2.2)
    word_out("wWhere", END("h2") + .1)
    mtalk("h2"); mlook(10, CUE["h2"], 18)
    tl(f'tl.fromTo("#rgolu",{{x:0}},{{x:14,duration:.25,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE["h2"])});')
    # Aloo POPS up yawning (whee face), waves
    p = T["pop"]
    hd_face(p, "wow"); hd_to(p, AX, AY_UP - 40, 0, .92, 1.1, .25, "back.out(2)"); hd_to(p + .25, AX, AY_UP, 0, 1, 1, .2, "power2.in"); hd_land(p + .45)
    hd_arm("L", 140, p + .05, .25); hd_arm("R", -140, p + .1, .25)      # big yawn stretch
    hd_arm("L", 0, p + .8, .3, "power2.inOut"); hd_arm("R", 0, p + .8, .3, "power2.inOut"); hd_face(p + .8, "smile")
    tl(f'tl.to("#lean",{{rotation:-5,svgOrigin:"0 0",duration:.18,ease:"back.out(2)"}},{f(p)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(p+.4)});')
    trunk(-70, p + .05, .25); look(16, p, -6); blook(-26, p, 4); mlook(8, p, 22)
    sparkle_at(0, p + .1)
    # "हा-हा! चलो, गाएँ!"
    c1 = CUE["c1"]
    happy(c1, c1 + .7); g_hop(c1 + .1, 20)
    card("wSing", c1 + .2, END("c1") + .15)
    garm("L", 110, c1 + .3, .25); garm("R", -110, c1 + .36, .25)
    trunk(-30, END("c1"), .3, "power2.inOut"); garm("L", 0, END("c1"), .3, "power2.inOut"); garm("R", 0, END("c1") + .06, .3, "power2.inOut")
    hd_wave(c1 + .4, 2); b_hop(c1 + .4, 26); bhappy(c1 + .3, END("c1"))
    # ===== HINDI VERSE
    v1 = CUE["v1"]
    cam(v1 - .1, 1.0, 540, 1300, .5)
    card("wTitle", v1, END("v1") + .1)
    look(22, v1, 6); g_nod(v1 + .5)
    tl(f'tl.to("#g-head",{{rotation:-6,svgOrigin:"0 -240",duration:.3,yoyo:true,repeat:1}},{f(v1+.2)});')
    hd_arm("L", 60, v1 + .9, .2); hd_arm("R", -60, v1 + .95, .2); hd_face(v1 + .9, "wow")       # shrug
    hd_arm("L", 0, END("v1"), .25); hd_arm("R", 0, END("v1"), .25)
    # v2 sleeping
    s = T["sleep"]
    card("wSleep", s - .2, CUE["v3"] - .05)
    a_sleep(CUE["v2"] + .2, CUE["v3"] - CUE["v2"] - .3, 1)
    blook(-30, CUE["v2"], 6); look(24, CUE["v2"], 12)
    # v3 shivering (wind gust from the right)
    w = T["wind"]
    gust(w)
    sh = T["shiver"]
    hd_face(w + .25, "wow")
    a_shiver(w + .35, END("v3") - w - .3)
    g_shiver(w + .4, .7); tl(f'tl.fromTo("#mbob",{{x:-4}},{{x:4,duration:.05,yoyo:true,repeat:11,immediateRender:false}},{f(w+.45)}); tl.to("#mbob",{{x:0,duration:.05}},{f(w+1.05)});')
    card("wShiver", sh - .2, CUE["v4"] - .05)
    tl(f'tl.set("#b-eyes",{{opacity:1}},{f(CUE["v3"])});')
    # v4 hug + laughing (kids sing; Golu acts)
    hgt = CUE["v4"]
    hug(hgt + .05, D["v4"] - .1)
    hd_face(hgt + .35, "happy"); hd_face(T["laugh"], "laugh")
    card("wLaugh", T["laugh"] - .2, CUE["v5"] - .05)
    # v5 + m0 dancing: Bunny drums fast, Aloo + Golu dance
    dr = T["drum"]
    b_drum(dr, END("m0") - dr + .1)
    hd_face(dr + .1, "happy")
    a_dance(dr + .3, END("m0") - dr - .3)
    card("wDance", T["dance"] - .2, END("m0") + .1)
    g_dance(T["dance"], END("m0") - T["dance"], arms=False)
    mtalk("m0"); mlook(10, CUE["m0"], 26)
    tl(f'tl.to("#m-all",{{rotation:12,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{max(1,int(D["m0"]/BEAT*2)//2*2-1)},ease:"sine.inOut"}},{f(CUE["m0"])});')
    hd_face(END("m0") + .1, "smile")
    # ===== ENGLISH VERSE (our own words; kids)
    e1 = CUE["e1"]
    cam(e1 - .1, 1.0, 540, 1300, .5)
    hd_wave(e1 + .2, 3); look(22, e1, 8)
    e2 = CUE["e2"]
    card("wSleep2", e2, T["e_shiver"] - .05, False)
    a_sleep(e2 + .1, T["e_shiver"] - e2 - .25, 2)
    gust(T["e_shiver"] - .3)
    card("wShiver2", T["e_shiver"], CUE["e3"] - .05, False)
    a_shiver(T["e_shiver"], END("e2") - T["e_shiver"])
    e3 = CUE["e3"]
    hug(e3 + .05, D["e3"] - .1); hd_face(e3 + .3, "laugh")
    card("wLaugh2", e3 + .3, CUE["e4"] - .05, False)
    e4 = CUE["e4"]
    card("wDance2", e4, T["cap"] + .2, False)
    b_drum(e4, D["e4"]); hd_face(e4 + .05, "happy"); a_dance(e4 + .05, D["e4"] - .15); g_dance(e4, D["e4"] - .1)
    cam(e4 + .3, 1.0, 540, 1300, .5)
    # "three!" → the brinjal's calyx pops off and lands on Mithu = hat #23
    cp = T["cap"]
    tl(f'tl.set("#calB",{{opacity:0}},{f(cp)});')
    fly("#flyCal", cp, CAL, HAT_W, 30, 180, 1.0, MS * 1.7, .75, mid=(430, 1060))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(1, T["hat"]); look(-20, cp + .2, -40); blook(-40, cp + .2, -30); mlook(6, cp, -16); tl(f'tl.to(".hpup",{{x:-10,y:-6,duration:.2}},{f(cp+.2)});')
    card("wHat", T["hat"], END("m1") + .1)
    mtalk("m1"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"], END("m1")); bhappy(CUE["m1"] + .1, END("m1")); hd_face(CUE["m1"], "laugh"); hd_face(END("m1"), "smile")
    tl(f'tl.to(".hpup",{{x:0,y:0,duration:.2}},{f(END("m1"))});'); look(10, END("m1"), 0)
    # ===== RECAP "चलो फिर से! करके दिखाओ!" — act each word; pills
    ag = CUE["r0"]
    card("wAgain", ag, CUE["r1a"] - .05)
    garm("L", 110, ag, .22); garm("R", -110, ag + .06, .22); g_hop(ag + .05, 24); garm("L", 0, END("r0"), .25); garm("R", 0, END("r0"), .25)
    acts = [("a", g_sleep), ("b", g_shiver), ("c", g_laugh), ("d", lambda t, h: g_dance(t, h))]
    for i, (sfx, act) in enumerate(acts):
        t1 = CUE["r1" + sfx]; t2 = CUE["r2" + sfx]; hold = END("r2" + sfx) - t1 + .05
        tl(f'tl.fromTo("#rc{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(t1-.02)});')
        tl(f'tl.fromTo("#rc{i}",{{scale:1}},{{scale:1.15,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t2)});')
        act(t1, hold)
        if sfx == "a": a_sleep(t1, hold, 3)
        elif sfx == "b": a_shiver(t1, hold)
        elif sfx == "c": hd_face(t1, "laugh"); hd_face(t1 + hold, "smile"); b_hop(t1, 30); bhappy(t1, t1 + hold)
        else: hd_face(t1, "happy"); a_dance(t1, hold); b_drum(t1, hold)
    re = END("r2d") + .2
    tl(f'tl.to(".pill",{{opacity:0,scale:.6,duration:.2,ease:"power2.in"}},{f(re)});'); hd_face(re, "smile")
    # ===== VIEWER: dance with us!
    y0 = CUE["y1"]
    cam(y0 - .15, 1.0, 540, 1300, .5)
    look(0, y0, 6); blook(-20, y0, 0)
    card("wYou", y0, T["bye"] - .05)
    dt = END("y1") - .1
    g_dance(dt, T["bye"] - .15 - dt); a_dance(dt, T["bye"] - .15 - dt); b_drum(dt, T["bye"] - .15 - dt, False)
    happy(CUE["y2"], T["bye"] - .1)
    # ===== BYE + Mithu bows: the calyx goes back to its brinjal; Aloo yawns and burrows back; loop
    by = T["bye"]
    cam(by - .1, 1.0, 540, 1300, .45)
    word_in("wBye", by); word_out("wBye", T["loop"])
    happy(by + .05, END("g1") + .2)
    tl(f'tl.to("#g-trunk",{{rotation:-80,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    barm("R", -120, by + .1, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    hd_wave(by + .15, 3)
    mtalk("m2"); m2 = CUE["m2"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(m2+.3)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(m2+.55)});')
    fly("#flyCal", m2 + .55, HAT_W, CAL, 180, 30, MS * 1.7, 1.0, .6, mid=(430, 1080))
    tl(f'tl.set("#calB",{{opacity:1}},{f(m2+1.15)});')
    lp = T["loop"]
    hd_face(lp - .5, "wow"); hd_arm("L", 140, lp - .5, .25); hd_arm("R", -140, lp - .45, .25)   # yawn
    hd_arm("L", 0, lp - .1, .2); hd_arm("R", 0, lp - .1, .2)
    hd_face(lp, "sleep"); hd_to(lp, AX, AY_PEEK, 0, d=.35, ease="power2.in")
    tl(f'tl.to("#lean",{{rotation:5,x:0,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(lp)}); tl.to("#g-trunk",{{rotation:20,svgOrigin:"0 -352",duration:.4}},{f(lp)});')
    look(20, lp, 14); blook(-16, lp, 6); mlook(14, lp, 14)
    zzz(4, lp + .3, DUR - lp)
    word_in("wWhere", DUR - .5, False)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, vv in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = vv
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["bunny"], "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

def zz_group(k, x, y):
    return (f'<g transform="translate({x},{y})">' + "".join(
        f'<g id="z{k}{i}" class="zz"><text x="{i*6}" y="0" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="{64+i*16}" fill="#5c6bc0" stroke="#fff" stroke-width="8" paint-order="stroke">z</text></g>'
        for i in range(3)) + '</g>')

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff6d8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1700 + (i*53)%240}" rx="{4+(i%3)*3}" ry="3" fill="#ffffff" opacity=".55"/>' for i in range(30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#ffffff" opacity=".45"/>' for i in range(24))
    tufts = "".join(f'<path class="lf" d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#7fb05a" stroke-width="5" stroke-linecap="round"/>' for x, y in ((150, 1790), (400, 1830), (640, 1780), (880, 1800), (1010, 1880), (700, 1880)))
    conf = '<rect class="conf" id="cf0" x="-9" y="-5" width="18" height="10" rx="3" fill="#ffc51c"/>'
    gust_svg = ('<g id="gust">' + "".join(f'<path d="M{620+i*20},{1480+i*70} q-120,-40 -240,0 q-60,20 -20,50" stroke="#ffffff" stroke-width="{12-i*2}" fill="none" stroke-linecap="round" opacity=".9"/>' for i in range(3))
                + "".join(f'<circle cx="{520+i*90}" cy="{1460+(i*37)%160}" r="7" fill="#ffffff"/>' for i in range(5)) + '</g>')
    hearts = "".join(heart(k, x, 1500) for k, x in enumerate((400, 470, 540)))
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a4a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    hd = f'<g clip-path="url(#aClip)"><g id="hd" transform="{hd_tf(AX, AY_HID)}">{aloo()}</g></g>'
    flyCal = f'<g id="flyCal" transform="{tfr(*CAL)}"><g filter="url(#f3d)">{CALYX}</g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter><filter id="fblurM" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<clipPath id="aClip"><rect x="0" y="-400" width="1080" height="{RIM + 30 + 400}"/></clipPath></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(905,790) scale(.5)"><circle id="sunglow" r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
{cloud("cl0", 140, 760, .8)}{cloud("cl1", 700, 900, .6)}{cloud("cl2", 420, 990, .45)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1390" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1410" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1170" width="1080" height="260" fill="url(#gHaze)" opacity=".5"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
<g>{motes}</g>
{hut()}
{fence()}
{bed()}
<g id="mist" filter="url(#fblurM)"><ellipse cx="300" cy="1480" rx="420" ry="40" fill="#ffffff" opacity=".7"/><ellipse cx="850" cy="1440" rx="380" ry="34" fill="#ffffff" opacity=".6"/></g>
{frost}{tufts}
{mithu}
{crate()}
{bunny}
<g id="bkw">{basket_back()}{hd}{basket_front()}</g>
{golu}
{gust_svg}
{hearts}
{zz_group(0, AX+40, RIM-40)}{zz_group(1, AX+40, RIM-150)}{zz_group(2, AX+40, RIM-150)}{zz_group(3, AX+40, RIM-150)}{zz_group(4, AX+40, RIM-40)}
{sparkle("sp0", AX, RIM-120, 1.0)}{sparkle("sp1", HAT_W[0], HAT_W[1]-20, 1.0)}
{flyCal}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#dcebfa}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:404px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.85);border-radius:48px;padding:6px 36px 8px}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:76px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.recap{position:absolute;left:40px;top:430px;width:880px;display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:14px}
.pill{background:rgba(255,255,255,.95);border-radius:30px;padding:14px 6px 12px;text-align:center;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.pill .dot{width:30px;height:30px;border-radius:15px;margin:0 auto 4px}
.pill .ph{font-size:62px;font-weight:800;line-height:1.15}
.pill .pe{font-size:42px;font-weight:800;color:#1565c0;line-height:1.05}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 760 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
