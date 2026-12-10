"""Golu & Dost Ep 29 — गोलू की कहानियाँ #8: फिर से कोशिश करो | Try Again (soft-3D glossy).
Golu's frosty winter MEADOW (mango tree left with Mithu on a branch, fence right with Oonie behind it, Bunny on a stump).
Golu tosses his kite — it flops on his head (धप्प!), falls again; Bunny asks, waits, zooms — it flips over her ears;
Golu sits "मुझसे नहीं होगा…"; Oonie names the feeling "मुश्किल लग रहा है ना?" → "फिर से कोशिश करो!" → breeze;
team launch (Bunny holds, Golu "अब!") → it flies; the kite's yellow tail bow lands on Mithu (hat #22); lesson; viewer; loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/golu_pipeline")
import oonie as O
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + his Ep20 winter clothes (cap, sweater, sleeves, yellow mittens) — scarf + yellow knot on top
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

defs = ns["defs"] + F3D + O.DEFS + "".join([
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
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gCanopy", [(0, "#a8e88a"), (.55, "#4fae5a"), (1, "#2c7a3e")], "38%", "30%", "75%"),
    rg("gSpool", [(0, "#f6c98e"), (.6, "#c98a4e"), (1, "#8a5a30")], "38%", "30%", "75%"),
    rg("gStumpTop", [(0, "#f3d6a6"), (1, "#c99a62")], "50%", "50%", "60%"),
    lg("gSkyM", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#f3f7ff")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGrass", [(0, "#cfe8b4"), (.5, "#a9d48c"), (1, "#8cc070")]),
    lg("gBark", [(0, "#a8744a"), (1, "#7a4e2e")], 1, 0),
    lg("gWood", [(0, "#e2b07a"), (1, "#b07a4a")]),
])

# ---- layout (WORLD coords inside the zoomed world group)
Z, X0, Y0 = 1.2, 100, 330
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
GX, GY, GS = 400, 1730, .74                  # Golu, centre-left
BUN = (640, 1658); BS = .5                   # Bunny on a tree stump (face clears the caption zone)
OX, OY, OS = 765, 1725, .5                   # Oonie behind the fence (feet at OY); head centre at OY-370*OS
MI = (300, 1176); MS = .7                    # Mithu on the mango-tree branch
HAT_W = (MI[0] + 14 * MS, MI[1] - 252 * MS)
TR = -35                                      # trunk angle while holding the string
def g_local(x, y): return GX + x * GS, GY + y * GS
def trunk_tip(r):
    a = math.radians(r); vx, vy = 70, 90
    return g_local(vx * math.cos(a) - vy * math.sin(a), -352 + vx * math.sin(a) + vy * math.cos(a))
SPOOL = trunk_tip(TR)
# kite poses (x, y, rot, scale) — kite local origin = its cross point
K_TOSS = (560, 1190, -14, .42)
K_HEAD = (402, 1286, 6, .42)
K_GROUND = (560, 1700, 76, .36)
K_BHOLD = (BUN[0] + 72, 1405, 10, .36)
K_RIGHT = (1180, 1420, 18, .38)
K_EARS = (BUN[0] + 6, 1492, -22, .36)
K_FLY = (905, 990, 12, .44)
K_MID = (800, 1140, 6, .42)
def bow_world(k):                                   # world point of the yellow tail bow (kite-local -8,236)
    x, y, r, s = k; a = math.radians(r)
    return x + s * (-8 * math.cos(a) - 236 * math.sin(a)), y + s * (-8 * math.sin(a) + 236 * math.cos(a))

WORDS = [
    ("wFly", "पतंग उड़ेगी?", "Will it fly?", "#e65100"),
    ("wOops", "उफ़!", "Oops!", "#d84a00"),
    ("wQuick", "जल्दी-जल्दी!", "Quick-quick!", "#c2185b"),
    ("wCant", "मुझसे नहीं होगा…", "I can't do it…", "#5c6bc0"),
    ("wHard", "मुश्किल है?", "Feels hard?", "#6a1fc2"),
    ("wTry", "फिर से कोशिश करो!", "Try again!", "#2e7d32"),
    ("wSlow", "धीरे-धीरे", "Slowly, slowly", "#00788a"),
    ("wAgain", "फिर से कोशिश!", "Trying again!", "#2e7d32"),
    ("wNow", "अब!", "Now!", "#e65100"),
    ("wFlying", "उड़ गई!", "It's flying!", "#1e64d0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32"),
    ("wWell", "शाबाश!", "Well done!", "#c2185b"),
    ("wThanks", "धन्यवाद!", "Thank you!", "#6a1fc2"),
    ("wMoral", "नहीं हुआ? फिर से कोशिश करो!", "Didn't work? Try again!", "#2e7d32"),
    ("wYou", "तुम भी?", "You too?", "#e65100"),
    ("wYes", "हाँ!", "Yes!", "#2e7d32"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #8 · Golu\'s Stories</div>'
    for i, hi, en, hc in WORDS:
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    return w

# ---------------- props ----------------
def kite(s=1.0):
    """Ep27 kite design (pink/sky/yellow quarters, bowed tail); yellow tail bow has id kbow (it becomes Mithu's hat)."""
    bows = ""
    for j, (x, y, c) in enumerate(((-8, 236, "#ffd23f"), (22, 296, "#4fc3f7"), (-6, 352, "#ff5e7e"))):
        bid = ' id="kbow"' if j == 0 else ''
        bows += f'<g{bid} transform="translate({x},{y})"><path d="M0,0 l-22,-12 l0,24z M0,0 l22,-12 l0,24z" fill="{c}"/><circle r="6" fill="{c}"/></g>'
    return (f'<g transform="scale({s})">'
            '<g id="ktail"><path d="M0,170 C-30,220 30,250 0,300 C-26,340 20,360 -4,392" stroke="#8a6fb0" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'{bows}</g>'
            '<path d="M0,-150 L110,0 L0,0Z" fill="#4fc3f7"/><path d="M0,-150 L-110,0 L0,0Z" fill="#ff5e7e"/>'
            '<path d="M-110,0 L0,170 L0,0Z" fill="#ffd23f"/><path d="M110,0 L0,170 L0,0Z" fill="#ff8fb3"/>'
            '<path d="M0,-150 L0,170 M-110,0 L110,0" stroke="#b07a52" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M-14,-118 L-70,-20" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".5"/>'
            '<circle r="12" fill="#b07a52"/></g>')
BOW = '<path d="M0,0 l-22,-12 l0,24z M0,0 l22,-12 l0,24z" fill="#ffd23f"/><circle r="7" fill="#f5b800"/><path d="M-18,-6 l-6,-3" stroke="#fff6c0" stroke-width="4" stroke-linecap="round"/>'
HAT = f'<g id="m-hat"><g transform="translate(16,-250) rotate(-12) scale(1.9)">{BOW}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
# wooden spool फिरकी at Golu's trunk tip (inside #g-trunk, hidden until try 3)
SPOOL_SVG = ('<g id="g-spool" opacity="0"><g transform="translate(80,-256) scale(.72)"><rect x="-24" y="-16" width="48" height="32" rx="10" fill="url(#gSpool)"/>'
             '<rect x="-16" y="-12" width="32" height="24" rx="6" fill="#fffaf0"/><path d="M-14,-6 h28 M-14,0 h28 M-14,6 h28" stroke="#e6dccb" stroke-width="2"/>'
             '<rect x="-30" y="-20" width="8" height="40" rx="4" fill="#a8693a"/><rect x="22" y="-20" width="8" height="40" rx="4" fill="#a8693a"/></g></g>')
TRUNK_END = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'
assert TRUNK_END in GOLU
GOLU = GOLU.replace(TRUNK_END, TRUNK_END + SPOOL_SVG, 1)
# Ep26 orange scarf tail + glow
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)

