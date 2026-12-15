"""Golu & Dost Ep 37 — गोलू की कहानियाँ #10: जलन होना ठीक है | It's Okay to Feel Jealous.
Ep28/33 LANE at WINTER DUSK. Golu bops a gold paper STAR off his trunk onto Mithu's head (hat #30). Everyone admires it; Bunny looks at her
own paper crown, ears droop, arms cross, turns away. Golu notices and names it (जलन), it's okay, viewer pause, deep breath, Bunny says
something kind; Mithu's idea: star-shine sparkles onto Bunny's crown (he keeps his star) — "We all shine!". Lesson, bye, loop.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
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
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffd27a"), (1, "#ff9f3a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff0c8"), (.45, "#ffe0b088"), (1, "#ffe0b000")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#a99cd0"), (1, "#7d6fb0")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#b7a3d0"), (1, "#8f79b8")], "60%", "20%", "80%"),
    rg("gWin", [(0, "#fff6e0"), (.6, "#ffe2b0"), (1, "#f6c27a")], "50%", "45%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gEgg", [(0, "#fffdf6"), (.45, "#fff1dc"), (.85, "#f3d9b4"), (1, "#e2bf92")], "36%", "28%", "78%"),
    rg("gMuf", [(0, "#ff8a98"), (.55, "#e84a5f"), (1, "#b82a40")], "38%", "30%", "80%"),
    rg("gSkin", [(0, "#fff3e6"), (1, "#f3d2b0")], "40%", "30%", "80%"),
    rg("gShoe", [(0, "#7fd6d2"), (.55, "#2f9ca0"), (1, "#1d6f73")], "38%", "30%", "80%"),
    rg("gHay", [(0, "#ffe7a3"), (.6, "#f2c66d"), (1, "#c9953c")], "40%", "30%", "80%"),
    rg("gCrown", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "25%", "85%"),
    rg("gGlowC", [(0, "#fff3a0"), (.45, "#ffd84acc"), (1, "#ffd84a00")], "50%", "50%", "50%"),
    rg("gMoon", [(0, "#fffbe8"), (.6, "#fff0b8"), (1, "#f5d77a")], "40%", "35%", "70%"),
    rg("gBallR", [(0, "#ffb3a8"), (.55, "#ff5a4e"), (1, "#c8302a")], "35%", "30%", "80%"),
    lg("gSkyG", [(0, "#2d3f8e"), (.45, "#5b6fb8"), (.8, "#f2a89a"), (1, "#ffd6b0")]),
    lg("gHaze", [(0, "#ffd9c000"), (.5, "#ffd9c099"), (1, "#ffd9c000")]),
    lg("gGround", [(0, "#dcc5a2"), (1, "#bca07c")]),
    lg("gWall", [(0, "#fff0d4"), (1, "#f0cfa0")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gBrick", [(0, "#eda37a"), (1, "#c96f4a")]),
    lg("gCoping", [(0, "#fde3cc"), (1, "#e2b796")]),
    lg("gRope", [(0, "#f3dcae"), (1, "#d8b77a")]),
])

# ---- layout (WORLD coords inside the zoomed world group; Ep28 lane)
GX, GY, GS = 300, 1730, .74
WALL = (600, 800, 1500, 1745)
HX, HY = 700, 1500                          # Humpty sits on the wall top (origin = his bottom)
LAP = (HX, HY - 22)                         # ball held in his lap
CP0, CPY = 960, 1662                        # charpai airing on the right
BUN = (505, 1640); BS = .5
MI = (290, 1122); MS = .7
HAT_W = (MI[0] + 18 * MS, MI[1] - 236 * MS)
Z, X0, Y0 = 1.3, 125, 423
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
CROWN_B = (BUN[0], BUN[1] - 326 * BS)       # crown on Bunny's head (world)
CLIP = (CROWN_B[0] + 6, CROWN_B[1] - 26)    # ball only clips the crown's top point
BCATCH = (BUN[0], BUN[1] - 150 * BS)        # ball held at Bunny's chest
TRUNK_PIV = (0, -352); TIP_LOCAL = (82, 96)
def tip_world(rot, lift=30):
    a = math.radians(rot); vx, vy = TIP_LOCAL
    x = vx * math.cos(a) - vy * math.sin(a); y = vx * math.sin(a) + vy * math.cos(a)
    lx, ly = TRUNK_PIV[0] + x, TRUNK_PIV[1] + y
    return (GX + lx * GS + 46, GY + ly * GS - lift - 18)   # ball rests on the OUTSIDE of the trunk curl, right of the eye
HOOK = dict(gy=0, gsy=1.0, tr=-52, al=60, ar=-70)
TIP = tip_world(HOOK["tr"])

WORDS = [
    ("wBoing", ["पों!"], ["Boing!"], "#e65100"),
    ("wHat", ["मेरी टोपी!"], ["My hat!"], "#2e7d32"),
    ("wShiny", ["चमकीला!"], ["Shiny!"], "#e65100"),
    ("wNot", ["चमकता नहीं…"], ["Not shiny…"], "#5c6bc0"),
    ("wJealous", ["जलन"], ["Jealous"], "#6a1fc2"),
    ("wOkay", ["जलन होना ठीक है"], ["It's okay to feel jealous"], "#2e7d32"),
    ("wFelt", ["तुम्हें कभी जलन हुई?"], ["Have you felt jealous?"], "#6a1fc2"),
    ("wBreath", ["गहरी साँस"], ["Deep breath"], "#00788a"),
    ("wKind", ["कुछ अच्छा बोलो"], ["Say something kind"], "#c2185b"),
    ("wShine", ["सब चमकें!"], ["We all shine!"], "#e65100"),
    ("wMoral", ["जलन हो, तो बोलो…", "फिर मिलकर मुस्कुराओ!"], ["Say it, then smile together!"], "#2e7d32"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #10 · Golu\'s Stories</div>'
    for i, his, ens, hc in WORDS:
        sm = " sm" if len(his) > 1 else ""
        w += (f'<div class="word{sm}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    return w

# ---------------- Humpty (Ep28 design) + NEW sad brows / frown ----------------
def humpty(pfx="hd"):
    egg = '<path d="M0,0 C-72,0 -70,-104 -46,-146 C-30,-174 30,-174 46,-146 C70,-104 72,0 0,0Z" fill="url(#gEgg)"/>'
    shine = '<ellipse cx="-28" cy="-136" rx="14" ry="22" fill="#fff" opacity=".8" transform="rotate(-24 -28 -136)"/><ellipse cx="40" cy="-60" rx="8" ry="30" fill="#fff" opacity=".22"/>'
    legs = "".join(f'<rect x="{x-7}" y="-8" width="14" height="40" rx="7" fill="url(#gSkin)"/>'
                   f'<ellipse cx="{x + (6 if x > 0 else -6)}" cy="36" rx="20" ry="12" fill="url(#gShoe)"/><ellipse cx="{x + (2 if x > 0 else -10)}" cy="31" rx="7" ry="3" fill="#fff" opacity=".5"/>' for x in (-22, 22))
    def arm(side):
        s = "L" if side < 0 else "R"; sx = 58 * side
        return (f'<g id="{pfx}-arm{s}"><path d="M{sx},-74 Q{sx + 30*side},-58 {sx + 26*side},-30" stroke="url(#gSkin)" stroke-width="15" fill="none" stroke-linecap="round"/>'
                f'<circle cx="{sx + 26*side}" cy="-28" r="12" fill="url(#gSkin)"/></g>')
    eyes = (f'<g id="{pfx}-eyes">' + "".join(
        f'<ellipse cx="{x}" cy="-104" rx="15" ry="18" fill="#fff"/><g class="hpup"><circle cx="{x+1}" cy="-102" r="11" fill="#3a2450"/>'
        f'<circle cx="{x+5}" cy="-107" r="4" fill="#fff"/><circle cx="{x-3}" cy="-97" r="2" fill="#fff"/></g>' for x in (-24, 24)) + '</g>')
    happy = f'<g id="{pfx}-happy" opacity="0">' + "".join(f'<path d="M{x-13},-100 q13,-16 26,0" stroke="#3a2450" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (-24, 24)) + '</g>'
    brows = f'<g id="{pfx}-brow"><path d="M-36,-130 q10,-8 22,-3 M14,-133 q12,-5 22,3" stroke="#b98a5a" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
    sadb = f'<g id="{pfx}-sadb" opacity="0"><path d="M-38,-124 q12,-4 24,-14 M14,-138 q12,10 24,14" stroke="#9a6a3a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    cheeks = '<ellipse cx="-44" cy="-80" rx="13" ry="8" fill="#ff9aa8" opacity=".75"/><ellipse cx="44" cy="-80" rx="13" ry="8" fill="#ff9aa8" opacity=".75"/>'
    mouth = (f'<path id="{pfx}-smile" d="M-16,-80 q16,16 32,0" stroke="#8a2a3a" stroke-width="6" fill="#e5566e" stroke-linecap="round"/>'
             f'<path id="{pfx}-frown" d="M-14,-72 q14,-12 28,0" stroke="#8a2a3a" stroke-width="6" fill="none" stroke-linecap="round" opacity="0"/>'
             f'<ellipse id="{pfx}-o" cx="0" cy="-76" rx="10" ry="12" fill="#8a2a3a" opacity="0"/>')
    muf = (f'<g id="{pfx}-muf"><path d="M-62,-58 Q0,-30 62,-58 L64,-40 Q0,-10 -64,-40Z" fill="url(#gMuf)"/>'
           '<path d="M-50,-50 Q0,-28 50,-50" stroke="#ffb3bd" stroke-width="4" fill="none" stroke-dasharray="3 9" stroke-linecap="round"/>'
           '<path d="M26,-40 C38,-20 34,-4 42,14 L58,10 C50,-6 52,-24 42,-44Z" fill="url(#gMuf)"/>'
           '<path d="M42,14 l-2,9 M50,12 l0,10 M57,10 l2,9" stroke="#e84a5f" stroke-width="5" stroke-linecap="round"/>'
           '<circle cx="34" cy="-44" r="12" fill="#d63a50"/></g>')
    return f'{legs}{arm(-1)}{arm(1)}<g filter="url(#f3d)">{egg}</g>{shine}{brows}{sadb}{eyes}{happy}{cheeks}{mouth}{muf}'

def hd_tf(x, y, r=0.0, sx=1.0, sy=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({sx:.3f},{sy:.3f})"
HD = {"s": (HX, HY, 0, 1, 1)}
def hd_to(t, x=None, y=None, r=None, sx=None, sy=None, d=.3, ease="power2.inOut"):
    c = HD["s"]; n = (c[0] if x is None else x, c[1] if y is None else y, c[2] if r is None else r, c[3] if sx is None else sx, c[4] if sy is None else sy)
    tl(f'tl.fromTo("#hd",{{attr:{{transform:"{hd_tf(*c)}"}}}},{{attr:{{transform:"{hd_tf(*n)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    HD["s"] = n
def hd_face(t, mode):
    """smile | wow (O) | happy (closed eyes + smile) | sad (sad brows + frown) | worry (sad brows + O)"""
    e, hp = (0, 1) if mode == "happy" else (1, 0)
    sm = 1 if mode in ("smile", "happy") else 0
    o = 1 if mode in ("wow", "worry") else 0
    fr = 1 if mode == "sad" else 0
    sb = 1 if mode in ("sad", "worry") else 0
    tl(f'tl.set("#hd-eyes",{{opacity:{e}}},{f(t)}); tl.set("#hd-happy",{{opacity:{hp}}},{f(t)}); tl.set("#hd-smile",{{opacity:{sm}}},{f(t)}); tl.set("#hd-o",{{opacity:{o}}},{f(t)});'
       f'tl.set("#hd-frown",{{opacity:{fr}}},{f(t)}); tl.set("#hd-sadb",{{opacity:{sb}}},{f(t)}); tl.set("#hd-brow",{{opacity:{1-sb}}},{f(t)});')
def hd_arm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#hd-armL", "-58 -74") if side == "L" else ("#hd-armR", "58 -74")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def hd_hold(t, d=.22): hd_arm("L", -50, t, d); hd_arm("R", 50, t + .04, d)
def hd_rest(t, d=.25): hd_arm("L", 0, t, d, "power2.inOut"); hd_arm("R", 0, t + .04, d, "power2.inOut")
def hd_squash(t):
    x, y, r = HD["s"][:3]
    hd_to(t, x, y, r, 1.12, .86, .08, "power2.out"); hd_to(t + .08, x, y, r, 1, 1, .3, "back.out(2.5)")
def hd_throw(t):
    """wind-up (arms up) then release forward; stays seated"""
    hd_arm("L", 130, t - .25, .18); hd_arm("R", -130, t - .21, .18)
    hd_to(t - .25, r=-4, d=.18); hd_to(t, r=4, d=.12, ease="power2.out"); hd_to(t + .15, r=0, d=.25)
    hd_arm("L", 40, t, .12, "power2.out"); hd_arm("R", -40, t + .02, .12, "power2.out"); hd_rest(t + .4)

def wall():
    x0, x1, top, bot = WALL
    bricks = ""
    for row, y in enumerate(range(top + 22, bot, 34)):
        off = 0 if row % 2 == 0 else 26
        for x in range(x0 - off, x1, 52):
            xa, xb = max(x0 + 4, x + 3), min(x1 - 4, x + 49)
            if xb - xa > 8:
                bricks += f'<rect x="{xa}" y="{y+3}" width="{xb-xa}" height="28" rx="6" fill="url(#gBrick)"/><rect x="{xa+4}" y="{y+6}" width="{max(4,(xb-xa)*.5):.0f}" height="5" rx="2.5" fill="#fcd0b0" opacity=".6"/>'
    return (f'<g id="wall"><ellipse cx="{(x0+x1)/2}" cy="{bot+4}" rx="{(x1-x0)/2+40}" ry="16" fill="#5a4a2a" opacity=".2"/>'
            f'<rect x="{x0}" y="{top+16}" width="{x1-x0}" height="{bot-top-16}" rx="8" fill="#b9784f"/>{bricks}'
            f'<rect x="{x0-12}" y="{top}" width="{x1-x0+24}" height="26" rx="12" fill="url(#gCoping)"/>'
            f'<rect x="{x0-4}" y="{top+4}" width="{x1-x0-40}" height="6" rx="3" fill="#fff" opacity=".55"/>'
            f'<rect x="{x1-6}" y="{top+16}" width="10" height="{bot-top-16}" rx="5" fill="#ffd9a0" opacity=".35"/></g>')

def charpai():
    W = 240
    legs = "".join(f'<rect x="{x-9}" y="-6" width="18" height="86" rx="7" fill="url(#gWood)"/><ellipse cx="{x}" cy="80" rx="13" ry="5" fill="#6a4a2a" opacity=".35"/>' for x in (-W/2 + 12, W/2 - 12))
    frame = (f'<rect x="{-W/2}" y="-8" width="{W}" height="20" rx="9" fill="url(#gWood)"/>'
             + "".join(f'<path d="M{x},-2 l12,10" stroke="url(#gRope)" stroke-width="4"/>' for x in range(int(-W/2 + 14), int(W/2 - 14), 16)))
    cols = ["#f26b6b", "#ffc94a", "#5fb8a8", "#8e7cc3", "#ff9a5c", "#7fb6ef"]
    patches = ""
    for i in range(6):
        x = -W/2 - 6 + i * (W + 12) / 6
        patches += f'<rect x="{x:.0f}" y="-34" width="{(W+12)/6+1:.0f}" height="30" fill="{cols[i]}"/>'
        patches += f'<rect x="{x:.0f}" y="-4" width="{(W+12)/6+1:.0f}" height="38" fill="{cols[(i+3)%6]}"/>'
        patches += f'<path d="M{x+8:.0f},-26 h{(W+12)/6-16:.0f}" stroke="#fff" stroke-width="3" stroke-dasharray="4 6" opacity=".7"/>'
    quilt = (f'<clipPath id="qclip"><path d="M{-W/2-8},-30 Q{-W/2-10},-44 {-W/2+20},-44 L{W/2-20},-44 Q{W/2+10},-44 {W/2+8},-30 L{W/2+12},28 Q{W/2+4},40 {W/2-12},36 L{-W/2+12},36 Q{-W/2-4},40 {-W/2-12},28Z"/></clipPath>'
             f'<g clip-path="url(#qclip)">{patches}</g>'
             f'<path d="M{-W/2+20},-40 Q0,-52 {W/2-20},-40" stroke="#fff" stroke-width="6" fill="none" opacity=".45" stroke-linecap="round"/>')
    return (f'<g transform="translate({CP0},{CPY})"><ellipse cx="0" cy="84" rx="{W/2+30}" ry="14" fill="#5a4a2a" opacity=".2"/>{legs}{frame}'
            f'<g filter="url(#f3d)">{quilt}</g></g>')

def haystack(x, y, s=1.0):
    st = "".join(f'<path d="M{x+dx},{y-8} q{6*(1 if dx%2 else -1)},-50 {12*(1 if dx%2 else -1)},-90" stroke="#d9a84e" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>' for dx in range(-90, 100, 24))
    return (f'<g transform="translate({x},{y}) scale({s}) translate({-x},{-y})"><ellipse cx="{x}" cy="{y+4}" rx="130" ry="16" fill="#5a4a2a" opacity=".18"/>'
            f'<path d="M{x-120},{y} Q{x-110},{y-150} {x},{y-170} Q{x+110},{y-150} {x+120},{y}Z" fill="url(#gHay)"/>{st}'
            f'<path d="M{x-60},{y-150} Q{x},{y-178} {x+60},{y-150}" stroke="#fff3d0" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/></g>')

# ---------------- NEW props: paper crown + striped ball ----------------
def crown_svg(w=1.0):
    """Bunny's folded-paper crown; local origin = centre of the band bottom. 5 rounded points, sticker dots."""
    pts = "M-56,0 L-58,-34 L-44,-16 L-28,-50 L-14,-18 L0,-56 L14,-18 L28,-50 L44,-16 L58,-34 L56,0Z"
    return (f'<g transform="scale({w})"><path d="{pts}" fill="url(#gCrown)" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-58" y="-16" width="116" height="18" rx="6" fill="#ffc21c"/>'
            '<circle cx="-30" cy="-7" r="5" fill="#ff5a8a"/><circle cx="0" cy="-7" r="5" fill="#3fa9f5"/><circle cx="30" cy="-7" r="5" fill="#4cc36a"/>'
            '<circle cx="-28" cy="-50" r="5" fill="#ff5a8a"/><circle cx="0" cy="-57" r="6" fill="#3fa9f5"/><circle cx="28" cy="-50" r="5" fill="#ff5a8a"/>'
            '<path d="M-44,-28 l10,-14" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/></g>')
