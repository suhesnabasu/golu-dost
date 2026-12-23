"""Golu & Dost Ep 49 — गोलू की कविता #14: जिंगल बेल्स | Jingle Bells (soft-3D glossy).
Traditional/PD song (James Lord Pierpont 1857/1859, d. 1893): English = the chorus words only; Hindi = our own words; own music_gm melody.
NEW set: a snowy pine hill at a hill station. Golu (Ep20 sweater + pink cap + yellow mittens), Bunny and Mithu ride Golu's wooden SLED.
The world scrolls (Ep41 ride rig, reused for snow); the sled moves LEFT (its curled front + big bell on the left, Mithu on the back post right).
Motion (scroll, bob, rope) = Python functions of time written as attr-transform sets at 30 fps, 4 ms early.
usage: python3 gen_episode.py <project dir>   (needs timing.json here and <proj>/assets/lips.json)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5; FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]; CUE = dict(T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda l: CUE[l] + D[l]
def f(v): return f"{v:.3f}"

# ---------------- cast
exec(open(f"{HERE}/golu_rig_ep20.py").read())          # Golu v2 (+ bow knot) + Ep20 clothes (shown from frame 1: first snow!)
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read(); BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
BUNNY = BUNNY[:BUNNY.index('<g id="b-stars">')] + '</g></g>'
def ins(s, mark, add): assert s.count(mark) == 1, mark; return s.replace(mark, add + mark)
for k in ('<path d="M118,-150 q50,-6 56,-52" stroke="#7d97df" stroke-width="13" fill="none" stroke-linecap="round"/>', '<circle cx="176" cy="-206" r="11" fill="#5f7fd6"/>'):
    assert k in GOLU; GOLU = GOLU.replace(k, '')     # tail hidden: he is seated (Ep41 rule)

def lump(s=1.0):
    """a soft lump of snow (origin = bottom centre): cool-blue shading, never grey"""
    star = lambda x, y, k: f'<path d="M{x},{y-k} L{x+k*.25:.1f},{y-k*.25:.1f} L{x+k},{y} L{x+k*.25:.1f},{y+k*.25:.1f} L{x},{y+k} L{x-k*.25:.1f},{y+k*.25:.1f} L{x-k},{y} L{x-k*.25:.1f},{y-k*.25:.1f}Z" fill="#ffffff"/>'
    return (f'<g transform="scale({s})"><path d="M-78,2 C-92,-10 -80,-40 -58,-40 C-62,-66 -30,-82 -10,-64 C4,-90 44,-84 46,-58 C70,-66 92,-40 78,-18 C92,-8 86,10 70,6 C60,22 40,10 30,16 C14,26 -4,12 -18,18 C-40,26 -52,8 -62,14 C-80,16 -86,8 -78,2Z" fill="url(#gSnL)" stroke="#d6e4fa" stroke-width="3"/>'
            '<path d="M-64,8 Q-20,22 20,12 Q50,6 70,4" stroke="#a9c1ea" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>'
            + '<ellipse cx="-26" cy="-54" rx="18" ry="8" fill="#ffffff"/>' + star(28, -52, 13) + star(-46, -14, 9) + star(54, -6, 8) + '</g>')
GOLU = GOLU.replace(CAP, CAP + f'<g id="g-snow" opacity="0"><g transform="translate(0,-640)">{lump(1.6)}</g></g>', 1)
HATS = 1.45
MITHU = ins(MITHU, '<g id="m-beak">', f'<g id="m-hat" opacity="0"><g transform="translate(14,-226) rotate(-8)"><g id="m-hatz">{lump(HATS)}</g></g></g>')

def rg(id_, stops, cx="35%", cy="30%", r="75%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'
def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"), rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"), rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"), rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gSwt", [(0, "#9be8a8"), (.5, "#45b866"), (1, "#25864a")], "36%", "28%", "80%"), rg("gCap", [(0, "#ffb3cc"), (.5, "#ff6f9f"), (1, "#d9406f")], "36%", "28%", "80%"),
    rg("gPom", [(0, "#ffffff"), (.6, "#ffe6ef"), (1, "#f4b6cb")], "38%", "30%", "75%"), rg("gMitY", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#e59a10")], "36%", "28%", "78%"),
    rg("gSock", [(0, "#ff8a8a"), (1, "#b82c2c")]), rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gSnL", [(0, "#ffffff"), (.6, "#f8fbff"), (1, "#d3e1f6")], "38%", "28%", "80%"),
    rg("gSnBell", [(0, "#fff6c2"), (.45, "#ffd23f"), (1, "#d99a10")], "35%", "28%", "80%"),
    rg("gSnSunH", [(0, "#fff8dc"), (.5, "#fff3c488"), (1, "#fff3c400")], "50%", "50%", "50%"), rg("gSnSun", [(0, "#fffbe0"), (.6, "#ffe27a"), (1, "#ffc93c")], "40%", "35%", "70%"),
    rg("gSnPine", [(0, "#5fc48a"), (.6, "#2f9a66"), (1, "#1d7350")], "40%", "25%", "85%"),
    lg("gSnSky", [(0, "#8ec9f0"), (.6, "#bfe2f8"), (1, "#ddf0fb")]),
    lg("gSnMtn", [(0, "#a9bfe6"), (1, "#c9d8f2")]), lg("gSnMtn2", [(0, "#8fa8dc"), (1, "#b4c6ec")]),
    lg("gSnBack", [(0, "#eaf2ff"), (1, "#f7faff")]), lg("gSnFront", [(0, "#f4f8ff"), (.5, "#e6eefc"), (1, "#cfddf2")]),
    lg("gSnRed", [(0, "#ff7a66"), (.5, "#e8503f"), (1, "#b83428")]), lg("gSnWood", [(0, "#f2c27e"), (1, "#c98a48")]),
    lg("gSnRun", [(0, "#ff8a6e"), (1, "#c23a2c")]), lg("gSnTrunk", [(0, "#a8723e"), (1, "#7a4c24")]), lg("gSnRoof", [(0, "#e86252"), (1, "#b8382c")]),
    lg("gSnWall", [(0, "#f2c58a"), (1, "#d49a5c")]),
    '<filter id="fblurH" x="-5%" y="-10%" width="110%" height="120%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fblurM" x="-5%" y="-10%" width="110%" height="120%"><feGaussianBlur stdDeviation="2"/></filter>',
])

# ---------------- layout
G = 1470                                   # sled rail (top of the red side panel)
BX, BY, BS = 262, G + 32, .6               # Bunny (front seat, LEFT)
GX, GY, GS = 560, G + 72, .74              # Golu (centre)
MX, MY, MS = 866, 1150, .62                # Mithu on the curled back post (RIGHT)
HAT_P = (MX + 14 * MS, MY - 226 * MS)
GSNOW = (GX, GY - 640 * GS)               # snow lump on Golu's cap (world)
BR_SNOW = (585, 905)                       # snow lump on the pine branch (world, start scene)
BELL = (128, 1262)                         # big bell hang point (front curl)
TW = 1400                                  # scrolling tile width

# ---------------- motion
def smooth(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
t_go, t_f0, t_f1, t_wipe = T["go"], T["fast0"], T["fast1"], T["wipe"]
def speed(t):
    v = 170 * smooth(t_go, t_go + 1.4, t) + 380 * smooth(t_f0, t_f0 + .8, t) - 380 * smooth(t_f1, t_f1 + .9, t)
    return v * (1 - smooth(CUE["r1"], CUE["x1"] + .4, t))
NF = int(round(DUR * FPS)); XS = [0.0]
for i in range(1, NF + 1): XS.append(XS[-1] + speed(i / FPS) / FPS)
def X(t): return 0.0 if t >= t_wipe + .15 else XS[min(NF, max(0, int(round(t * FPS))))]
def bob(t):
    m = speed(t) / 550
    y = 4 * math.sin(2 * math.pi * .9 * t) * min(1, m * 3) + 5 * m * math.sin(2 * math.pi * 2.0 * t)
    r = (1.2 * math.sin(2 * math.pi * .45 * t) * min(1, m * 3)) - 1.0 * m
    if T["plop"] - .05 < t < T["plop"] + .6: u = (t - T["plop"] + .05) / .65; y += 10 * math.sin(math.pi * u) * (1 - u)
    return f"translate(0,{y:.1f}) rotate({r:.2f} 540 1600)"

J = []
exec(open(f"{HERE}/h_tl.py").read()); exec(open(f"{HERE}/h_sparkle.py").read())
_l, _b = look, blook      # QA: keep the pupils on the eyes
def look(x, t, y=0): _l(max(-13, min(13, x)), t, max(-16, min(11, y)))
def blook(x, t, y=0): _b(max(-12, min(12, x)), t, max(-8, min(8, y)))
def fr(sel, fn, t0=0, t1=None):
    last = None; t1 = DUR if t1 is None else t1
    for i in range(NF + 1):
        t = i / FPS
        if t < t0 or t > t1: continue
        v = fn(t)
        if v == last: continue
        if i == 0: tl(f'gsap.set("{sel}",{{attr:{{transform:"{v}"}}}});')
        tl(f'S("{sel}","{v}",{max(0, t - .004):.4f});'); last = v

WORDS = [("wHook", "बर्फ़!", "Snow!", "#1565c0"), ("wHat", "बर्फ़ की टोपी!", "Snow hat!", "#1565c0"), ("wHold", "बैठो, पकड़ो!", "Sit and hold on!", "#c62828"),
    ("wSlide", "फिसलो!", "Slide!", "#6a1fc2"), ("wTurn", "मेरी बारी?", "My turn? May I ring?", "#d81b60"), ("wRing", "शाबाश! बजाओ!", "Well done! Ring it!", "#2e7d32"),
    ("wEle", "एक हाथी वाली गाड़ी!", "One-ELEPHANT sleigh!", "#e65100"), ("wNo", "घोड़ा नहीं, हाथी!", "Not a horse — an elephant!", "#6a1fc2"),
    ("wYou", "तुमने बर्फ़ देखी है?", "Have you seen snow?", "#1565c0"), ("wAg", "चलो, फिर से!", "Again!", "#e65100")]
LYR = [("v1", "टन-टन घंटी, टन-टन घंटी!", "Ding-ding, bell! Ding-ding, bell!", "#c2185b"), ("v2", "बजती जाए, आहा!", "On and on it rings!", "#1565c0"),
    ("v3", "बर्फ़ पे फिसलें, हँसते जाएँ!", "We slide on the snow, laughing!", "#6a1fc2"), ("v4", "बर्फ़ की गाड़ी, वाह!", "A snow sled, wow!", "#e65100"),
    ("e1", "टन-टन घंटी!", "Jingle bells, jingle bells,", "#c2185b"), ("e2", "बजती जाए!", "jingle all the way!", "#1565c0"),
    ("e3", "कितना मज़ा!", "Oh, what fun it is to ride", "#6a1fc2"), ("e4", "एक घोड़े वाली गाड़ी!", "in a one-horse open sleigh!", "#e65100")]
RECAP = [("rc1", "घंटी", "Bell", "#c2185b"), ("rc2", "बर्फ़", "Snow", "#1565c0"), ("rc3", "फिसलो", "Slide", "#6a1fc2")]
def overlays():
    w = '<div class="badge">गोलू की कविता #14 · Golu\'s Rhymes</div>'
    for i, hi, en, c in WORDS:
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    for i, hi, en, c in LYR:
        w += f'<div class="word lyr" id="l{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#33507a">{en}</div></div></div>'
    return w + '<div id="recap">' + "".join(f'<div class="pill" id="{i}"><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c in RECAP) + '</div>'

# ---------------- art
def pine(x, y, s, snow=True, op=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><rect x="-14" y="-60" width="28" height="64" rx="8" fill="url(#gSnTrunk)"/>'
    for k, (w, yy) in enumerate(((120, -50), (100, -130), (78, -205), (54, -270))):
        o += f'<path d="M{-w},{yy} Q0,{yy-26} {w},{yy} L0,{yy-110}Z" fill="url(#gSnPine)" stroke="url(#gSnPine)" stroke-width="14" stroke-linejoin="round"/>'
        if snow: o += f'<path d="M{-w*.72:.0f},{yy-14} Q{-w*.3:.0f},{yy-30} 0,{yy-24} Q{w*.3:.0f},{yy-34} {w*.72:.0f},{yy-14} Q{w*.4:.0f},{yy-4} 0,{yy-10} Q{-w*.4:.0f},{yy-2} {-w*.72:.0f},{yy-14}Z" fill="#f7fbff"/>'
    if snow: o += '<path d="M-22,-372 Q0,-396 22,-372 Q0,-362 -22,-372Z" fill="#f7fbff"/>'
    return o + '</g>'
def cabin(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-110" width="180" height="110" rx="10" fill="url(#gSnWall)"/>'
            '<rect x="-60" y="-80" width="44" height="40" rx="6" fill="#ffe9a8"/><rect x="18" y="-80" width="44" height="80" rx="8" fill="#a8693a"/>'
            '<path d="M-118,-100 L0,-190 L118,-100Z" fill="url(#gSnRoof)" stroke="url(#gSnRoof)" stroke-width="12" stroke-linejoin="round"/>'
            '<path d="M-120,-104 Q-60,-150 0,-196 Q60,-150 120,-104 Q100,-96 80,-112 Q40,-140 0,-170 Q-40,-140 -80,-112 Q-100,-96 -120,-104Z" fill="#f7fbff"/>'
            '<rect x="40" y="-200" width="26" height="56" fill="#c0563f"/><path d="M36,-200 h34" stroke="#f7fbff" stroke-width="10" stroke-linecap="round"/></g>')
def bank_tile():
    o = f'<path d="M0,1300 Q350,1270 700,1296 T{TW+2},1290 V1420 H0Z" fill="url(#gSnBack)"/>'
    o += pine(120, 1318, .55) + pine(260, 1310, .42) + cabin(560, 1300, .6) + pine(820, 1316, .5) + pine(1000, 1306, .62) + pine(1240, 1314, .45)
    o += "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#ffffff" opacity=".9"/>' for x, y in ((70, 1350), (420, 1360), (690, 1344), (930, 1370), (1180, 1352)))
    return o
def mtn_tile():
    o = ""
    for x, w, h, g in ((150, 380, 300, "gSnMtn"), (620, 460, 380, "gSnMtn2"), (1100, 400, 320, "gSnMtn"), (360, 300, 220, "gSnMtn2"), (900, 320, 240, "gSnMtn2")):
        o += f'<path d="M{x-w},1310 L{x},{1310-h} L{x+w},1310Z" fill="url(#{g})"/>'
        o += f'<path d="M{x-w*.28:.0f},{1310-h*.72:.0f} L{x},{1310-h} L{x+w*.28:.0f},{1310-h*.72:.0f} Q{x+w*.12:.0f},{1310-h*.64:.0f} {x},{1310-h*.7:.0f} Q{x-w*.12:.0f},{1310-h*.62:.0f} {x-w*.28:.0f},{1310-h*.72:.0f}Z" fill="#f7fbff"/>'
    return o
def front_tile():
    o = ""
    for i in range(9):
        x = (i * 167 + 40) % TW; y = 1700 + (i * 71) % 190; L = 40 + (i * 23) % 50
        o += f'<path d="M{x},{y} q{L/2},-8 {L},0" stroke="#bccdee" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
    for i in range(14):
        x = (i * 113 + 70) % TW; y = 1670 + (i * 97) % 230
        o += f'<path d="M{x},{y-9} l3,6 6,3 -6,3 -3,6 -3,-6 -6,-3 6,-3Z" fill="#ffffff"/>'
    o += "".join(f'<path d="M{x-r},{y} Q{x-r*.5:.0f},{y-r*.42:.0f} {x},{y-r*.4:.0f} Q{x+r*.5:.0f},{y-r*.38:.0f} {x+r},{y}Z" fill="#ffffff"/><path d="M{x-r*.8:.0f},{y-4} Q{x},{y+10} {x+r*.8:.0f},{y-4}" stroke="#c9d8f2" stroke-width="10" fill="none" opacity=".7" stroke-linecap="round"/><ellipse cx="{x-r*.35:.0f}" cy="{y-r*.3:.0f}" rx="{r*.22:.0f}" ry="{r*.07:.0f}" fill="#eaf2ff"/>' for x, y, r in ((210, 1900, 130), (760, 1870, 160), (1250, 1905, 120)))
    return o
def two(inner): return inner + f'<g transform="translate({TW},0)">{inner}</g><g transform="translate({2*TW},0)">{inner}</g>'
def start_scene():
    """the big pine at the left edge with a long snowy branch over Golu (only at the start; scrolls away with the bank)"""
    br = ('<path d="M-20,930 C160,900 380,880 640,900" stroke="url(#gSnTrunk)" stroke-width="26" fill="none" stroke-linecap="round"/>'
          '<path d="M300,890 C340,870 380,866 420,872" stroke="url(#gSnTrunk)" stroke-width="12" fill="none" stroke-linecap="round"/>'
          + "".join(f'<path d="M{x},{y} l-34,30 M{x},{y} l34,30 M{x+10},{y} l-26,34 M{x+10},{y} l26,34" stroke="#2f9a66" stroke-width="12" stroke-linecap="round"/>' for x, y in ((120, 912), (230, 902), (350, 892), (470, 890), (590, 896)))
          + '<path d="M40,916 Q200,880 360,880 Q480,874 520,888 Q420,896 300,900 Q160,908 40,926Z" fill="#f7fbff"/>')
    return (f'<g id="startpine"><g transform="translate(-20,1420) scale(1.3)">{pine(0,0,1.0)}</g>'
            f'<g id="branch">{br}<g id="brsnow" transform="translate({BR_SNOW[0]},{BR_SNOW[1]})">{lump(1.6)}</g></g><g id="crumbs" opacity="0">' + "".join(f'<circle cx="{BR_SNOW[0]+dx}" cy="{BR_SNOW[1]+10}" r="{r}" fill="#ffffff" stroke="#c9d8f2" stroke-width="2"/>' for dx, r in ((-40, 9), (10, 7), (46, 8))) + '</g></g>')
def sled_back():
    post = (f'<path d="M{MX+30},{G+10} C{MX+40},{G-150} {MX+36},{MY+60} {MX+20},{MY+14}" stroke="url(#gSnWood)" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<rect x="{MX-80}" y="{MY}" width="150" height="18" rx="9" fill="url(#gSnWood)"/><circle cx="{MX-80}" cy="{MY+9}" r="12" fill="#ffd23f"/><circle cx="{MX+70}" cy="{MY+9}" r="12" fill="#ffd23f"/>')
    seatback = f'<path d="M80,{G-6} L1000,{G-6} L990,{G+40} L92,{G+40}Z" fill="#b3743c"/>'
    return seatback + post
def sled_front():
    P = f"M70,{G} Q60,{G+70} 110,{G+104} L960,{G+104} Q1012,{G+70} 1004,{G}Z"
    bells = "".join(f'<g class="jb" transform="translate({x},{G+18})"><g class="jbi"><circle r="15" fill="url(#gSnBell)"/><path d="M-8,4 h16" stroke="#9a6a10" stroke-width="4" stroke-linecap="round"/><circle cx="-5" cy="-6" r="4" fill="#fff8d0"/></g></g>' for x in range(150, 960, 84))
    runner = (f'<path d="M84,{G+104} L96,{G+150} M520,{G+104} L520,{G+150} M940,{G+104} L928,{G+150}" stroke="url(#gSnWood)" stroke-width="16" stroke-linecap="round"/>'
              f'<path d="M1010,{G+150} L80,{G+150} C10,{G+150} -6,{G+80} 30,{G+40} C60,{G+6} 40,{G-120} 70,{G-180} C92,{G-224} 140,{G-226} 150,{G-196}" stroke="url(#gSnRun)" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="M1006,{G+144} L84,{G+144}" stroke="#ffd0c4" stroke-width="5" opacity=".7"/>')
    return (f'<g filter="url(#f3d)"><path d="{P}" fill="url(#gSnRed)"/></g>'
            f'<path d="M100,{G+56} H974" stroke="#ffd23f" stroke-width="8" stroke-dasharray="2 22" stroke-linecap="round"/>'
            f'<path d="M80,{G+6} H994" stroke="#fff3dd" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M520,{G+30} l10,22 24,3 -17,17 4,24 -21,-11 -21,11 4,-24 -17,-17 24,-3Z" fill="#ffd23f"/>'
            + runner + f'<path d="M120,{G+18} H960" stroke="#c23a2c" stroke-width="6"/>' + bells)
def big_bell():
    x, y = BELL
    bell = (f'<g id="bell" transform="rotate(0 {x} {y})"><path d="M{x},{y} v16" stroke="#7a4a1e" stroke-width="6"/>'
            f'<path d="M{x-44},{y+80} C{x-40},{y+22} {x-24},{y+14} {x},{y+14} C{x+24},{y+14} {x+40},{y+22} {x+44},{y+80} Q{x},{y+92} {x-44},{y+80}Z" fill="url(#gSnBell)"/>'
            f'<path d="M{x-48},{y+80} Q{x},{y+96} {x+48},{y+80}" stroke="#e0a019" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y+92}" r="11" fill="#c98a10"/><ellipse cx="{x-16}" cy="{y+40}" rx="7" ry="20" fill="#fff8d0" opacity=".7"/>'
            f'<path d="M{x-30},{y+12} q-12,-14 0,-22 q14,10 0,22 M{x+30},{y+12} q12,-14 0,-22 q-14,10 0,22" fill="#e8503f"/></g>')
    return bell
def rope_d(kx, ky):
    x, y = BELL; return f"M{x+8},{y+96} Q{(x+kx)/2+10:.0f},{(y+96+ky)/2+16:.0f} {kx:.0f},{ky:.0f}"
KNOB0 = (196, 1404)
def flake_layer():
    rnd = random.Random(49); o = ""
    for i in range(26):
        x = rnd.randint(20, 1060); r = rnd.choice((5, 6, 7, 8, 10)); o += f'<circle class="fl" id="fl{i}" cx="{x}" cy="0" r="{r}" fill="#ffffff" opacity=".9"/>'
    return f'<g id="flakes">{o}</g>'
def spray(i, x):
    return f'<g id="spr{i}" opacity="0">' + "".join(f'<circle cx="{x+dx}" cy="{G+148+dy}" r="{r}" fill="#ffffff"/>' for dx, dy, r in ((0, 0, 14), (30, -26, 10), (-20, -34, 8), (56, -8, 9), (14, -58, 6))) + '</g>'
def flurry():
    rnd = random.Random(7)
    return '<g id="flurry" opacity="0" filter="url(#fFlur)">' + '<rect x="-100" y="-100" width="1280" height="2120" fill="#f7fbff" opacity=".55"/>' + "".join(f'<circle cx="{rnd.randint(-60,1140)}" cy="{rnd.randint(-60,1980)}" r="{rnd.randint(160,320)}" fill="url(#gFlur)"/>' for _ in range(30)) + '</g>'

# ---------------- build
def build():
    tl('const S=(s,v,t)=>tl.set(s,{attr:{transform:v}},t);')
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set("#cam",{transformOrigin:"50% 70%"});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:0}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#g-sweat, #g-cap, #g-armL .sleeve, #g-armR .sleeve, #g-armL .gmit, #g-armR .gmit",{opacity:1});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0); tl.to("#mbob",{{y:-6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.12);')
    for k in range(int(DUR / 3)):
        t = 2.9 + k * 3.1
        if t < DUR - 1.5: tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # snowfall: every flake falls on its own clock (finite repeats, seeded)
    rnd = random.Random(490)
    for i in range(26):
        d = rnd.uniform(5.5, 9.0); off = rnd.uniform(0, d); n = int((DUR + off) / d) + 1; dx = rnd.choice((-60, -30, 30, 60))
        u = off / d; y0 = -30 + 2010 * u
        tl(f'tl.fromTo("#fl{i}",{{y:{y0:.0f},x:{dx*u:.0f}}},{{y:1980,x:{dx},duration:{d-off:.2f},ease:"none",immediateRender:false}},0);')
        tl(f'tl.fromTo("#fl{i}",{{y:-30,x:0}},{{y:1980,x:{dx},duration:{d:.2f},repeat:{n},ease:"none",immediateRender:false}},{d-off:.2f});')
    # computed motion
    fr("#mtn", lambda t: f"translate({(X(t)*.12) % TW - TW:.1f},0)"); fr("#bank", lambda t: f"translate({(X(t)*.5) % TW - TW:.1f},0)")
    fr("#fsnow", lambda t: f"translate({(X(t)*1.2) % TW - TW:.1f},0)"); fr("#startpine", lambda t: f"translate({min(X(t)*2.6, 1500):.1f},0)")
    fr("#sled", bob)
    C = CUE
    # ===== HOOK (frame 1: snow wobbling on the branch above Golu; Golu looks up)
    tl('gsap.set("#wHook",{opacity:1,scale:1}); tl.set("#wHook",{opacity:1,scale:1},0); gsap.set("#gwrap .pup",{x:2,y:-16}); gsap.set(".bpup",{x:6,y:-8}); gsap.set(".mpup",{x:-5,y:-3});')
    tl('tl.set("#gwrap .pup",{x:2,y:-16},0); tl.set(".bpup",{x:6,y:-8},0); tl.set(".mpup",{x:-5,y:-3},0);')
    tl('tl.fromTo("#branch",{y:0},{y:8,duration:.12,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false},0.02); tl.set("#crumbs",{opacity:1},0.04); tl.fromTo("#crumbs",{y:0},{y:620,duration:.7,ease:"power2.in",immediateRender:false},0.04); tl.set("#crumbs",{opacity:0},0.74);')
    p = T["plop"]
    tl(f'tl.to("#startpine",{{opacity:0,duration:.8,ease:"power1.in"}},{f(T["go"]+.7)}); tl.set("#startpine",{{opacity:1}},{f(T["wipe"]+.15)});')
    tl(f'tl.set("#brsnow",{{opacity:0}},{f(p-.02)});'); fly("#flyS", p - .02, BR_SNOW, (GSNOW[0], GSNOW[1] + 4), 0, 0, 1.6, 1.6 * GS, .26, mid=((BR_SNOW[0] + GSNOW[0]) / 2, BR_SNOW[1] + 40))
    tl(f'tl.set("#g-snow",{{opacity:1}},{f(p+.24)});')
    tl(f'tl.fromTo("#branch",{{y:0}},{{y:-14,duration:.1,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(p)});')
    tl(f'tl.fromTo("#rgolu",{{scaleY:1}},{{scaleY:.9,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(p+.24)});')
    ears = lambda t, a: tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:{-a},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:{a},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t+.04)});')
    ears(p + .26, 20); look(0, p + .26, -16); blook(8, p + .3, -6); trunk(-30, p + .28, .15); trunk(0, C["h1"] + .9, .3)
    card("wHook", 0, C["m1"] - .2)
    happy(END("h1") - .1, T["shake"])
    sh = T["shake"]
    tl(f'tl.fromTo("#g-head",{{rotation:-10}},{{rotation:10,svgOrigin:"0 -240",duration:.1,yoyo:true,repeat:4,ease:"sine.inOut",immediateRender:false}},{f(sh)}); tl.to("#g-head",{{rotation:0,svgOrigin:"0 -240",duration:.1}},{f(sh+.5)});')
    tl(f'tl.set("#g-snow",{{opacity:0}},{f(sh+.15)});')
    fly("#flyS", sh + .15, (GSNOW[0], GSNOW[1] + 4), HAT_P, 0, -8, 1.6 * GS, HATS * MS, .47, mid=(760, 900))
    h = T["hat"]; tl(f'tl.set("#m-hat",{{opacity:1}},{f(h)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h)});')
    sparkle_at(0, h); look(13, sh + .3, -10); blook(12, sh + .3, -6); mlook(0, h + .2, -14)
    card("wHat", C["m1"] - .05, END("m1") + .1); mtalk("m1"); m_wing(C["m1"], 3)
    tl(f'tl.fromTo("#m-hatz",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.08,.94)"}},duration:.22,yoyo:true,repeat:{int(D["m1"]/.22)},ease:"sine.inOut",immediateRender:false}},{f(C["m1"])});')
    happy(C["m1"] + .1, END("m1")); bhappy(C["m1"] + .1, END("m1"))
    # sit + hold on -> slide
    g = C["g1"]; card("wHold", g, C["k1"] - .02); look(-10, g, 4); blook(12, g, 2); mlook(-10, g, 4)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:6,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(g+.1)});')
    tl(f'tl.fromTo("#g-armL .gmit, #g-armR .gmit",{{scale:1}},{{scale:1.14,transformOrigin:"50% 50%",duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(g+.2)});')
    g_nod(g + .6); sparkle_at(1, g + .25)
    k = C["k1"]; card("wSlide", k, T["V0"] - .06); happy(k, T["V0"]); bhappy(k, T["V0"]); look(-13, k + .3, 0)
    tl(f'tl.to("#cam",{{scale:1.04,duration:.5,ease:"power2.out"}},{f(k)}); tl.to("#cam",{{scale:1,duration:.6,ease:"power2.inOut"}},{f(k+.6)});')
    # verses
    seq = [l[0] for l in LYR]
    for n, l in enumerate(seq):
        nxt = CUE[seq[n + 1]] if n < 7 and seq[n + 1] != "e1" else (END(l) + .15 if l == "v4" else T["fast1"] + .35)
        card("l" + l, CUE[l] - .06, nxt - .06)
        sw = 10 if n % 2 else -10; look(sw, CUE[l], 2); blook(-sw, CUE[l], 0)
        tl(f'tl.fromTo("#g-trunk",{{rotation:0}},{{rotation:-14,svgOrigin:"0 -352",duration:.5,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE[l]+.4)});')
    def jingle(t, n=4, gap=.25):
        tl(f'tl.fromTo(".jbi",{{rotation:-14}},{{rotation:14,transformOrigin:"50% 0%",duration:{gap/2:.3f},yoyo:true,repeat:{2*n-1},stagger:.03,ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to(".jbi",{{rotation:0,duration:.1}},{f(t+n*gap+.1)});')
    for l in ("v1", "v2", "e1", "e2"): jingle(CUE[l], 4, .25)
    m_wing(C["v2"] + .2, 3); happy(C["v3"], C["v3"] + 1.9); bhappy(C["v3"], C["v3"] + 1.9)
    tl(f'tl.fromTo("#rgolu",{{rotation:-4}},{{rotation:4,svgOrigin:"0 0",duration:.5,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(C["v3"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.2}},{f(C["v3"]+2)});')
    trunk(-40, C["v4"] + .2, .25); trunk(0, END("v4") + .1, .3); sparkle_at(2, C["v4"] + .3)
    # Bunny: foot tap, reach for the rope, STOP, ask, wait for two nods -> ring
    tp = T["tap"]; b_hop(tp, 10, .1); b_hop(tp + .22, 10, .1); blook(-12, tp, -6)
    barm("L", 70, tp + .2, .2); barm("L", 30, tp + .55, .25, "power2.out")
    b = C["b1"]; card("wTurn", b - .05, C["g2"] - .05); blook(12, b, -2); look(-13, b + .1, 2)
    nd = T["nod"]; g_nod(nd); g_nod(nd + .32); happy(nd, END("g2"))
    g = C["g2"]; card("wRing", g, T["E0"] - .1)
    r = T["ring"]; barm("L", 105, r - .45, .25); blook(-12, r - .4, -8)
    kn0 = KNOB0
    def knob(t):
        if t < r - .2: return kn0
        if t < r: u = (t - r + .2) / .2; return (kn0[0] - 18 * u, kn0[1] - 22 * u)
        if t < r + .25: u = (t - r) / .25; return (kn0[0] - 18 + 6 * u, kn0[1] - 22 + 30 * u)
        if t < r + .6: u = (t - r - .25) / .35; return (kn0[0] - 12 + 12 * u, kn0[1] + 8 - 8 * u)
        return kn0
    fr("#rope", lambda t: f"translate(0,0)", 0, .01)
    last = None
    for i in range(NF + 1):
        t = i / FPS
        if t < r - .3 or t > r + .7: continue
        kx, ky = knob(t); d = rope_d(kx, ky)
        if d != last:
            tl(f'tl.set("#ropeP",{{attr:{{d:"{d}"}}}},{max(0,t-.004):.4f}); tl.set("#ropeK",{{attr:{{transform:"translate({kx:.1f},{ky:.1f})"}}}},{max(0,t-.004):.4f});'); last = d
    barm("L", 88, r, .2, "power2.in"); barm("L", 0, r + .7, .3, "power2.inOut")
    tl(f'tl.to("#bell",{{attr:{{transform:"rotate(-18 {BELL[0]} {BELL[1]})"}},duration:.12,ease:"power2.out"}},{f(r)}); tl.to("#bell",{{attr:{{transform:"rotate(14 {BELL[0]} {BELL[1]})"}},duration:.22,ease:"sine.inOut"}},{f(r+.12)}); tl.to("#bell",{{attr:{{transform:"rotate(-8 {BELL[0]} {BELL[1]})"}},duration:.22,ease:"sine.inOut"}},{f(r+.34)}); tl.to("#bell",{{attr:{{transform:"rotate(0 {BELL[0]} {BELL[1]})"}},duration:.3,ease:"sine.out"}},{f(r+.56)});')
    sparkle_at(3, r + .05); bhappy(r + .05, T["E0"] + .4); b_hop(r + .15, 22); jingle(r + .05, 3, .25)
    tl(f'tl.fromTo("#ring1",{{opacity:.9,attr:{{transform:"translate({BELL[0]},{BELL[1]+56}) scale(.4)"}}}},{{opacity:0,attr:{{transform:"translate({BELL[0]},{BELL[1]+56}) scale(1.6)"}},duration:.6,ease:"power2.out",immediateRender:false}},{f(r+.04)});')
    # English chorus: faster ride, spray, speed lines
    for j in range(30):
        t = t_f0 + .6 + j * .3
        if t < t_f1 - .1:
            for i in (0, 1): tl(f'tl.fromTo("#spr{i}",{{opacity:.95,x:-10,y:10}},{{opacity:0,x:80,y:-40,duration:.4,ease:"power1.out",immediateRender:false}},{f(t+i*.15)});')
    nsp = max(1, int((t_f1 - t_f0 - .7) / .5) - 1)
    tl(f'tl.set(".speed",{{opacity:.9}},{f(t_f0+.6)}); tl.fromTo(".speed",{{x:-800}},{{x:900,duration:.5,repeat:{nsp},stagger:.13,ease:"none",immediateRender:false}},{f(t_f0+.6)}); tl.to(".speed",{{opacity:0,duration:.2}},{f(t_f1)});')
    for a in (t_f0 + .8, t_f0 + 2.0, t_f0 + 3.2, t_f0 + 4.4, t_f0 + 5.6, t_f0 + 6.8): ears(a, 16)
    tl(f'tl.fromTo("#m-wing",{{rotation:0}},{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:11,immediateRender:false}},{f(C["e3"])});')
    happy(C["e1"], C["e2"] + 1.6); bhappy(C["e1"] + .2, C["e3"] + 1.4); look(-13, C["e1"], -6); blook(12, C["e3"], -4)
    # twist: one-ELEPHANT open sleigh
    m = C["m2"]; card("wEle", m - .05, C["g3"] - .05); mtalk("m2"); mlook(-14, m, 4)
    tl(f'tl.to("#m-wing",{{rotation:-88,svgOrigin:"-24 -140",duration:.2,ease:"back.out(2)"}},{f(m+.1)}); tl.to("#m-wing",{{rotation:0,svgOrigin:"-24 -140",duration:.25}},{f(END("m2"))});')
    lk = T["look"]; blook(12, lk, 0); look(0, lk, 4)
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(lk)}); tl.set("#g-worry",{{opacity:1}},{f(lk)}); tl.set("#g-brow",{{opacity:1}},{f(C["g3"])}); tl.set("#g-worry",{{opacity:0}},{f(C["g3"])});')
    tl(f'tl.fromTo("#rgolu",{{scaleY:1}},{{scaleY:1.06,svgOrigin:"0 0",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(lk+.2)});')
    g = C["g3"]; card("wNo", g, END("g3") + .3); happy(g + .1, END("g3") + .4); bhappy(g + .2, END("g3") + .4); trunk(-44, g + .1, .25); trunk(0, END("g3") + .35, .3)
    g_hop(g + .15, 22); g_hop(g + .6, 14); ears(g + .2, 18); b_hop(g + .3, 18); sparkle_at(4, g + .2)
    # recap pairs
    for j, (gi, mi) in enumerate((("r1", "r2"), ("r3", "r4"), ("r5", "r6"))):
        i = RECAP[j][0]
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(C[gi]-.05)});')
        tl(f'tl.fromTo("#{i} .pen",{{scale:1}},{{scale:1.16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(C[mi]+.05)});')
        mtalk(mi)
        tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.1,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(C["r7"]+D["r7"]*j/3)});')
        tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18}},{f(END("r7")+.12)});')
    jingle(C["r1"], 2, .25); trunk(-30, C["r5"], .2); trunk(0, END("r5") + .2, .25); look(-13, C["r2"], -8); look(0, C["r7"], 4)
    happy(C["r7"], END("r7")); bhappy(C["r7"], END("r7"))
    # viewer question + pause
    x = C["x1"]; card("wYou", x, C["x2"] - .02); look(0, x, 6); blook(0, x, 4); mlook(0, x, 6)
    tl(f'tl.fromTo("#wYou .hi",{{scale:1}},{{scale:1.06,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(T["pause"]+.05)});')
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(C["x2"]-.2)});')
    # again -> snow-flurry wipe -> back to the start pine, the snow lump flies back onto the branch
    card("wAg", C["x2"], T["wipe"] + .05); happy(C["x2"], T["wipe"]); bhappy(C["x3"], T["wipe"])
    w = T["wipe"]
    tl(f'tl.fromTo("#flurry",{{opacity:0,scale:.6}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.2,ease:"power2.in",immediateRender:false}},{f(w-.05)}); tl.to("#flurry",{{opacity:0,duration:.35,ease:"power2.out"}},{f(w+.25)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(w+.3)});')
    fly("#flyS", w + .3, HAT_P, BR_SNOW, -8, 0, HATS * MS, 1.6, .5, mid=(740, 960))
    tl(f'tl.set("#brsnow",{{opacity:1}},{f(w+.8)});')
    tl(f'tl.to("#gwrap .pup",{{x:2,y:-16,duration:.25}},{f(w+.5)}); tl.to(".bpup",{{x:6,y:-8,duration:.25}},{f(w+.5)}); tl.to(".mpup",{{x:-5,y:-3,duration:.25}},{f(w+.5)});')
    word_in("wHook", DUR - .45)
    t = 3.4
    while t < DUR - 1.2:
        for s, o in (("#gwrap .pup", 0), (".mpup", 1.9), (".bpup", 1.3)):
            tl(f'tl.to("{s}",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+o)});')
        t += 3.2
    def lipsync(Lv, mouth, rest, origin, scales, lag=0):
        Lv = list(Lv)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            if v == prev: continue
            tt = round((i + lag) / lips["fps"], 3)
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = v
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    kb = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]       # Bunny sings along with the off-screen kids' chorus
    lipsync(kb, "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MX},{MY}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = f'<g transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
    bunny = f'<g transform="translate({BX},{BY}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    rope = (f'<g id="rope"><path id="ropeP" d="{rope_d(*KNOB0)}" stroke="#c98a48" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<g id="ropeK" transform="translate({KNOB0[0]},{KNOB0[1]})"><rect x="-9" y="-4" width="18" height="30" rx="8" fill="#e8503f"/><rect x="-5" y="0" width="4" height="22" rx="2" fill="#fff" opacity=".5"/></g></g>')
    shadow = '<ellipse cx="540" cy="1626" rx="520" ry="26" fill="#9fb4dc" opacity=".45"/>'
    sled = (f'<g id="sled">{shadow}{sled_back()}{mithu}{golu}{bunny}<g>{sled_front()}</g>{big_bell()}{rope}'
            f'<g id="ring1" opacity="0"><circle r="40" fill="none" stroke="#fff3a0" stroke-width="7" stroke-dasharray="12 12"/></g></g>')
    sky = (f'<rect y="-60" width="1080" height="1420" fill="url(#gSnSky)"/>'
           f'<g><circle cx="862" cy="790" r="170" fill="url(#gSnSunH)"/><circle cx="862" cy="790" r="66" fill="url(#gSnSun)"/>'
           '<g stroke="#8a5a1a" stroke-width="5" fill="none" stroke-linecap="round"><path d="M836,786 q10,-10 20,0"/><path d="M870,786 q10,-10 20,0"/><path d="M846,806 q16,14 32,0"/></g>'
           '<ellipse cx="826" cy="800" rx="10" ry="6" fill="#ffb3a7" opacity=".7"/><ellipse cx="898" cy="800" rx="10" ry="6" fill="#ffb3a7" opacity=".7"/></g>'
           + "".join(f'<g opacity=".95"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.45:.0f}" fill="#ffffff"/><ellipse cx="{x-r*.4:.0f}" cy="{y-r*.22:.0f}" rx="{r*.5:.0f}" ry="{r*.42:.0f}" fill="#ffffff"/><ellipse cx="{x+r*.3:.0f}" cy="{y-r*.28:.0f}" rx="{r*.45:.0f}" ry="{r*.4:.0f}" fill="#ffffff"/></g>' for x, y, r in ((150, 730, 100), (1000, 1040, 60))))
    world = (f'{sky}<g id="mtn"><g filter="url(#fblurH)">{two(mtn_tile())}</g></g>'
             f'<g id="bank"><g filter="url(#fblurM)">{two(bank_tile())}</g></g>'
             f'<rect x="-40" y="1408" width="1160" height="560" fill="url(#gSnFront)"/>'
             f'<g id="fsnow">{two(front_tile())}</g>{start_scene()}')
    speed_l = "".join(f'<path class="speed" d="M{x},{y} h{w}" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0"/>' for x, y, w in ((300, 1240, 220), (500, 1300, 180), (200, 1700, 260), (560, 1760, 220)))
    spk = "".join(sparkle(f"sp{k}", x, y, 1.0) for k, (x, y) in enumerate((HAT_P, (440, 1300), (560, 960), (BELL[0] + 40, BELL[1] + 40), (700, 1000))))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}</defs>
{world}{speed_l}
{sled}
{spray(0, 960)}{spray(1, 760)}
{flake_layer()}
{spk}
<g id="flyS" opacity="0" transform="{tfr(*BR_SNOW)}">{lump()}</g>
</svg>'''
    fsvg = f'<svg id="fsvg" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;inset:0"><defs>{rg("gFlur", [(0, "#ffffff"), (.55, "#f4f8ff"), (1, "#dbe7fa")], "38%", "28%", "80%")}<filter id="fFlur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="8"/></filter></defs>{flurry()}</svg>'
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfe6f8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#stage,#cam,#world,#ovl{position:absolute;inset:0}
.word{position:absolute;left:40px;width:1000px;top:400px;text-align:center;line-height:1.1;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,250,240,.93);border-radius:48px;padding:8px 40px 14px;box-shadow:0 8px 0 rgba(20,20,60,.14)}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.16)}
.word .en{font-size:72px;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill;margin-top:2px}
.lyr .hi{font-size:100px}.lyr .en{font-size:56px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#recap{position:absolute;top:404px;left:60px;width:960px;display:flex;justify-content:space-between}
.pill{width:300px;background:rgba(255,250,240,.96);border-radius:40px;text-align:center;padding:12px 8px 14px;box-shadow:0 8px 0 rgba(20,20,60,.16);white-space:nowrap}
.pill .phi{font-size:70px;font-weight:800;line-height:1.2}.pill .pen{font-size:58px;font-weight:800;color:#1565c0;line-height:1.05}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 860 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam">{svg}</div><div id="ovl">{overlays()}{fsvg}</div></div>
</div>
<script>
{fit}
const tl = gsap.timeline({{paused:true}});
{chr(10).join(J)}
tl.set({{}},{{}},{DUR});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''
h = html(); open(f"{PROJ}/index.html", "w").write(h); print("ok", len(J), len(h), "DUR", DUR, "hat", HAT_P)