def mango_tree():
    x = 190
    canopy = "".join(f'<circle cx="{x+dx}" cy="{1060+dy}" r="{r}" fill="url(#gCanopy)"/>' for dx, dy, r in
                     [(-120, 60, 120), (110, 50, 125), (0, -40, 150), (-60, 120, 110), (80, 130, 105), (0, 80, 130)])
    frost = "".join(f'<path d="M{x+dx-40},{1060+dy-r+14} q40,-22 80,0" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".75"/>'
                    for dx, dy, r in [(-120, 60, 120), (110, 50, 125), (0, -40, 150)])
    mangos = "".join(f'<ellipse cx="{x+dx}" cy="{1060+dy}" rx="16" ry="21" fill="#7cc24a" transform="rotate(-18 {x+dx} {1060+dy})"/>' for dx, dy in ((-130, 150), (60, 170)))
    return (f'<g id="tree"><ellipse cx="{x}" cy="1660" rx="150" ry="20" fill="#3a5a2a" opacity=".22"/>'
            f'<path d="M{x-40},1660 C{x-30},1500 {x-30},1350 {x-20},1180 L{x+24},1180 C{x+30},1350 {x+36},1500 {x+52},1660Z" fill="url(#gBark)"/>'
            f'<path d="M{x+10},1300 C{x+60},1260 {x+110},1230 {MI[0]+40},1196" stroke="url(#gBark)" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'{canopy}{frost}{mangos}</g>')

def fence():
    x0, x1 = 560, 1010
    posts = "".join(f'<rect x="{x-10}" y="1628" width="20" height="96" rx="8" fill="url(#gWood)"/><path d="M{x-10},1634 q10,-10 20,0" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>' for x in range(x0 + 10, x1, 72))
    rails = f'<rect x="{x0}" y="1652" width="{x1-x0}" height="16" rx="7" fill="url(#gWood)"/><rect x="{x0}" y="1690" width="{x1-x0}" height="16" rx="7" fill="url(#gWood)"/>'
    return f'<g id="fence"><ellipse cx="{(x0+x1)/2}" cy="1724" rx="{(x1-x0)/2+30}" ry="12" fill="#3a5a2a" opacity=".18"/>{rails}{posts}</g>'

def stump():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+70}" rx="92" ry="15" fill="#3a5a2a" opacity=".22"/>'
            f'<path d="M{x-62},{y} L{x-70},{y+66} Q{x},{y+80} {x+70},{y+66} L{x+62},{y}Z" fill="url(#gBark)"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="62" ry="18" fill="url(#gStumpTop)"/><ellipse cx="{x}" cy="{y}" rx="34" ry="9" fill="none" stroke="#b0844e" stroke-width="3"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="16" ry="4" fill="none" stroke="#b0844e" stroke-width="3"/></g>')

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'