def star_svg(w=1.0):
    """Golu's gold paper star (Ep32 garland language): 5 rounded points, crease lines, shine."""
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36); rr = 54 if k % 2 == 0 else 25
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    d = "M" + " L".join(pts) + "Z"
    crease = "".join(f'<path d="M0,0 L{48*math.cos(math.radians(-90+k*72)):.1f},{48*math.sin(math.radians(-90+k*72)):.1f}" stroke="#f0a000" stroke-width="3" opacity=".5"/>' for k in range(5))
    return (f'<g transform="scale({w})"><path d="{d}" fill="url(#gCrown)" stroke="#f0a000" stroke-width="7" stroke-linejoin="round"/>{crease}'
            '<path d="M-12,-30 l7,-13" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".85"/><circle cx="16" cy="-6" r="5" fill="#fff" opacity=".8"/></g>')
def ball_svg(r=34):
    return (f'<clipPath id="ballclip"><circle r="{r}"/></clipPath><ellipse cx="0" cy="{r+40}" rx="0" ry="0"/>'
            f'<g clip-path="url(#ballclip)"><circle r="{r}" fill="url(#gBallR)"/>'
            f'<path d="M{-r},-{r*.35:.0f} Q0,-{r*.05:.0f} {r},-{r*.35:.0f} L{r},{r*.05:.0f} Q0,{r*.35:.0f} {-r},{r*.05:.0f}Z" fill="#ffd23f"/>'
            f'<path d="M{-r},{r*.45:.0f} Q0,{r*.75:.0f} {r},{r*.45:.0f} L{r},{r} L{-r},{r}Z" fill="#3f8ef0"/></g>'
            f'<ellipse cx="{-r*.35:.0f}" cy="{-r*.45:.0f}" rx="{r*.28:.0f}" ry="{r*.18:.0f}" fill="#fff" opacity=".75" transform="rotate(-30 {-r*.35:.0f} {-r*.45:.0f})"/>')

