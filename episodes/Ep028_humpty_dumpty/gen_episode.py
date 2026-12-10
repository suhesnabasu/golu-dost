"""Golu & Dost Ep 28 — गोलू की कविता #7: हम्प्टी डम्प्टी | Humpty Dumpty (Up/Down). Ep26 base — गोलू के रंग #2: फूलों के रंग | Golu's Colours #2 — Flower Colours (soft-3D glossy).
Golu's winter FLOWER GARDEN beside his hut on a sunny December morning. Golu sniffs a fallen marigold bloom — it hops onto
his trunk tip ("फूल मेरी नाक पर!") → नारंगी Orange (same as his scarf), गुलाबी Pink rose (Bunny waits "मेरी बारी?"),
बैंगनी Purple petunia (kids answer; a fallen bloom lands on Mithu = hat #19), भूरा Brown clay pot. Recap, "फूल देखो, तोड़ो मत!", loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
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


# ---- gradients (Ep26 set + NEW: Humpty egg, muffler, brick wall, charpai, rajai patchwork)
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
    rg("gEgg", [(0, "#fffdf6"), (.45, "#fff1dc"), (.85, "#f3d9b4"), (1, "#e2bf92")], "36%", "28%", "78%"),
    rg("gMuf", [(0, "#ff8a98"), (.55, "#e84a5f"), (1, "#b82a40")], "38%", "30%", "80%"),
    rg("gSkin", [(0, "#fff3e6"), (1, "#f3d2b0")], "40%", "30%", "80%"),
    rg("gShoe", [(0, "#7fd6d2"), (.55, "#2f9ca0"), (1, "#1d6f73")], "38%", "30%", "80%"),
    rg("gHay", [(0, "#ffe7a3"), (.6, "#f2c66d"), (1, "#c9953c")], "40%", "30%", "80%"),
    lg("gSkyG", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#fff4de")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGround", [(0, "#e6dcb8"), (1, "#cdbf94")]),
    lg("gWall", [(0, "#fff4dc"), (1, "#f0d6a8")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gBrick", [(0, "#e9a27c"), (1, "#c96f4a")]),
    lg("gCoping", [(0, "#fbe3cf"), (1, "#e2b796")]),
    lg("gRope", [(0, "#f3dcae"), (1, "#d8b77a")]),
])

# ---- layout (WORLD coords inside the zoomed world group; Ep26 zoom)
GX, GY, GS = 300, 1730, .74                 # Golu, left in front of the hut
WALL = (600, 800, 1500, 1745)               # brick wall x0, x1, top, bottom (मुंडेर)
HX, HY = 700, 1500                          # Humpty sits on the wall top (local origin = his bottom)
QY = 1648                                   # Humpty's seat on the quilt (top of the rajai)
CP0, CP1, CPY = 960, 700, 1662              # charpai centre: start (airing in the sun, right) -> under the wall
BUN = (505, 1640); BS = .5                  # Bunny on an upturned crate between Golu and the wall
MI = (290, 1122); MS = .7                   # Mithu on the hut roof peak
HAT_W = (MI[0] + 18 * MS, MI[1] - 236 * MS)
Z, X0, Y0 = 1.3, 125, 423
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
MUF = (HX + 30, HY - 52)                    # muffler knot (world) when Humpty sits on the wall

WORDS = [
    ("wUp", "ऊपर?", "Up?", "#1e64d0", "#1565c0"),
    ("wDown", "नीचे!", "Down!", "#d84a00", "#1565c0"),
    ("wSing", "चलो, गाएँ!", "Let's sing!", "#e65100", "#1565c0"),
    ("wUp2", "⬆ ऊपर", "Up", "#1e64d0", "#1565c0"),
    ("wDown2", "⬇ नीचे", "Down", "#d84a00", "#1565c0"),
    ("wSave", "रजाई! जल्दी!", "The quilt! Quick!", "#c2185b", "#1565c0"),
    ("wUp3", "⬆ फिर से ऊपर!", "Up again!", "#1e64d0", "#1565c0"),
    ("wUp4", "⬆ Up!", "ऊपर", "#1e64d0", "#1565c0"),
    ("wDown4", "⬇ Down!", "नीचे", "#d84a00", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wAgain", "चलो फिर से!", "Let's do it again!", "#2e7d32", "#1565c0"),
    ("wMoral", "ऊँचाई पर, ध्यान से!", "Be careful up high!", "#2e7d32", "#1565c0"),
    ("wHands", "हाथ ऊपर! हाथ नीचे!", "Hands up! Hands down!", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
RECAP = [("⬆", "ऊपर", "Up", "#1e64d0"), ("⬇", "नीचे", "Down", "#d84a00"), ("⬆", "ऊपर", "Up", "#1e64d0"), ("⬇", "नीचे", "Down", "#d84a00")]
def overlays():
    w = '<div class="badge">गोलू की कविता #7 · Golu\'s Rhymes</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div></div>'
    w += '<div id="recap" class="recap">' + "".join(
        f'<div class="pill" id="rc{i}"><div class="ar" style="color:{c}">{a}</div><div class="ph" style="color:{c}">{hi}</div><div class="pe">{en}</div></div>'
        for i, (a, hi, en, c) in enumerate(RECAP)) + '</div>'
    return w

def ARR(up, c, h=96):
    """inline SVG arrow (fonts have no arrow glyphs we can trust)"""
    p = "M30,4 L56,40 L40,40 L40,76 L20,76 L20,40 L4,40Z" if up else "M30,76 L56,40 L40,40 L40,4 L20,4 L20,40 L4,40Z"
    return (f'<svg class="arr" viewBox="0 0 60 80" style="height:{h}px;width:{h*.75:.0f}px;vertical-align:middle;margin:0 10px 0 0">'
            f'<path d="{p}" fill="{c}" stroke="#fff" stroke-width="6" stroke-linejoin="round" paint-order="stroke"/></svg>')
_ov = overlays
def overlays():
    w = _ov()
    w = w.replace('⬆ ', ARR(True, "#1e64d0")).replace('⬇ ', ARR(False, "#d84a00"))
    w = w.replace('<div class="ar" style="color:#1e64d0">⬆</div>', '<div class="ar">' + ARR(True, "#1e64d0", 70) + '</div>')
    w = w.replace('<div class="ar" style="color:#d84a00">⬇</div>', '<div class="ar">' + ARR(False, "#d84a00", 70) + '</div>')
    assert '⬆' not in w and '⬇' not in w
    return w

# ---------------- NEW prop-character: हम्प्टी / Humpty (our own egg design; silent) ----------------
def humpty(pfx="hd"):
    """local origin = the bottom of the egg (where he sits). Rig ids: {pfx}-armL/-armR (svgOrigin at shoulders),
    {pfx}-eyes/-happy, {pfx}-smile/-o, {pfx}-muf (muffler), .hpup pupils."""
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
    brows = '<path d="M-36,-130 q10,-8 22,-3 M14,-133 q12,-5 22,3" stroke="#b98a5a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    cheeks = '<ellipse cx="-44" cy="-80" rx="13" ry="8" fill="#ff9aa8" opacity=".75"/><ellipse cx="44" cy="-80" rx="13" ry="8" fill="#ff9aa8" opacity=".75"/>'
    mouth = (f'<path id="{pfx}-smile" d="M-16,-80 q16,16 32,0" stroke="#8a2a3a" stroke-width="6" fill="#e5566e" stroke-linecap="round"/>'
             f'<ellipse id="{pfx}-o" cx="0" cy="-76" rx="10" ry="12" fill="#8a2a3a" opacity="0"/>')
    muf = (f'<g id="{pfx}-muf"><path d="M-62,-58 Q0,-30 62,-58 L64,-40 Q0,-10 -64,-40Z" fill="url(#gMuf)"/>'
           '<path d="M-50,-50 Q0,-28 50,-50" stroke="#ffb3bd" stroke-width="4" fill="none" stroke-dasharray="3 9" stroke-linecap="round"/>'
           '<path d="M26,-40 C38,-20 34,-4 42,14 L58,10 C50,-6 52,-24 42,-44Z" fill="url(#gMuf)"/>'
           '<path d="M42,14 l-2,9 M50,12 l0,10 M57,10 l2,9" stroke="#e84a5f" stroke-width="5" stroke-linecap="round"/>'
           '<circle cx="34" cy="-44" r="12" fill="#d63a50"/></g>')
    return f'{legs}{arm(-1)}{arm(1)}<g filter="url(#f3d)">{egg}</g>{shine}{brows}{eyes}{happy}{cheeks}{mouth}{muf}'

def hd_tf(x, y, r=0.0, sx=1.0, sy=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({sx:.3f},{sy:.3f})"
HD = {"s": (HX, HY, 0, 1, 1)}
def hd_to(t, x=None, y=None, r=None, sx=None, sy=None, d=.3, ease="power2.inOut"):
    """Humpty moves ONLY by attr-transform tweens on #hd (bible GSAP rules); state tracked here."""
    c = HD["s"]; n = (c[0] if x is None else x, c[1] if y is None else y, c[2] if r is None else r, c[3] if sx is None else sx, c[4] if sy is None else sy)
    tl(f'tl.fromTo("#hd",{{attr:{{transform:"{hd_tf(*c)}"}}}},{{attr:{{transform:"{hd_tf(*n)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    HD["s"] = n
def hd_face(t, mode):
    """mode: smile | wow (O mouth) | happy (closed eyes + smile) | whee (closed eyes + O)"""
    e, hp = (1, 0) if mode in ("smile", "wow") else (0, 1)
    sm, o = (1, 0) if mode in ("smile", "happy") else (0, 1)
    tl(f'tl.set("#hd-eyes",{{opacity:{e}}},{f(t)}); tl.set("#hd-happy",{{opacity:{hp}}},{f(t)}); tl.set("#hd-smile",{{opacity:{sm}}},{f(t)}); tl.set("#hd-o",{{opacity:{o}}},{f(t)});')
def hd_arm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#hd-armL", "-58 -74") if side == "L" else ("#hd-armR", "58 -74")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def hd_wave(t, n=3):
    hd_arm("R", -120, t, .2); tl(f'tl.to("#hd-armR",{{rotation:-95,svgOrigin:"58 -74",duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t+.2)});'); hd_arm("R", 0, t + .2 + .32 * n, .25, "power2.inOut")
def hd_land(t):
    """squash on the soft quilt + quilt squash (attr transforms)"""
    x, y, r = HD["s"][:3]
    hd_to(t, x, y, 0, 1.18, .8, .09, "power2.out"); hd_to(t + .09, x, y, 0, .94, 1.08, .14, "power2.out"); hd_to(t + .23, x, y, 0, 1, 1, .2, "back.out(2)")
    tl(f'tl.fromTo("#qsq",{{attr:{{transform:"scale(1,1)"}}}},{{attr:{{transform:"scale(1.04,.72)"}},duration:.09,ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#qsq",{{attr:{{transform:"scale(1.04,.72)"}}}},{{attr:{{transform:"scale(1,1)"}},duration:.35,ease:"elastic.out(1,0.4)",immediateRender:false}},{f(t+.09)});')
def hd_arc(t, p1, d=.6, lift=170, r1=0.0, ease_up="power2.out", ease_dn="power2.in"):
    x0, y0 = HD["s"][:2]; mx, my = (x0 + p1[0]) / 2, min(y0, p1[1]) - lift
    hd_to(t, mx, my, r1 / 2, .95, 1.06, d / 2, ease_up); hd_to(t + d / 2, p1[0], p1[1], r1, 1, 1, d / 2, ease_dn)

def wall():
    x0, x1, top, bot = WALL
    bricks = ""
    for row, y in enumerate(range(top + 22, bot, 34)):
        off = 0 if row % 2 == 0 else 26
        for x in range(x0 - off, x1, 52):
            xa, xb = max(x0 + 4, x + 3), min(x1 - 4, x + 49)
            if xb - xa > 8:
                bricks += f'<rect x="{xa}" y="{y+3}" width="{xb-xa}" height="28" rx="6" fill="url(#gBrick)"/><rect x="{xa+4}" y="{y+6}" width="{max(4,(xb-xa)*.5):.0f}" height="5" rx="2.5" fill="#f6c3a6" opacity=".6"/>'
    return (f'<g id="wall"><ellipse cx="{(x0+x1)/2}" cy="{bot+4}" rx="{(x1-x0)/2+40}" ry="16" fill="#5a4a2a" opacity=".2"/>'
            f'<rect x="{x0}" y="{top+16}" width="{x1-x0}" height="{bot-top-16}" rx="8" fill="#b9784f"/>{bricks}'
            f'<rect x="{x0-12}" y="{top}" width="{x1-x0+24}" height="26" rx="12" fill="url(#gCoping)"/>'
            f'<rect x="{x0-4}" y="{top+4}" width="{x1-x0-40}" height="6" rx="3" fill="#fff" opacity=".55"/>'
            f'<path d="M{x0+40},{top+2} l8,-6 l8,6 M{x1-70},{top+2} l10,-7 l9,7" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/></g>')

def charpai():
    """चारपाई with a patchwork रजाई airing in the sun (local origin: centre of the frame top). #qsq = quilt squash wrapper"""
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
    return (f'<g id="cp" transform="translate({CP0},{CPY})"><ellipse cx="0" cy="84" rx="{W/2+30}" ry="14" fill="#5a4a2a" opacity=".2"/>{legs}{frame}'
            f'<g transform="translate(0,30)"><g id="qsq" transform="scale(1,1)"><g transform="translate(0,-30)"><g filter="url(#f3d)">{quilt}</g></g></g></g></g>')

def haystack(x, y, s=1.0):
    st = "".join(f'<path d="M{x+dx},{y-8} q{6*(1 if dx%2 else -1)},-50 {12*(1 if dx%2 else -1)},-90" stroke="#d9a84e" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>' for dx in range(-90, 100, 24))
    return (f'<g transform="translate({x},{y}) scale({s}) translate({-x},{-y})"><ellipse cx="{x}" cy="{y+4}" rx="130" ry="16" fill="#5a4a2a" opacity=".18"/>'
            f'<path d="M{x-120},{y} Q{x-110},{y-150} {x},{y-170} Q{x+110},{y-150} {x+120},{y}Z" fill="url(#gHay)"/>{st}'
            f'<path d="M{x-60},{y-150} Q{x},{y-178} {x+60},{y-150}" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/></g>')

MUF_FLY = ('<path d="M-46,-8 Q0,14 46,-8 L48,8 Q0,32 -48,8Z" fill="url(#gMuf)"/><path d="M20,10 C30,26 26,40 34,56 L48,52 C40,38 42,22 34,6Z" fill="url(#gMuf)"/>'
           '<circle cx="26" cy="4" r="11" fill="#d63a50"/>')
HAT = f'<g id="m-hat"><g transform="translate(14,-252) rotate(-10) scale(1.5)">{MUF_FLY}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
HOOK = dict(gy=-16, gsy=1.05, tr=-62, al=100, ar=-100)

def g_pose_hook(t, d=.35, ease="power2.out", instant=False):
    if instant:
        tl(f'tl.set("#gsq",{{y:{HOOK["gy"]},scaleY:{HOOK["gsy"]},scaleX:.98,svgOrigin:"0 0"}},{f(t)}); tl.set("#g-trunk",{{rotation:{HOOK["tr"]},svgOrigin:"0 -352"}},{f(t)});')
        tl(f'tl.set("#g-armL",{{rotation:{HOOK["al"]},svgOrigin:"-128 -226"}},{f(t)}); tl.set("#g-armR",{{rotation:{HOOK["ar"]},svgOrigin:"128 -226"}},{f(t)}); tl.set("#gwrap .pup",{{x:14,y:-20}},{f(t)});')
        return
    tl(f'tl.to("#gsq",{{y:{HOOK["gy"]},scaleY:{HOOK["gsy"]},scaleX:.98,svgOrigin:"0 0",duration:{d},ease:"{ease}"}},{f(t)});')
    trunk(HOOK["tr"], t, d, ease); garm("L", HOOK["al"], t, d, ease); garm("R", HOOK["ar"], t + .05, d, ease); look(14, t, -20)

def mtalk(lid): mithu_talk(CUE[lid], D[lid])

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set(".heart",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#flyMuf,#m-hat,#speedv,#bonk",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#mist",{{opacity:.85,y:0}},{{opacity:.25,y:-60,duration:8,ease:"sine.out"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.7}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    def wob(t0, t1, a, step=BEAT):
        t, k = t0, 0
        while t + step <= t1 + 1e-6:
            hd_to(t, r=a if k % 2 == 0 else -a, d=step, ease="sine.inOut"); t += step; k += 1
        hd_to(t, r=0, d=.2)
    # ===== HOOK (frame 1): Golu on tiptoe stretching his trunk up to the wall top; Humpty wobbles; card "ऊपर? / Up?"
    g_pose_hook(0, instant=True)
    tl('tl.set("#wUp",{opacity:1,scale:.92},0); tl.to("#wUp",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:14,y:-8},0); tl.set(".mpup",{x:10,y:8},0); tl.set(".hpup",{x:-5,y:4},0);')
    tl(f'tl.fromTo("#g-trunk",{{rotation:{HOOK["tr"]}}},{{rotation:{HOOK["tr"]-8},svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},0.05);')
    tl(f'tl.fromTo("#gsq",{{y:{HOOK["gy"]}}},{{y:{HOOK["gy"]-10},duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},0.1);')
    wob(0.0, T["flop"] - .1, 4)
    fl = T["flop"]
    word_out("wUp", fl - .15)
    tl(f'tl.to("#gsq",{{y:34,scaleY:.82,scaleX:1.12,svgOrigin:"0 0",duration:.14,ease:"power2.in"}},{f(fl-.1)});')
    garm("L", 30, fl - .1, .14, "power2.in"); garm("R", -30, fl - .06, .14, "power2.in"); trunk(10, fl - .1, .16, "power2.in")
    tl(f'tl.fromTo("#bonk",{{opacity:1,scale:.4}},{{opacity:1,scale:1.1,transformOrigin:"50% 50%",duration:.18,ease:"back.out(3)",immediateRender:false}},{f(fl+.04)}); tl.to("#bonk",{{opacity:0,duration:.2}},{f(fl+.55)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(fl+.04)});')
    tl(f'tl.to("#gsq",{{scaleY:.9,scaleX:1.06,svgOrigin:"0 0",duration:.25,ease:"back.out(2)"}},{f(fl+.06)});')
    look(0, fl + .05, 10); hd_face(fl, "wow"); hd_face(fl + .6, "happy")
    card("wDown", T["down"], END("h2") + .1)
    mtalk("h2"); mlook(4, CUE["h2"], 18); happy(CUE["h2"], END("h2") + .1)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(CUE["h2"])});')   # giggle
    hd_face(END("h2"), "smile")
    # ===== "चलो, मिलकर गाएँ!" — spring up
    up = T["up"]
    tl(f'tl.to("#gsq",{{y:0,scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.35,ease:"back.out(2.5)"}},{f(up+.1)});')
    trunk(-75, up + .15, .3); garm("L", 110, up + .2, .25); garm("R", -110, up + .26, .25)
    card("wSing", up + .2, END("c1") + .1)
    trunk(-30, END("c1"), .3, "power2.inOut"); garm("L", 0, END("c1"), .3, "power2.inOut"); garm("R", 0, END("c1") + .06, .3, "power2.inOut")
    b_hop(up + .4, 26); bhappy(up + .3, END("c1"))
    # ===== HINDI VERSE
    v = T["verse"]
    cam(v - .1, 1.12, 720, 1500, .5)
    card("wUp2", v + .1, END("v1") + .1)
    hd_wave(v + .1, 3); look(22, v, -10); blook(14, v, -6); tl(f'tl.to(".hpup",{{x:-6,y:0,duration:.2}},{f(v)});')
    wob(CUE["v2"], END("v2"), 7)
    for k in range(4):
        t = CUE["v2"] + k * BEAT
        tl(f'tl.to("#lean",{{rotation:{4 if k%2==0 else -4},svgOrigin:"0 0",duration:{BEAT},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(CUE["v2"]+4*BEAT)});')
    wob(CUE["v3"], T["tip"] - .2, 12, .4)
    tp = T["tip"]
    hd_face(tp, "wow"); hd_to(tp, HX + 22, HY - 4, 30, d=.45, ease="power2.out")
    hd_arm("L", 120, tp, .2); hd_arm("R", -120, tp + .05, .2)
    card("wDown2", tp, T["save"] - .02)
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(tp)}); tl.set("#g-brow",{{opacity:0}},{f(tp)});')
    look(26, tp, 0); blook(30, tp, -6)
    cam(tp, 1.0, 540, 1300, .45)
    # ===== SAVE: Bunny "रजाई! जल्दी!", zooms off, pushes the charpai under the wall
    sv = T["save"]
    card("wSave", sv, T["fall"] + .05, False)
    barm("R", -110, sv, .2); bhappy(sv, sv)
    dx = (900 - BUN[0]) / BS
    tl(f'tl.to("#dbunny",{{x:{dx/1:.0f},duration:.18,ease:"power3.in"}},{f(T["dash"])});')
    tl(f'tl.set("#speedv",{{opacity:1}},{f(T["dash"])}); tl.to("#speedv",{{opacity:0,duration:.25}},{f(T["dash"]+.25)});')
    tl(f'tl.fromTo("#cp",{{attr:{{transform:"translate({CP0},{CPY})"}}}},{{attr:{{transform:"translate({CP1},{CPY})"}},duration:.4,ease:"power3.out",immediateRender:false}},{f(T["slide"])});')
    bx = (CP1 + 150 - BUN[0]) / BS; by = (1745 - BUN[1]) / BS
    tl(f'tl.fromTo("#dbunny",{{x:{(1120-BUN[0])/BS:.0f},y:{by:.0f}}},{{x:{bx:.0f},y:{by:.0f},duration:.4,ease:"power3.out",immediateRender:false}},{f(T["slide"])});')
    barm("R", 0, T["slide"], .15)
    tl(f'tl.to("#dbunny",{{x:0,y:0,duration:.3,ease:"power2.inOut"}},{f(T["land"]+.35)});')
    look(30, T["slide"], 20)
    # fall (whee) onto the soft quilt
    fa = T["fall"]
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(T["land"])}); tl.set("#g-brow",{{opacity:1}},{f(T["land"])});')
    hd_face(fa, "whee"); hd_arc(fa, (HX, QY), .5, 30, 0, "power1.out", "power2.in")
    hd_land(T["land"]); hd_arm("L", 0, T["land"], .25); hd_arm("R", 0, T["land"], .25)
    sparkle_at(0, T["land"] + .05)
    hd_face(T["land"] + .3, "happy")
    happy(CUE["v4"], END("v4") + .1); g_hop(CUE["v4"] + .1, 22); bunny_cheer(T["land"] + .7, .8)
    # bounce back up onto the wall
    bo = T["bounce"]
    hd_land(bo - .12)
    hd_face(bo, "whee"); hd_arc(bo + .02, (HX, HY), .7, 230, 0)
    card("wUp3", bo + .05, END("m0") + .1)
    sparkle_at(1, T["seat"]); hd_face(T["seat"], "happy"); hd_arm("L", 130, T["seat"], .2); hd_arm("R", -130, T["seat"] + .05, .2)
    hd_arm("L", 0, END("m0"), .3, "power2.inOut"); hd_arm("R", 0, END("m0"), .3, "power2.inOut")
    look(24, bo, -24); blook(24, bo, -20); trunk(-70, bo + .1, .3); trunk(-30, END("v5"), .3, "power2.inOut")
    mtalk("m0"); mlook(16, CUE["m0"], 10); hd_face(END("m0"), "smile")
    # ===== ENGLISH VERSE (lines 1–2 traditional 1797 text; 3–4 our own)
    en = T["en"]
    cam(en - .1, 1.12, 720, 1500, .5)
    card("wUp4", en + .1, END("e1") + .05)
    hd_wave(en + .2, 3); look(22, en, -8)
    wob(CUE["e2"], T["fall2"] - .1, 10, .4)
    f2 = T["fall2"]
    hd_face(f2 - .2, "wow"); card("wDown4", f2, END("e2") + .25)
    hd_face(f2, "whee"); hd_arc(f2, (HX, QY), .5, 40, 0, "power1.out", "power2.in")
    hd_land(T["land2"]); sparkle_at(2, T["land2"] + .05)
    hd_face(T["land2"] + .3, "happy")
    cam(T["land2"] + .1, 1.0, 540, 1300, .5)
    g_hop(CUE["e3"] + .2, 20); bunny_cheer(CUE["e3"] + .3, .9); happy(CUE["e3"], END("e3"))
    for k in range(3):
        t = CUE["e3"] + .4 + k * .2
        tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(t)}); tl.to("#ht{k}",{{opacity:0,duration:.25}},{f(t+.9)});')
    b2 = T["bounce2"]
    hd_land(b2 - .12); hd_face(b2, "whee"); hd_arc(b2 + .02, (HX, HY), .7, 230, 0)
    trunk(-70, b2 + .1, .3); look(24, b2, -24); blook(24, b2, -20)
    # the muffler flies off at the top of the bounce onto Mithu = hat #21
    mu = T["muf"]
    tl(f'tl.set("#hd-muf",{{opacity:0}},{f(mu)});')
    fly("#flyMuf", mu, (HX + 10, HY - 260), HAT_W, 0, -10, 1.5, MS * 1.5, .75, mid=(470, 1000))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(3, T["hat"]); look(-20, mu + .2, -40); blook(-30, mu + .2, -30); mlook(6, mu, -16); tl(f'tl.to(".hpup",{{x:-10,y:-6,duration:.2}},{f(mu+.2)});')
    hd_face(T["seat2"], "happy"); trunk(-30, T["seat2"], .3, "power2.inOut")
    card("wHat", T["hat"], END("m1") + .1)
    mtalk("m1"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"], END("m1")); bhappy(CUE["m1"] + .1, END("m1")); hd_face(END("m1"), "smile")
    tl(f'tl.to(".hpup",{{x:-4,y:2,duration:.2}},{f(END("m1"))});')
    # ===== RECAP "चलो फिर से!" — ऊपर / नीचे pills; trunk + arms + Humpty's arms + Bunny on each word
    ag = T["again"]
    card("wAgain", ag, CUE["r1"] - .05)
    garm("L", 110, ag, .22); garm("R", -110, ag + .06, .22); g_hop(ag + .05, 24)
    for line, ts in (("r1", T["r1w"]), ("r2", T["r2w"])):
        for i, t in enumerate(ts):
            upw = i % 2 == 0
            tl(f'tl.fromTo("#rc{i}",{{scale:1}},{{scale:1.18,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
            if line == "r1": tl(f'tl.fromTo("#rc{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(t-.02)});')
            if upw:
                trunk(-80, t, .2); garm("L", 115, t, .2); garm("R", -115, t + .04, .2); look(4, t, -26)
                hd_arm("L", 130, t, .2); hd_arm("R", -130, t + .05, .2); b_hop(t, 34)
                tl(f'tl.to(".hpup",{{y:-6,duration:.15}},{f(t)});')
            else:
                trunk(15, t, .2); garm("L", 20, t, .2); garm("R", -20, t + .04, .2); look(4, t, 24)
                hd_arm("L", 0, t, .2); hd_arm("R", 0, t + .05, .2)
                tl(f'tl.to(".hpup",{{y:6,duration:.15}},{f(t)});')
                tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.92,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    re = END("r2") + .15
    tl(f'tl.to(".pill",{{opacity:0,scale:.6,duration:.2,ease:"power2.in"}},{f(re)});')
    trunk(-30, re, .3, "power2.inOut"); garm("L", 0, re, .3, "power2.inOut"); garm("R", 0, re + .06, .3, "power2.inOut")
    hd_arm("L", 0, re, .3); hd_arm("R", 0, re, .3); tl(f'tl.to(".hpup",{{x:-4,y:2,duration:.2}},{f(re)});')
    happy(CUE["r2"], END("r2")); bhappy(CUE["r2"], END("r2"))
    # ===== LESSON
    m = T["lesson"]
    card("wMoral", m, END("l2") + .2)
    look(24, m, -14); g_nod(m + .3); g_nod(CUE["l2"] + .2); hd_face(m + .2, "smile")
    tl(f'tl.fromTo("#wMoral .en",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    hd_arm("L", 40, m + .3, .3, "power2.inOut"); hd_arm("L", 0, END("l2"), .3, "power2.inOut")
    sparkle_at(4, CUE["l2"] + .1)
    # ===== VIEWER: hands up / hands down
    y0 = T["you"]
    cam(y0 - .15, 1.2, X0, 1000, .5)
    look(0, y0, 6); blook(-20, y0, 0)
    card("wHands", y0, T["bye"] - .05)
    for tu, td in ((T["hup"], T["hdown"]), (T["hup2"], T["hdown2"]), (T["pause"] + .1, T["pause"] + .6)):
        garm("L", 115, tu, .22); garm("R", -115, tu + .05, .22); trunk(-70, tu, .22)
        garm("L", 15, td, .22); garm("R", -15, td + .05, .22); trunk(-20, td, .22)
    garm("L", 0, T["bye"] - .2, .25, "power2.inOut"); garm("R", 0, T["bye"] - .2, .25, "power2.inOut"); happy(T["hup2"], END("y2"))
    # ===== BYE + Mithu bows: the muffler goes back to Humpty; loop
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
    fly("#flyMuf", m2 + .55, HAT_W, (HX + 10, HY - 50), -10, 0, MS * 1.5, 1.2, .6, mid=(480, 1040))
    tl(f'tl.set("#hd-muf",{{opacity:1}},{f(m2+1.15)});')
    lp = T["loop"]
    g_pose_hook(lp, .4, "power2.inOut"); hd_face(lp, "smile")
    tl(f'tl.fromTo("#cp",{{attr:{{transform:"translate({CP1},{CPY})"}}}},{{attr:{{transform:"translate({CP0},{CPY})"}},duration:.45,ease:"power2.inOut",immediateRender:false}},{f(lp-.2)});')
    tl(f'tl.to("#lean",{{rotation:0,x:0,svgOrigin:"0 0",duration:.3}},{f(lp)});')
    tl(f'tl.to(".hpup",{{x:-5,y:4,duration:.2}},{f(lp)});'); blook(14, lp, -8); mlook(10, lp, 8)
    wob(lp + .1, DUR - .1, 4)
    word_in("wUp", DUR - .5, False)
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
    lipsync(lips["bunny"], "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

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
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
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
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    """zoom by s keeping WORLD point (px,py) fixed on screen; clamped so no blank edge shows"""
    px, py = SC(px, py)
    x = min(0, max(1080 * (1 - s), px * (1 - s))); y = min(0, max(1920 * (1 - s), py * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x:.1f},y:{y:.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150, hide=True, mid=None):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sway(sel, t, n=4, a=6, d=.14, o="50% 100%"):
    tl(f'tl.fromTo("{sel}",{{rotation:{-a}}},{{rotation:{a},transformOrigin:"{o}",duration:{d},yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("{sel}",{{rotation:0,transformOrigin:"{o}",duration:.15}},{f(t+2*n*d)});')
def bounce(sel, t, s=1.22, o="50% 50%"):
    tl(f'tl.fromTo("{sel}",{{scale:1}},{{scale:{s},transformOrigin:"{o}",duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def qmark(k, t, d):
    tl(f'tl.fromTo("#q{k}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2.4)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#q{k}",{{rotation:12,transformOrigin:"50% 100%",duration:.25,yoyo:true,repeat:{max(1,int(d/.25)-2)},ease:"sine.inOut"}},{f(t+.3)}); tl.to("#q{k}",{{opacity:0,scale:.4,duration:.18}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')

FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)
GOLU = GOLU.replace(FLAP, '<ellipse id="scarfglow" cx="0" cy="-232" rx="150" ry="46" fill="#ffe0a0" opacity="0" style="mix-blend-mode:screen"/>' + FLAP, 1)

def hut():
    return ('<g id="hut" transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a5a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<path d="M48,1370 L80,1310 M70,1374 L100,1318" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g>')
def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a4a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'
def qm(k, x, y):
    return (f'<g transform="translate({x},{y})"><g id="q{k}" class="qm"><circle r="52" fill="#ffffff" opacity=".95"/>'
            '<text x="0" y="30" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="84" fill="#d81b60">?</text></g></g>')
def heart(k, x, y):
    return (f'<g transform="translate({x},{y})"><g id="ht{k}" class="heart"><path d="M0,14 C-30,-8 -26,-34 -8,-34 C0,-34 0,-26 0,-24 C0,-26 0,-34 8,-34 C26,-34 30,-8 0,14Z" '
            f'fill="#ff6f9f" transform="scale(1.4)"/><ellipse cx="-12" cy="-30" rx="6" ry="4" fill="#fff" opacity=".6"/></g></g>')

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff6d8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1700 + (i*53)%240}" rx="{4+(i%3)*3}" ry="3" fill="#ffffff" opacity=".55"/>' for i in range(30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#ffffff" opacity=".45"/>' for i in range(24))
    tufts = "".join(f'<path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#9cc27a" stroke-width="5" stroke-linecap="round"/>' for x, y in ((150, 1790), (470, 1820), (560, 1760), (880, 1790), (1010, 1880), (700, 1880)))
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="#ffc51c"/>' for k in range(1))
    speedv = ('<g id="speedv">' + "".join(f'<path d="M{BUN[0]-60+i*40},{BUN[1]-100+i*40} l-130,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".9"/>' for i in range(3)) + '</g>')
    bonk = (f'<g transform="translate({GX-30},{GY-5})"><g id="bonk"><path d="M0,-70 L18,-22 L66,-30 L30,4 L54,48 L6,24 L-30,58 L-24,8 L-66,-14 L-18,-24Z" fill="#fff3a0" stroke="#ffb300" stroke-width="6" stroke-linejoin="round"/>'
            '<text x="0" y="16" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="40" fill="#d84a00">धम!</text></g></g>')
    hearts = "".join(heart(k, x, 1440) for k, x in enumerate((620, 700, 780)))
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#5a4a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    hd = f'<g id="hd" transform="{hd_tf(HX, HY)}">{humpty()}</g>'
    flyMuf = f'<g id="flyMuf" transform="{tfr(HX, HY-50)}"><g filter="url(#f3d)">{MUF_FLY}</g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter><filter id="fblurM" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="18"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(905,790) scale(.5)"><circle id="sunglow" r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
{cloud("cl0", 140, 760, .8)}{cloud("cl1", 700, 900, .6)}{cloud("cl2", 420, 990, .45)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1390" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1410" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1170" width="1080" height="260" fill="url(#gHaze)" opacity=".5"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
<path d="M0,1560 Q540,1520 1080,1560 L1080,1600 Q540,1570 0,1600Z" fill="#d7c79a" opacity=".5"/>
<g>{motes}</g>
{frost}{tufts}
{hut()}
{haystack(930, 1520, .9)}
<g id="mist" filter="url(#fblurM)"><ellipse cx="300" cy="1480" rx="420" ry="40" fill="#ffffff" opacity=".7"/><ellipse cx="850" cy="1440" rx="380" ry="34" fill="#ffffff" opacity=".6"/></g>
{mithu}
{wall()}
{charpai()}
{hd}
{crate()}
{golu}
{bunny}
{speedv}{bonk}
{hearts}
{sparkle("sp0", HX, QY-90, 1.1)}{sparkle("sp1", HX, HY-150, 1.1)}{sparkle("sp2", HX, QY-90, 1.1)}{sparkle("sp3", HAT_W[0], HAT_W[1]-20, 1.0)}{sparkle("sp4", HX, HY-160, 1.0)}
{flyMuf}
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
.word{position:absolute;left:60px;width:860px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.85);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:76px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.recap{position:absolute;left:40px;top:420px;width:880px;display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:14px}
.pill{background:rgba(255,255,255,.95);border-radius:30px;padding:10px 6px 10px;text-align:center;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.pill .ar{height:74px}
.pill .ar .arr{margin:0 !important}
.pill .ph{font-size:66px;font-weight:800;line-height:1.1}
.pill .pe{font-size:46px;font-weight:800;color:#1565c0;line-height:1.05}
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