# ---------------- timeline helpers ----------------
J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def bhappy(t0, t1):
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-happy",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-happy",{{opacity:0}},{f(t1)});')
def lhappy(t0, t1):
    tl(f'tl.set("#l-eyes",{{opacity:0}},{f(t0)}); tl.set("#l-happy",{{opacity:1}},{f(t0)}); tl.set("#l-eyes",{{opacity:1}},{f(t1)}); tl.set("#l-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def llook(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.25,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def garm(side, rot, t, d=.25, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_nod(t): tl(f'tl.fromTo("#g-head",{{y:0}},{{y:14,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def l_ears(t, a, d=.35):   # positive a = droop, negative = perk up
    tl(f'tl.to("#l-earL",{{rotation:{-a},svgOrigin:"-96 -8",duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#l-earR",{{rotation:{a},svgOrigin:"96 -8",duration:{d+.06},ease:"power2.out"}},{f(t+.07)});')
def l_earwave(t, n=3):
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:-48,svgOrigin:"96 -8",duration:.2,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    """zoom by s keeping WORLD point (px,py) fixed on screen; clamped so no blank edge shows"""
    px, py = SC(px, py)
    x = min(0, max(1080 * (1 - s), px * (1 - s))); y = min(0, max(1920 * (1 - s), py * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x:.1f},y:{y:.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
KS = {"s": K_TOSS}
def k_to(t, k, d=.4, ease="power2.inOut", mid=None, e1="power2.out", e2="power2.in"):
    """kite moves ONLY by attr-transform tweens on #kite (state tracked); optional mid point = arc"""
    a = KS["s"]
    if mid:
        tl(f'tl.fromTo("#kite",{{attr:{{transform:"{tfr(*a)}"}}}},{{attr:{{transform:"{tfr(*mid)}"}},duration:{d/2},ease:"{e1}",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#kite",{{attr:{{transform:"{tfr(*mid)}"}}}},{{attr:{{transform:"{tfr(*k)}"}},duration:{d/2},ease:"{e2}",immediateRender:false}},{f(t+d/2)});')
    else:
        tl(f'tl.fromTo("#kite",{{attr:{{transform:"{tfr(*a)}"}}}},{{attr:{{transform:"{tfr(*k)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    KS["s"] = k
def sd(kx, ky):
    sx, sy = SPOOL; cx, cy = (sx + kx) / 2 + 30, (sy + ky) / 2 + 50
    return f"M{sx:.1f},{sy:.1f} Q{cx:.1f},{cy:.1f} {kx:.1f},{ky:.1f}"
def s_to(t, k0, k1, d, ease="power2.inOut"):
    tl(f'tl.fromTo("#kstring",{{attr:{{d:"{sd(k0[0], k0[1])}"}}}},{{attr:{{d:"{sd(k1[0], k1[1])}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, mid=None, hide=True):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 150)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')
HOOK = dict(gy=-16, gsy=1.05, tr=-62, al=100, ar=-100)
def g_pose_hook(t, d=.35, ease="power2.out", instant=False):
    if instant:
        tl(f'tl.set("#gsq",{{y:{HOOK["gy"]},scaleY:{HOOK["gsy"]},scaleX:.98,svgOrigin:"0 0"}},{f(t)}); tl.set("#g-trunk",{{rotation:{HOOK["tr"]},svgOrigin:"0 -352"}},{f(t)});')
        tl(f'tl.set("#g-armL",{{rotation:{HOOK["al"]},svgOrigin:"-128 -226"}},{f(t)}); tl.set("#g-armR",{{rotation:{HOOK["ar"]},svgOrigin:"128 -226"}},{f(t)}); tl.set("#gwrap .pup",{{x:16,y:-24}},{f(t)});')
        return
    tl(f'tl.to("#gsq",{{y:{HOOK["gy"]},scaleY:{HOOK["gsy"]},scaleX:.98,svgOrigin:"0 0",duration:{d},ease:"{ease}"}},{f(t)});')
    trunk(HOOK["tr"], t, d, ease); garm("L", HOOK["al"], t, d, ease); garm("R", HOOK["ar"], t + .05, d, ease); look(16, t, -24)
def worry(t, on):
    tl(f'tl.set("#g-worry",{{opacity:{1 if on else 0}}},{f(t)}); tl.set("#g-brow",{{opacity:{0 if on else 1}}},{f(t)}); tl.set("#g-frown",{{opacity:{1 if on else 0}}},{f(t)}); tl.set("#g-smile",{{opacity:{0 if on else 1}}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#flyBow,#m-hat,#speedv,#dhap,#kstring,#wind",{opacity:0}); gsap.set("#roonie",{y:420});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#l-head",{{rotation:2.5,svgOrigin:"0 60",duration:{BEAT*2},yoyo:true,repeat:{int(nb/2)-1},ease:"sine.inOut"}},0.3);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.7}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-60,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK (frame 1): Golu has just tossed the kite up; card "पतंग उड़ेगी?"
    g_pose_hook(0, instant=True)
    tl('tl.set("#wFly",{opacity:1,scale:.92},0); tl.to("#wFly",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:-14,y:-14},0); tl.set(".mpup",{x:14,y:-6},0); tl.set(".lpup",{x:-14,y:-8},0);')
    fl = T["flop"]
    k_to(0.05, (K_TOSS[0] + 10, K_TOSS[1] - 70, -4, .42), fl - .55, "power2.out")          # rises a little…
    k_to(fl - .5, K_HEAD, .5, "power2.in")                                                    # …flops onto his head
    look(10, fl - .5, -34)
    word_out("wFly", fl - .2)
    tl(f'tl.to("#gsq",{{y:22,scaleY:.88,scaleX:1.08,svgOrigin:"0 0",duration:.1,ease:"power2.in"}},{f(fl-.02)}); tl.to("#gsq",{{y:0,scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.35,ease:"back.out(2.5)"}},{f(fl+.1)});')
    garm("L", 20, fl, .2); garm("R", -20, fl + .05, .2); trunk(-30, fl, .25)
    tl(f'tl.fromTo("#dhap",{{opacity:1,scale:.4}},{{opacity:1,scale:1.1,transformOrigin:"50% 50%",duration:.18,ease:"back.out(3)",immediateRender:false}},{f(fl+.02)}); tl.to("#dhap",{{opacity:0,duration:.2}},{f(fl+.6)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(fl+.02)});')
    happy(fl + .1, CUE["g1"] - .05)                                         # Golu giggles at himself
    mtalk("h2"); mlook(8, CUE["h2"], 18)
    tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:3}},{f(CUE["h2"])});')   # Mithu admires the "hat"
    blook(-20, fl, -10); bhappy(CUE["h2"], END("h2")); llook(-20, fl, -10)
    # ===== try 1 over: kite slides off to the grass
    sl = T["slide"]
    card("wOops", sl, END("g1") + .1)
    k_to(sl + .15, K_GROUND, .55, mid=(520, 1500, 40, .4))
    look(18, sl + .2, 26); g_nod(sl + .1)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(sl)});')
    # ===== try 2: Bunny asks, waits, Golu nods, she zooms
    ak = T["ask"]
    card("wQuick", ak, T["dash"] + .2)
    barm("R", -120, ak, .2); blook(-24, ak, 0); look(26, ak, 0)
    g_nod(T["nod"]); g_nod(T["nod"] + .35); happy(T["nod"], T["nod"] + .6)
    k_to(T["nod"] + .1, K_BHOLD, .4, mid=(600, 1480, 30, .38))
    barm("R", 0, T["nod"] + .1, .15); barm("L", 120, T["nod"] + .3, .18); barm("R", -120, T["nod"] + .32, .18)
    da = T["dash"]
    dx = (1180 - BUN[0]) / BS
    tl(f'tl.to("#dbunny",{{x:{dx:.0f},duration:.22,ease:"power3.in"}},{f(da)});')
    k_to(da, K_RIGHT, .22, "power3.in")
    tl(f'tl.set("#speedv",{{opacity:1}},{f(da)}); tl.to("#speedv",{{opacity:0,duration:.25}},{f(da+.25)});')
    look(30, da, 0)
    bk = T["back"]
    tl(f'tl.fromTo("#dbunny",{{x:{dx:.0f}}},{{x:0,duration:.3,ease:"power3.out",immediateRender:false}},{f(bk)});')
    k_to(bk, (K_RIGHT[0], 1250, 140, .36), .3, "power2.out")
    k_to(T["flip"] - .05, K_EARS, .3, "power2.in")
    tl(f'tl.fromTo("#rbunny",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(T["flip"]+.22)});')
    barm("L", 0, T["flip"], .2); barm("R", 0, T["flip"] + .04, .2)
    bhappy(CUE["b2"] + .2, END("b2")); look(26, T["flip"], -6)
    # ===== feeling: Golu sits, "मुझसे नहीं होगा…"
    st = T["sit"]
    k_to(st, K_GROUND, .5, mid=(600, 1460, 40, .38))
    tl(f'tl.to("#gsq",{{y:34,scaleY:.84,scaleX:1.1,svgOrigin:"0 0",duration:.3,ease:"power2.in"}},{f(st)});')
    worry(st + .1, True); look(14, st + .1, 30); trunk(-8, st + .1, .4, "power2.inOut")
    tl(f'tl.to("#g-ear",{{rotation:14,svgOrigin:"-90 -380",duration:.4,ease:"power2.out"}},{f(st+.1)}); tl.to("#g-ear2",{{rotation:-14,svgOrigin:"90 -380",duration:.45,ease:"power2.out"}},{f(st+.17)});')
    card("wCant", CUE["g2"], END("g2") + .25, False)
    cam(st, 1.18, GX, 1450, .7)
    blook(-26, st, 6); llook(-26, st, 6)
    # ===== Oonie pops up behind the fence
    on = T["oon"]
    cam(on, 1.0, 540, 1300, .5)
    tl(f'tl.fromTo("#roonie",{{y:420}},{{y:-20,duration:.35,ease:"back.out(1.8)",immediateRender:false}},{f(on)}); tl.to("#roonie",{{y:0,duration:.2}},{f(on+.35)});')
    l_ears(on + .2, -14); llook(-30, on + .3, 0); look(-28 + 50, on + .3, 0); look(30, on + .3, 4)
    tl(f'tl.to("#l-head",{{rotation:-8,svgOrigin:"0 60",duration:.3}},{f(CUE["o1"])});')
    card("wHard", CUE["o1"], END("o1") + .1)
    tl(f'tl.to("#g-ear",{{rotation:0,svgOrigin:"-90 -380",duration:.4}},{f(END("o1"))}); tl.to("#g-ear2",{{rotation:0,svgOrigin:"90 -380",duration:.45}},{f(END("o1")+.06)});')
    g_nod(END("o1") - .1)
    tr = T["try"]
    card("wTry", tr, END("k1") + .15)
    l_earwave(tr, 2); lhappy(END("o2") - .2, CUE["k1"] + .6)
    bunny_cheer(CUE["k1"], .7); b_hop(CUE["k1"], 26)
    tl(f'tl.fromTo("#wTry .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["k1"])});')
    # ===== breeze
    br = T["breeze"]
    card("wSlow", br, END("o3") + .1)
    tl(f'tl.fromTo("#wind",{{opacity:0,x:-300}},{{opacity:1,x:0,duration:.6,ease:"power2.out",immediateRender:false}},{f(br)}); tl.to("#wind",{{x:420,opacity:0,duration:1.2,ease:"power1.in"}},{f(br+1.4)});')
    for i in range(3): tl(f'tl.fromTo("#lf{i}",{{rotation:0}},{{rotation:{200+90*i},transformOrigin:"50% 50%",duration:2.4,ease:"none",immediateRender:false}},{f(br)});')
    tl(f'tl.fromTo(".tuft",{{rotation:0}},{{rotation:14,transformOrigin:"50% 100%",duration:.4,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(br)});')
    llook(30, br + .2, -20); look(30, br + .2, -30); worry(br + .3, False); tl(f'tl.set("#g-frown",{{opacity:0}},{f(br+.3)});')
    # ===== try 3: Bunny holds the kite high and waits
    hd = T["hold"]
    k_to(hd + .1, K_BHOLD, .45, mid=(600, 1500, 40, .38))
    barm("L", 120, hd + .3, .2); barm("R", -120, hd + .36, .2); blook(-26, hd, -4)
    sn = T["stand"]
    tl(f'tl.to("#gsq",{{y:0,scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.4,ease:"back.out(2)"}},{f(sn)});')
    trunk(TR, sn + .3, .35); look(30, sn + .3, -14); g_hop(sn + .05, 18)
    tl(f'tl.fromTo("#g-spool",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(T["spool"])});')
    tl(f'tl.set("#kstring",{{attr:{{d:"{sd(K_BHOLD[0], K_BHOLD[1])}"}}}},{f(T["spool"])}); tl.fromTo("#kstring",{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},{f(T["spool"]+.15)});')
    garm("L", 40, sn + .3, .3); garm("R", -40, sn + .35, .3)
    la = T["launch"]
    card("wAgain", sn + .1, CUE["g3b"] - .05)
    card("wNow", CUE["g3b"], la + .7)
    barm("L", 150, la - .05, .12); barm("R", -150, la - .02, .12); b_hop(la, 30)
    mid = (760, 1210)
    k_to(la, K_FLY, 1.1, mid=(mid[0], mid[1], 20, .42), e1="power1.out", e2="sine.out")
    s_to(la, K_BHOLD, mid, .55, "power1.out"); s_to(la + .55, mid, K_FLY, .55, "sine.out")
    barm("L", 0, la + .5, .3, "power2.inOut"); barm("R", 0, la + .55, .3, "power2.inOut")
    blook(30, la, -40); llook(30, la, -40); mlook(18, la, -6); look(34, la, -40)
    fy = T["fly"]
    # gentle flight sway until the loop (inner wrapper only — string end stays on the kite)
    n = int((T["loop"] - fy) / .8)
    tl(f'tl.fromTo("#ksway",{{rotation:-5,y:0}},{{rotation:6,y:-12,transformOrigin:"50% 30%",duration:.8,yoyo:true,repeat:{max(1,n-1)},ease:"sine.inOut",immediateRender:false}},{f(fy)});')
    tl(f'tl.to("#ksway",{{rotation:0,y:0,duration:.3}},{f(fy+.8*max(2,n))});')
    card("wFlying", CUE["g4"], END("k2") + .15)
    happy(CUE["g4"], END("k2")); g_hop(CUE["g4"] + .1, 20); g_hop(CUE["g4"] + .6, 16)
    bhappy(CUE["g4"] + .1, END("k2")); bunny_cheer(CUE["g4"] + .2, .9); lhappy(CUE["g4"] + .2, END("k2")); l_earwave(CUE["k2"], 2)
    sparkle_at(0, CUE["g4"] + .05); sparkle_at(1, CUE["k2"] + .1)
    # ===== the yellow tail bow pops off → Mithu's hat #22
    bw = T["bow"]; bwx, bwy = bow_world(K_FLY)
    tl(f'tl.set("#kbow",{{opacity:0}},{f(bw)});')
    fly("#flyBow", bw, (bwx, bwy), HAT_W, 0, -12, .44, MS * 1.9, .75, mid=(600, 940))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(2, T["hat"]); look(-20, bw + .2, -40); blook(-36, bw + .2, -30); llook(-36, bw + .2, -30); mlook(6, bw, -16)
    card("wHat", T["hat"], END("m2") + .1)
    mtalk("m2"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m2"])});')
    happy(CUE["m2"], END("m2")); bhappy(CUE["m2"] + .1, END("m2"))
    # ===== Bunny: शाबाश; Golu thanks Oonie
    card("wWell", CUE["b3"], END("b3") + .1)
    blook(-30, CUE["b3"], 0); look(26, CUE["b3"], 0); b_hop(CUE["b3"] + .1, 30); bunny_cheer(CUE["b3"], .6)
    card("wThanks", CUE["g5"], END("g5") + .15)
    look(30, CUE["g5"], 4); llook(-30, CUE["g5"], 0); g_nod(CUE["g5"] + .3); garm("L", 110, CUE["g5"] + .1, .25); garm("L", 40, END("g5"), .3, "power2.inOut")
    tl(f'tl.set("#l-blush",{{opacity:1}},{f(CUE["g5"]+.6)}); tl.set("#l-blush",{{opacity:0}},{f(END("g5")+.8)});')
    lhappy(CUE["g5"] + .6, END("g5") + .5); l_earwave(CUE["g5"] + .7, 2)
    # ===== LESSON
    m = T["lesson"]
    card("wMoral", m, END("l2") + .2)
    look(4, m, 6); g_nod(m + .3); g_nod(CUE["l2"] + .2)
    tl(f'tl.fromTo("#wMoral .en",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    sparkle_at(3, CUE["l2"] + .1); blook(-10, m, 8); llook(-16, m, 8); mlook(10, m, 10)
    # ===== VIEWER
    y0 = T["you"]
    look(0, y0, 8); card("wYou", y0, T["pause"] + .5)
    garm("R", -100, y0 + .1, .25); garm("R", -40, END("y1") + .2, .3, "power2.inOut")
    card("wYes", CUE["y2"], END("y2") + .15)
    happy(CUE["y2"], END("y2")); g_hop(CUE["y2"] + .1, 22); garm("L", 110, CUE["y2"], .2); garm("L", 40, END("y2"), .3, "power2.inOut")
    # ===== BYE + Mithu bows: the bow goes back to the kite; the kite drifts down into the hook pose; loop
    by = T["bye"]
    cam(by - .1, 1.0, 540, 1300, .45)
    word_in("wBye", by); word_out("wBye", T["loop"])
    happy(by + .05, END("e1") + .2)
    garm("R", -120, by + .05, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.15,yoyo:true,repeat:3}},{f(by+.25)});'); garm("R", -40, by + .9, .25, "power2.inOut")
    barm("R", -120, by + .1, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    l_earwave(by + .1, 3)
    mtalk("e2"); bb = T["bowback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bb)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bb+.25)});')
    fly("#flyBow", bb + .25, HAT_W, bow_world(K_FLY), -12, 0, MS * 1.9, .44, .7, mid=(600, 940))
    tl(f'tl.set("#kbow",{{opacity:1}},{f(bb+.95)});')
    lp = T["loop"]
    # kite floats down to the hook pose; string fades as Golu catches it; Golu back to the hook pose
    k_to(lp - .35, K_TOSS, .85, mid=K_MID, e1="sine.inOut", e2="power2.out")
    s_to(lp - .35, K_FLY, (K_MID[0], K_MID[1]), .42, "sine.inOut"); s_to(lp + .07, (K_MID[0], K_MID[1]), (K_TOSS[0], K_TOSS[1]), .43, "power2.out")
    tl(f'tl.to("#kstring",{{opacity:0,duration:.25}},{f(lp+.3)}); tl.to("#g-spool",{{opacity:0,duration:.2}},{f(lp+.3)});')
    g_pose_hook(lp + .1, .4, "power2.inOut")
    blook(-14, lp, -14); llook(-14, lp, -8); mlook(14, lp, -6)
    word_in("wFly", DUR - .55, False)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.7)});')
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
    bun = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]          # Bunny joins the kids' chorus
    lipsync(bun, "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])
    oon = [max(a, b) for a, b in zip(lips["nar"], [0, 0] + lips["kids"][:-2])]
    lipsync(oon, "#l-mouth", "#l-smile", "0 82", [0, .55, .8, 1.05])

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff6d8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1700 + (i*53)%240}" rx="{4+(i%3)*3}" ry="3" fill="#ffffff" opacity=".6"/>' for i in range(30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#ffffff" opacity=".5"/>' for i in range(24))
    tufts = "".join(f'<g class="tuft"><path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#7fb862" stroke-width="5" stroke-linecap="round"/></g>' for x, y in ((150, 1790), (520, 1830), (560, 1760), (880, 1790), (980, 1860), (700, 1880), (260, 1720)))
    flowers = "".join(f'<g transform="translate({x},{y})"><circle r="7" fill="{c}"/><circle cx="-8" cy="4" r="6" fill="{c}"/><circle cx="8" cy="4" r="6" fill="{c}"/><circle cy="2" r="4" fill="#fff3a3"/></g>' for x, y, c in ((230, 1760, "#ff9ec4"), (600, 1790, "#c9a8ff"), (930, 1760, "#ff9ec4"), (330, 1850, "#ffd23f")))
    wind = ('<g id="wind">' + "".join(f'<path d="M{x},{y} q60,-40 120,0 t120,0 q40,-30 10,-50" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".85"/>' for x, y in ((180, 1160), (420, 1260), (260, 1380)))
            + "".join(f'<g transform="translate({x},{y})"><g id="lf{i}"><path d="M0,-14 C12,-10 14,6 0,14 C-14,6 -12,-10 0,-14Z" fill="{c}"/></g></g>' for i, (x, y, c) in enumerate(((330, 1200, "#ffb347"), (560, 1300, "#7cc24a"), (470, 1150, "#ff8a5c")))) + '</g>')
    speedv = ('<g id="speedv">' + "".join(f'<path d="M{BUN[0]-40+i*40},{BUN[1]-110+i*36} l-150,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".9"/>' for i in range(3)) + '</g>')
    dhap = (f'<g transform="translate({GX-165},{GY-470})"><g id="dhap"><path d="M0,-70 L18,-22 L66,-30 L30,4 L54,48 L6,24 L-30,58 L-24,8 L-66,-14 L-18,-24Z" fill="#fff3a0" stroke="#ffb300" stroke-width="6" stroke-linejoin="round"/>'
            '<text x="0" y="16" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="36" fill="#d84a00">धप्प!</text></g></g>')
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a5a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    blush = '<g id="l-blush" opacity="0"><ellipse cx="-62" cy="64" rx="26" ry="14" fill="#ff7f9e" opacity=".8"/><ellipse cx="62" cy="64" rx="26" ry="14" fill="#ff7f9e" opacity=".8"/></g>'
    assert '<path id="l-smile"' in O.oonie()
    oon_svg = O.oonie().replace('<path id="l-smile"', blush + '<path id="l-smile"', 1)
    oonie = (f'<clipPath id="clipOon"><rect x="0" y="0" width="1100" height="1664"/></clipPath>'
             f'<g clip-path="url(#clipOon)"><g transform="translate({OX},{OY - 370 * OS}) scale({OS})"><g id="roonie"><g filter="url(#f3d)">{oon_svg}</g></g></g></g>')
    kite_g = f'<g id="kite" transform="{tfr(*K_TOSS)}"><g id="ksway">{kite(1.0)}</g></g>'
    kstr = f'<path id="kstring" d="{sd(K_BHOLD[0], K_BHOLD[1])}" stroke="#ffffff" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="0"/>'
    flyBow = f'<g id="flyBow" transform="{tfr(0, 0)}">{BOW}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect x="-100" y="-200" width="1300" height="2320" fill="url(#gSkyM)"/>
<g transform="translate(912,630) scale(.42)"><circle id="sunglow" r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
{cloud("cl0", 420, 760, .7)}{cloud("cl1", 700, 1020, .5)}{cloud("cl2", 300, 1000, .4)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1500" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1520" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="-100" y="1300" width="1300" height="260" fill="url(#gHaze)" opacity=".5"/>
<path d="M-100,1600 Q540,1540 1200,1600 L1200,2000 L-100,2000Z" fill="url(#gGrass)"/>
<g id="motes">{motes}</g>
{frost}{flowers}{tufts}
{mango_tree()}
{mithu}
{oonie}
{fence()}
{stump()}
{golu}
{bunny}
{kstr}
{kite_g}
{wind}{speedv}{dhap}
{sparkle("sp0", K_FLY[0], K_FLY[1], 1.0)}{sparkle("sp1", K_FLY[0]-40, K_FLY[1]+60, .8)}{sparkle("sp2", HAT_W[0], HAT_W[1]-20, 1.0)}{sparkle("sp3", GX+40, GY-520, 1.0)}
{flyBow}
</g>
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
.word{position:absolute;left:30px;width:800px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.85);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:112px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:72px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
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
print("ok", len(J), "DUR", DUR, "spool", SPOOL, "bow", bow_world(K_FLY))