BUNNY = BUNNY.replace('<ellipse cx="-34" cy="-290"', f'<g id="b-crown" transform="translate(0,-318) rotate(-6)"><circle id="cglow" cx="0" cy="-30" r="150" fill="url(#gGlowC)" opacity="0"/>{crown_svg(1.05)}</g><ellipse cx="-34" cy="-290"', 1)
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-happy"', '<g id="b-brow" opacity="0"><path d="M-70,-300 q20,-2 40,14 M70,-300 q-20,-2 -40,14" stroke="#3a2a55" stroke-width="8" fill="none" stroke-linecap="round"/></g><g id="b-happy"', 1)
assert 'id="b-brow"' in BUNNY and 'id="b-rest"' in BUNNY
assert 'id="b-crown"' in BUNNY
HAT = f'<g id="m-hat"><g transform="translate(16,-252) rotate(-10) scale(1.15)">{star_svg(1.0)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def g_pose_hook(t, d=.35, ease="power2.out", instant=False):
    if instant:
        tl(f'tl.set("#g-trunk",{{rotation:{HOOK["tr"]},svgOrigin:"0 -352"}},{f(t)});')
        tl(f'tl.set("#g-armL",{{rotation:{HOOK["al"]},svgOrigin:"-128 -226"}},{f(t)}); tl.set("#g-armR",{{rotation:{HOOK["ar"]},svgOrigin:"128 -226"}},{f(t)}); tl.set("#gwrap .pup",{{x:14,y:-20}},{f(t)});')
        return
    trunk(HOOK["tr"], t, d, ease); garm("L", HOOK["al"], t, d, ease); garm("R", HOOK["ar"], t + .05, d, ease); look(14, t, -20)

def mtalk(lid): mithu_talk(CUE[lid], D[lid])

BALL = {"p": TIP}
def ball_to(t, p1, d=.55, lift=140, spin=360, mid=None):
    p0 = BALL["p"]
    fly("#ball", t, p0, p1, 0, spin, 1, 1, d, lift, hide=False, mid=mid)
    BALL["p"] = p1

STAR_HAT = (MI[0] + 16 * MS, MI[1] - 252 * MS)          # world centre of Mithu's star hat
CROWN_TOP = (BUN[0], BUN[1] - 360 * BS)                  # sparkle landing on Bunny's crown
SS_TIP, SS_HAT = .55, 1.15 * MS

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".heart",{opacity:0}); gsap.set(".dust",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat,#b-stars",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    for k in range(8):   # twinkling stars + string lights
        tl(f'tl.fromTo("#tw{k}",{{opacity:.35}},{{opacity:1,duration:{.6 + (k % 3) * .25:.2f},yoyo:true,repeat:{int(DUR / (.6 + (k % 3) * .25))},ease:"sine.inOut"}},{k * .17:.2f});')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)"}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK (frame 1): gold star on Golu's trunk, card "पों!"
    g_pose_hook(0, instant=True); hd_face(0, "smile")
    tl('tl.set("#wBoing",{opacity:1,scale:.92},0); tl.to("#wBoing",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:-10,y:-8},0); tl.set(".mpup",{x:4,y:4},0); tl.set(".hpup",{x:-6,y:4},0);')
    bp = T["bop"]
    trunk(HOOK["tr"] + 14, bp - .14, .12, "power2.in"); trunk(-82, bp, .14, "power3.out")
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(bp-.12)});')
    look(-6, bp, -40)
    fly("#star", bp, TIP, STAR_HAT, 0, 340, SS_TIP, SS_HAT, T["hat"] - bp, mid=(400, 960))
    word_out("wBoing", T["hat"] + .2)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(1, T["hat"]); card("wHat", T["hat"], END("h2") + .2)
    mtalk("h2"); mlook(3, CUE["h2"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["h2"])});')
    trunk(-30, T["hat"], .3, "power2.inOut"); garm("L", 0, T["hat"], .3, "power2.inOut"); garm("R", 0, T["hat"], .3, "power2.inOut")
    blook(-20, T["hat"], -30); hd_face(T["hat"], "wow"); tl(f'tl.to(".hpup",{{x:-18,y:-6,duration:.2}},{f(T["hat"])});')
    # admire: Golu happy, kids "Wow! So shiny!"; star twinkles; Bunny first admires too
    happy(CUE["c1"], END("c1")); garm("L", 100, CUE["c1"] + .1, .3); garm("R", -100, CUE["c1"] + .16, .3)
    garm("L", 0, END("c1"), .3, "power2.inOut"); garm("R", 0, END("c1") + .05, .3, "power2.inOut")
    card("wShiny", CUE["c1"] + .3, END("k0") + .2)
    sparkle_at(2, T["k0"] + .15); hd_face(T["k0"], "happy"); bhappy(T["k0"], T["k0"] + .9)
    # ===== PROBLEM: Bunny looks up at her own crown, ears droop, frown, arms cross, turns away (cool tint)
    cr = T["crown"]
    blook(0, cr, -34); tl(f'tl.to("#rbunny",{{rotation:-4,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(cr)});')
    dr = T["droop"]
    tl(f'tl.to("#b-earL",{{rotation:-34,duration:.45,ease:"power2.inOut"}},{f(dr)}); tl.to("#b-earR",{{rotation:28,duration:.5,ease:"power2.inOut"}},{f(dr+.08)});')
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(dr)}); tl.set("#b-sad",{{opacity:1}},{f(dr)}); tl.to("#b-brow",{{opacity:1,duration:.2}},{f(dr)});')
    tl(f'tl.fromTo("#sadtint",{{opacity:0}},{{opacity:.3,duration:.7}},{f(dr)}); tl.to("#sadtint",{{opacity:0,duration:.8}},{f(T["out"])});')
    blook(-10, dr, 10); hd_face(dr + .3, "worry"); tl(f'tl.to(".hpup",{{x:-24,y:10,duration:.3}},{f(dr+.3)});')
    card("wNot", CUE["b1"] + .4, END("b2") + .2)
    cx = T["cross"]
    barm("L", -42, cx, .25, "power2.out"); barm("R", 42, cx + .06, .25, "power2.out")
    tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:-10,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(cx)});')
    tu = T["turn"]
    tl(f'tl.to("#rbunny",{{rotation:7,svgOrigin:"0 0",duration:.35,ease:"back.out(2)"}},{f(tu)});'); blook(30, tu, 6)
    # ===== NOTICE + NAME: Golu notices first (worried brows), Mithu's soft echo, Bunny admits it
    nt = T["notice"]
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(nt)}); tl.set("#g-brow",{{opacity:0}},{f(nt)});')
    look(24, nt - .3, -14); tl(f'tl.to("#lean",{{rotation:4,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(nt)});')
    card("wJealous", nt + .6, END("b3") + .2)
    mtalk("m1"); mlook(4, CUE["m1"], 5)
    tl(f'tl.to("#m-all",{{rotation:-10,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(CUE["m1"])}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(END("m1")+.1)});')
    ad = T["admit"]
    tl(f'tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(ad-.2)});'); blook(-24, ad - .2, -6)
    tl(f'tl.fromTo("#b-head",{{y:0}},{{y:12,duration:.16,yoyo:true,repeat:1,immediateRender:false}},{f(ad+.25)});')
    blook(-6, ad + .7, 16)
    # it's okay
    ok = T["okay"]
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(ok)}); tl.set("#g-brow",{{opacity:1}},{f(ok)});')
    g_nod(ok + .2); tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(ok)});')
    card("wOkay", ok, END("k1") + .2); tl(f'tl.to("#b-brow",{{opacity:0,duration:.3}},{f(ok+.3)});')
    tl(f'tl.to("#b-earL",{{rotation:-18,duration:.4}},{f(ok+.4)}); tl.to("#b-earR",{{rotation:14,duration:.45}},{f(ok+.45)});')
    # ===== VIEWER question + pause (Golu looks into the camera, almost still)
    yv = T["you"]
    look(0, yv - .1, 6); g_nod(yv + .5); blook(-14, yv, -4)
    card("wFelt", yv, CUE["g1"] - .1)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(yv)}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["g1"]-.2)});')
    # ===== DEEP BREATH together (in: puff up, trunk lifts; out: frost-breath puff, tint lifts, arms uncross)
    bi, bo = T["in"], T["out"]
    look(24, CUE["g1"], -14)
    card("wBreath", bi - .1, bo + .8)
    tl(f'tl.to("#gsq",{{scaleY:1.05,scaleX:1.03,svgOrigin:"0 0",duration:.8,ease:"sine.inOut"}},{f(bi)}); tl.to("#gsq",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.7,ease:"sine.inOut"}},{f(bo)});')
    trunk(-42, bi, .8, "sine.inOut"); trunk(-30, bo, .6, "sine.inOut")
    tl(f'tl.to("#rbunny",{{scale:1.06,svgOrigin:"0 0",duration:.8,ease:"sine.inOut"}},{f(bi+.08)}); tl.to("#rbunny",{{scale:1,svgOrigin:"0 0",duration:.7,ease:"sine.inOut"}},{f(bo+.08)});')
    tl(f'tl.fromTo("#g-breath",{{opacity:0}},{{opacity:.9,duration:.25}},{f(bo)}); tl.to("#g-breath",{{opacity:0,duration:.5}},{f(bo+.6)});')
    barm("L", 0, bo + .1, .35, "power2.inOut"); barm("R", 0, bo + .16, .35, "power2.inOut")
    tl(f'tl.to("#b-earL",{{rotation:0,duration:.35,ease:"back.out(2)"}},{f(bo+.3)}); tl.to("#b-earR",{{rotation:0,duration:.35,ease:"back.out(2)"}},{f(bo+.36)});')
    tl(f'tl.set("#b-sad",{{opacity:0}},{f(bo+.3)}); tl.set("#b-smile",{{opacity:1}},{f(bo+.3)});')
    hd_face(bo + .3, "smile"); tl(f'tl.to(".hpup",{{x:-14,y:2,duration:.3}},{f(bo+.3)});')
    # ===== KIND WORDS: Bunny turns to Mithu, smiles
    kd = T["kind"]
    blook(-24, kd - .1, -30); card("wKind", kd, T["clap"] + .5)
    tl(f'tl.fromTo("#ht0",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(END("b4")-.4)}); tl.to("#ht0",{{opacity:0,duration:.25}},{f(END("b4")+.5)});')
    cl = T["clap"]
    bhappy(cl, cl + .7)
    for k in range(2):
        barm("L", 70, cl + k * .26, .1, "power2.out"); barm("R", -70, cl + k * .26 + .02, .1, "power2.out")
        barm("L", 30, cl + k * .26 + .12, .1, "power2.in"); barm("R", -30, cl + k * .26 + .14, .1, "power2.in")
    barm("L", 0, cl + .6, .25, "power2.inOut"); barm("R", 0, cl + .62, .25, "power2.inOut")
    # ===== MITHU'S IDEA: he keeps his star; star-shine sparkles fly to Bunny's crown -> it glows
    ia = T["idea"]
    tl(f'tl.fromTo("#bulb",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2.4)",immediateRender:false}},{f(ia)}); tl.to("#bulb",{{opacity:0,duration:.2}},{f(ia+.9)});')
    mtalk("m2"); mlook(4, ia, 5)
    du = T["dust"]
    tl(f'tl.to("#m-all",{{rotation:18,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(du-.05)});')
    sparkle_at(3, du)
    for k in range(5):
        p0 = (STAR_HAT[0] + (k - 2) * 8, STAR_HAT[1] + 10)
        p1 = (CROWN_TOP[0] + (k - 2) * 22, CROWN_TOP[1] + (abs(k - 2) * 8))
        fly(f"#d{k}", du + k * .07, p0, p1, 0, 200, .8, .6, .65, mid=(400 + k * 18, 1080 + k * 12))
    gl = T["glow"]
    tl(f'tl.fromTo("#cglow",{{opacity:0}},{{opacity:1,duration:.3}},{f(gl)}); tl.to("#cglow",{{opacity:.55,duration:.5,yoyo:true,repeat:{int((T["lesson"]-gl)/.5)},ease:"sine.inOut"}},{f(gl+.3)}); tl.to("#cglow",{{opacity:0,duration:.6}},{f(T["bye"])});')
    tl(f'tl.fromTo("#b-stars",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)",immediateRender:false}},{f(gl)}); tl.to("#b-stars",{{opacity:0,duration:.4}},{f(T["lesson"])});')
    sparkle_at(5, gl); b_hop(gl + .1, 30); bhappy(gl, END("b5")); blook(0, gl, -34)
    card("wShine", T["dust"] + .3, END("k2") + .2)
    hd_face(gl, "happy")
    ch = T["cheer"]
    bunny_cheer(ch, 1.2); happy(ch, END("k2")); g_hop(ch + .1, 20); garm("L", 100, ch, .25); garm("R", -100, ch + .05, .25)
    garm("L", 0, END("k2"), .3, "power2.inOut"); garm("R", 0, END("k2") + .05, .3, "power2.inOut")
    hd_arm("L", 130, ch, .2); hd_arm("R", -130, ch + .05, .2); hd_squash(ch + .1); hd_rest(END("k2"))
    for k in range(1, 3):
        t = ch + .1 + k * .18
        tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(t)}); tl.to("#ht{k}",{{opacity:0,duration:.25}},{f(t+.9)});')
    mlook(2, ch, 8)
    # ===== LESSON
    m = T["lesson"]
    card("wMoral", m, END("k3") + .25)
    look(0, m, 4); g_nod(m + .3); hd_face(m + .2, "smile"); blook(-10, m, -6)
    garm("L", 100, CUE["l2"], .3); garm("R", -100, CUE["l2"] + .05, .3); garm("L", 0, END("k3"), .3, "power2.inOut"); garm("R", 0, END("k3") + .05, .3, "power2.inOut")
    sparkle_at(4, CUE["l2"] + .1); bhappy(CUE["l2"], END("l2") + .2)
    # ===== BYE + LOOP (the star sparkles off Mithu's head back onto Golu's trunk = frame 1)
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .1)
    happy(by + .05, END("e2")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    hd_arm("R", -120, by + .2, .2); tl(f'tl.to("#hd-armR",{{rotation:-95,svgOrigin:"58 -74",duration:.16,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.4)});'); hd_arm("R", 0, by + 1.1, .25, "power2.inOut")
    lp = T["loop"]
    g_pose_hook(lp, .4, "power2.inOut"); hd_face(lp, "smile")
    tl(f'tl.to("#lean",{{rotation:0,x:0,svgOrigin:"0 0",duration:.3}},{f(lp)});')
    sparkle_at(0, lp); tl(f'tl.set("#m-hat",{{opacity:0}},{f(lp+.05)});')
    fly("#star", lp + .05, STAR_HAT, TIP, 340, 360, SS_HAT, SS_TIP, .55, hide=False, mid=(400, 960))
    tl(f'tl.to(".hpup",{{x:-6,y:4,duration:.2}},{f(lp)});'); blook(-10, lp, -8); mlook(4, lp, 4)
    word_in("wBoing", DUR - .5, False)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        tl(f'tl.to(".hpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+2.5)});')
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
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

exec(open(f"{HERE}/helpers_part.py").read())

FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)

def hut():
    return ('<g id="hut" transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a3a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffe2c0" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="#ffd27a" opacity=".35" style="mix-blend-mode:screen"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g>')
def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a2a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')

def html():
    build()
    twinkles = "".join(f'<g transform="translate({x},{y}) scale({sc})"><path id="tw{k}" d="M0,-16 L4,-4 L16,0 L4,4 L0,16 L-4,4 L-16,0 L-4,-4Z" fill="#fff6d0"/></g>' for k, (x, y, sc) in enumerate([(180, 700, 1), (330, 760, .7), (560, 690, .9), (700, 800, .6), (980, 760, .8), (450, 880, .55), (230, 900, .6), (1010, 900, .7)]))
    lights = "".join(f'<circle class="{"bulbA" if k % 2 else "bulbB"}" cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{c}"/>' for k, (x, y, c) in enumerate(
        [(125 - 50 + i * 23, 60 + 1250 - i * 19.4 + 14, ["#ffd23f", "#ff6f9f", "#7fd6ff", "#9be8a8"][i % 4]) for i in range(10)] +
        [(125 + 168 + i * 23, 60 + 1062 + i * 19.4 + 14, ["#ffd23f", "#ff6f9f", "#7fd6ff", "#9be8a8"][i % 4]) for i in range(1, 10)]))
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff0c8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#fff4d8" opacity=".5"/>' for i in range(24))
    tufts = "".join(f'<path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#a7b86a" stroke-width="5" stroke-linecap="round"/>' for x, y in ((150, 1790), (470, 1820), (560, 1760), (880, 1790), (1010, 1880), (700, 1880)))
    speedv = ('<g id="speedv">' + "".join(f'<path d="M{BUN[0]-70+i*10},{BUN[1]-120+i*40} l-110,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".9"/>' for i in range(3)) + '</g>')
    hearts = heart(0, 400, 1000) + heart(1, 620, 1400) + heart(2, 760, 1400)
    bulb = (f'<g transform="translate({MI[0]+130},{MI[1]-170}) scale(.8)"><g id="bulb" opacity="0"><circle r="46" fill="#fff6c0"/><circle r="32" fill="#ffd23f"/>'
            '<rect x="-14" y="30" width="28" height="22" rx="6" fill="#a0a0b8"/><path d="M-10,-6 q10,-14 20,0" stroke="#fff" stroke-width="5" fill="none"/>'
            + "".join(f'<path d="M0,-58 v-18" stroke="#ffd23f" stroke-width="7" stroke-linecap="round" transform="rotate({a})"/>' for a in (-60, -30, 0, 30, 60)) + '</g></g>')
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#5a3a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    hd = f'<g id="hd" transform="{hd_tf(HX, HY)}">{humpty()}</g>'
    star = f'<g id="star" transform="{tfr(*TIP, 0, SS_TIP)}">{star_svg(1.0)}</g>'
    dust = "".join(f'<g id="d{k}" class="dust" transform="{tfr(*STAR_HAT, 0, .8)}"><path d="M0,-22 L6,-6 L22,0 L6,6 L0,22 L-6,6 L-22,0 L-6,-6Z" fill="#ffe27a"/><circle r="5" fill="#fff"/></g>' for k in range(5))
    sadtint = f'<rect id="sadtint" x="0" y="0" width="1080" height="2200" fill="#6a6ab8" opacity="0" style="mix-blend-mode:multiply"/>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter><filter id="fblurM" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="18"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(860,930) scale(.55)"><circle r="200" fill="url(#gGlowC)" opacity=".55"/><circle r="86" fill="url(#gMoon)"/><circle cx="34" cy="-22" r="74" fill="#4a5aa8" opacity="0"/>
  <path d="M-30,-6 q10,-10 20,0 M14,-6 q10,-10 20,0" stroke="#9a6a20" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M-18,22 q16,14 32,0" stroke="#9a6a20" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-44" cy="16" rx="12" ry="7" fill="#ffb08a" opacity=".6"/><ellipse cx="44" cy="16" rx="12" ry="7" fill="#ffb08a" opacity=".6"/></g>
{twinkles}
{cloud("cl0", 140, 760, .8)}{cloud("cl1", 700, 900, .6)}{cloud("cl2", 420, 990, .45)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1390" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1410" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1170" width="1080" height="260" fill="url(#gHaze)" opacity=".55"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
<path d="M0,1560 Q540,1520 1080,1560 L1080,1600 Q540,1570 0,1600Z" fill="#dcc394" opacity=".5"/>
<g id="motes">{motes}</g>
{tufts}
{hut()}<g>{lights}</g>
{haystack(930, 1520, .9)}
{mithu}
{wall()}
{charpai()}
{hd}
{crate()}
{golu}
{bunny}

{hearts}{bulb}
{sparkle("sp0", *STAR_HAT, .9)}{sparkle("sp1", *STAR_HAT, 1.0)}{sparkle("sp2", *STAR_HAT, .9)}{sparkle("sp3", *STAR_HAT, .8)}{sparkle("sp4", GX, GY-420, .9)}{sparkle("sp5", *CROWN_TOP, .9)}
{dust}
{star}
{sadtint}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6d6c2}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:374px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.85);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:76px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.sm{top:360px}
.word.sm .hi{font-size:66px}
.word.sm .en{font-size:44px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
print("ok", len(J), "DUR", DUR, "TIP", TIP)
