"""Golu & Dost Ep 50 — गोलू मस्ती #2: गुब्बारा वापस आया! | Golu Masti #2: The Boomerang Balloon (silent slapstick).
Set: Golu's courtyard आँगन (Ep46) re-lit at winter GOLDEN HOUR, New-Year paper bunting garland under the eave + a paper party hat.
A red balloon (no string) keeps landing BOING on Golu's head: (1) head-bump up -> drifts back, (2) Bunny asks, waits, swats -> pinball
eave/pole/door -> back, (3) big trunk blow -> rockets out of frame, the gust flips the party hat onto Mithu (hat #43) -> slow burn -> falls back,
TWIST: it rubs on his woolly sweater and STICKS (static), tuft stands up -> everyone laughs WITH him -> hat bowed back -> balloon floats up and
drops = frame 1. Balloon + Golu shake/hops are computed in Python and written as per-frame sets (30 fps, 4 ms early).
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5; FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')     # Ep20 sweater (the wool = static)
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
# tuft: wrap the two curls (#g-tuft) + NEW standing-up static tuft (#g-zap: straight hairs + gold twinkles)
TU1 = '<path d="M-14,-532 q-6,-40 20,-44 q20,0 12,24" stroke="#6688dd" stroke-width="10" fill="none" stroke-linecap="round"/>'
TU2 = '<path d="M12,-534 q10,-34 34,-26 q14,10 0,26" stroke="#6688dd" stroke-width="10" fill="none" stroke-linecap="round"/>'
assert TU1 in GOLU and TU2 in GOLU
GOLU = GOLU.replace(TU1, '<g id="g-tuft">' + TU1).replace(TU2, TU2 + '</g>')
def tw(x, y, s, c="#ffd23f"):
    return f'<path d="M0,-20 L5,-5 L20,0 L5,5 L0,20 L-5,5 L-20,0 L-5,-5Z" fill="{c}" transform="translate({x},{y}) scale({s})"/>'
ZAP = ('<g id="g-zap" opacity="0">' + "".join(f'<path d="M{x0},-532 L{x1},{y1}" stroke="#6688dd" stroke-width="10" stroke-linecap="round"/>'
       for x0, x1, y1 in ((-16, -40, -618), (2, -2, -632), (20, 36, -620), (34, 66, -600)))
       + '<g id="g-zapt">' + tw(-62, -640, 1.0) + tw(70, -640, .8, "#fff3b0") + tw(4, -672, .7) + '</g></g>')
GOLU = GOLU.replace('<g id="g-tuft">', ZAP + '<g id="g-tuft">', 1)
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
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gCrown", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "25%", "85%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffd27a"), (1, "#ffb347")], "40%", "38%", "65%"),
    rg("gGlowS", [(0, "#fff3c4"), (.45, "#fff3c488"), (1, "#fff3c400")], "50%", "50%", "50%"),
    rg("gHillA", [(0, "#e3cfe6"), (1, "#c3a7d6")], "40%", "20%", "80%"),
    rg("gTree", [(0, "#b8d88a"), (.6, "#7dbb5e"), (1, "#4f8f45")], "40%", "30%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    # NEW: glossy red balloon + party hat
    rg("gBal", [(0, "#ffb3b8"), (.35, "#ff5a68"), (.8, "#e3263c"), (1, "#a81428")], "34%", "28%", "78%"),
    rg("gPuff", [(0, "#ffffff"), (.7, "#f4f8ff"), (1, "#dfe9fa")], "40%", "35%", "70%"),
    lg("gSkyG", [(0, "#9ec3ea"), (.55, "#f6d6c2"), (1, "#ffe9c7")]),
    lg("gWallC", [(0, "#fff0d6"), (1, "#f2cfa0")]),
    lg("gEave", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gFloor", [(0, "#f8d9a8"), (1, "#e2ad78")]),
    lg("gDoor", [(0, "#5aa6e8"), (1, "#2f6fb8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gWinC", [(0, "#ffe2c0"), (1, "#f6b98a")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
    lg("gWarm", [(0, "#ffd9a0"), (1, "#ffb070")]),
])

# ---------------- layout (world coords; world zoom 1.2) ----------------
GX, GY, GS = 470, 1760, .8
BUN = (840, 1636); BS = .52
MI = (180, 1120); MS = .7
HAT = (MI[0] + 16 * MS, MI[1] - 250 * MS)       # world centre of Mithu's hat
Z, X0, Y0 = 1.2, 90, 340
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
HEADTOP = GY - 536 * GS                          # top of Golu's head (world)
BR = 78                                          # balloon half-height
BX = GX + 6
REST = (BX, HEADTOP + 6 - BR)                    # balloon centre resting on his head
SQ = (BX, HEADTOP + 6 - BR * .8)                 # squashed on his head (sy .8)
HANG = (480, 1114)                               # the empty nail's spot (ghost balloon)
NAILS = [110, 300, 480, 660, 850, 1010]; NY = 1026
HATL = (300, NY + 4)                             # party hat hanging on the garland (apex at the nail)
STICK = (380, 1276, -25)                         # stuck on the upper-left of his head

# ---------------- art ----------------
def balloon():
    return ('<ellipse cx="0" cy="0" rx="66" ry="78" fill="url(#gBal)"/>'
            '<path d="M-8,76 L8,76 L12,90 L-12,90Z" fill="#c41f35"/>'
            '<ellipse cx="-24" cy="-34" rx="16" ry="26" fill="#fff" opacity=".55" transform="rotate(24 -24 -34)"/>'
            '<circle cx="-6" cy="-58" r="6" fill="#fff" opacity=".7"/>'
            '<path d="M38,22 q8,18 -8,34" stroke="#ff9aa4" stroke-width="5" fill="none" stroke-linecap="round" opacity=".6"/>')
def party_hat(s=1.0):
    return (f'<g transform="scale({s})"><path d="M0,-118 L46,0 Q0,14 -46,0Z" fill="#6fd0ff"/>'
            '<clipPath id="phc"><path d="M0,-118 L46,0 Q0,14 -46,0Z"/></clipPath>'
            '<g clip-path="url(#phc)"><path d="M-60,-30 L60,-70 L60,-50 L-60,-10Z M-60,-80 L60,-120 L60,-100 L-60,-60Z" fill="#ff5fa2"/>'
            '<circle cx="-14" cy="-36" r="6" fill="#ffd23f"/><circle cx="16" cy="-70" r="5" fill="#ffd23f"/><circle cx="20" cy="-20" r="5" fill="#fff"/></g>'
            '<path d="M-46,0 Q0,14 46,0" stroke="#ffd23f" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<circle cx="0" cy="-122" r="14" fill="#ffd23f"/><circle cx="-4" cy="-126" r="5" fill="#fff8c8"/>'
            '<path d="M-10,-50 L-4,-92" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/></g>')
def garland():
    cols = ["#ff5fa2", "#ffd23f", "#3fc6c0", "#a77bf0", "#ff9a3c", "#5aa6e8"]
    out = ""; ci = 0
    for a, b in zip(NAILS, NAILS[1:]):
        m = (a + b) / 2; sag = 52
        out += f'<path d="M{a},{NY} Q{m},{NY + 2*sag} {b},{NY}" stroke="#fff6e0" stroke-width="4" fill="none"/>'
        for j in range(1, 6):
            u = j / 6; x = (1-u)**2*a + 2*(1-u)*u*m + u*u*b; y = (1-u)**2*NY + 2*(1-u)*u*(NY+2*sag) + u*u*NY
            out += f'<path d="M{x-17:.0f},{y:.0f} L{x+17:.0f},{y:.0f} L{x:.0f},{y+40:.0f}Z" fill="{cols[ci % 6]}"/>'; ci += 1
    for x in NAILS:
        out += f'<circle cx="{x}" cy="{NY}" r="7" fill="#8a5a30"/>'
    out += f'<rect x="{HANG[0]-8}" y="{NY-2}" width="16" height="20" rx="4" fill="#e3263c"/>'     # the empty red clip = the balloon's spot
    return out
def courtyard():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(830,905) scale(.48)"><circle r="240" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    far = ('<g filter="url(#fblurH)"><ellipse cx="220" cy="1040" rx="520" ry="120" fill="url(#gHillA)"/><ellipse cx="900" cy="1060" rx="480" ry="130" fill="url(#gHillA)"/>'
           '<circle cx="700" cy="960" r="80" fill="url(#gTree)"/><circle cx="620" cy="985" r="60" fill="url(#gTree)"/></g>')
    wall = ('<rect x="0" y="1010" width="1080" height="440" fill="url(#gWallC)"/>'
            '<path d="M-20,1022 L1100,1022 L1100,980 Q540,968 -20,980Z" fill="url(#gEave)"/>'
            + "".join(f'<path d="M{x},984 q20,-12 40,0" stroke="#c7563f" stroke-width="5" fill="none"/>' for x in range(-10, 1100, 40)) +
            '<path d="M-20,1020 L1100,1020" stroke="#ffe2c0" stroke-width="5" opacity=".7"/>'
            '<rect x="372" y="1110" width="150" height="150" rx="18" fill="#8a5a30"/><rect x="384" y="1122" width="126" height="126" rx="12" fill="url(#gWinC)"/>'
            '<path d="M447,1122 V1248" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="352" y="1104" width="22" height="162" rx="8" fill="#3f8ef0"/><rect x="520" y="1104" width="22" height="162" rx="8" fill="#3f8ef0"/>'
            '<rect x="812" y="1120" width="176" height="330" rx="70" fill="#9a6a3a"/><rect x="826" y="1136" width="148" height="314" rx="60" fill="url(#gDoor)"/>'
            '<path d="M900,1140 V1450" stroke="#2a5fa0" stroke-width="6"/><circle cx="885" cy="1300" r="8" fill="#ffd24a"/><circle cx="915" cy="1300" r="8" fill="#ffd24a"/>'
            + "".join(f'<path d="M{x},1122 q-9,22 0,40 q9,-18 0,-40Z" fill="#4cb35a"/><circle cx="{x}" cy="1118" r="8" fill="#ff9a1a"/>' for x in range(822, 990, 24)) +
            '<rect x="0" y="1440" width="1080" height="16" fill="#d9b07e"/>'
            # warm golden light on the wall
            '<path d="M1080,1010 L620,1450 L1080,1450Z" fill="#ffd08a" opacity=".22" style="mix-blend-mode:screen"/>')
    floor = ('<rect x="0" y="1450" width="1080" height="560" fill="url(#gFloor)"/>'
             + "".join(f'<path d="M{540 + (x-540)*0.55:.0f},1456 L{x},2000" stroke="#d6a070" stroke-width="3" opacity=".5"/>' for x in range(-600, 1700, 180)) +
             "".join(f'<path d="M0,{y} H1080" stroke="#d6a070" stroke-width="3" opacity=".45"/>' for y in (1520, 1620, 1760, 1950)) +
             '<ellipse cx="760" cy="1600" rx="420" ry="60" fill="#fff0c8" opacity=".3"/>')
    pole = ('<ellipse cx="180" cy="1468" rx="40" ry="10" fill="#6e6aa0" opacity=".25"/><rect x="170" y="1126" width="20" height="342" rx="8" fill="url(#gWood)"/>'
            '<rect x="150" y="1122" width="60" height="16" rx="8" fill="#a8693a"/><rect x="168" y="1440" width="24" height="30" rx="6" fill="#8a5a30"/>')
    plant = ('<g transform="translate(80,1450)"><ellipse cx="0" cy="8" rx="44" ry="9" fill="#6e6aa0" opacity=".22"/><path d="M-34,-44 L34,-44 L26,6 L-26,6Z" fill="url(#gPot)"/>'
             '<rect x="-38" y="-52" width="76" height="14" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-92" rx="34" ry="42" fill="url(#gPlant)"/><ellipse cx="-22" cy="-70" rx="20" ry="18" fill="url(#gPlant)"/><ellipse cx="22" cy="-72" rx="20" ry="18" fill="url(#gPlant)"/>'
             '<circle cx="-8" cy="-120" r="5" fill="#b06ad0"/><circle cx="10" cy="-112" r="4" fill="#b06ad0"/></g></g>')
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%700}" r="{3+(i%3)}" fill="#fff4d0" opacity=".6"/>' for i in range(20))
    ghost = (f'<g id="ghost" opacity="0" transform="translate({HANG[0]},{HANG[1]})"><ellipse rx="66" ry="78" fill="#ffffff" fill-opacity=".22" stroke="#ffffff" stroke-width="6" stroke-dasharray="14 10"/>'
             '<path d="M-8,78 L8,78 L12,90 L-12,90Z" fill="none" stroke="#fff" stroke-width="4"/></g>')
    hatl = f'<g id="hatL" transform="translate({HATL[0]},{HATL[1] + 118 * .8:.0f})">{party_hat(.8)}</g>'
    return (f'<rect y="-10" width="1080" height="1100" fill="url(#gSkyG)"/>{sun}{cloud("cl0", 200, 820, .6)}{cloud("cl1", 560, 700, .45)}{far}{wall}{floor}{plant}{pole}'
            f'<g id="garl">{garland()}</g>{hatl}{ghost}<g id="motes">{motes}</g>')

def stool():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+60}" rx="92" ry="12" fill="#6e6aa0" opacity=".25"/>'
            f'<rect x="{x-64}" y="{y+8}" width="16" height="50" rx="6" fill="#8a5a30"/><rect x="{x+48}" y="{y+8}" width="16" height="50" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-80}" y="{y-6}" width="160" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-66},{y+2} h132" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

WORDS = [
    ("wBoing", ["बोइंग!"], ["BOING!"], "#e3263c"),
    ("wTap", ["टप!"], ["TAP!"], "#00838f"),
    ("wUh", ["उह-ओह!"], ["UH-OH!"], "#6a1fc2"),
    ("wBop", ["टप-टप-टप!"], ["TAP-TAP-TAP!"], "#00838f"),
    ("wWhoosh", ["फूँ!"], ["WHOOSH!"], "#1e64d0"),
    ("wBoing2", ["बोइंग!"], ["BOING!"], "#e3263c"),
    ("wStuck", ["चिपक गया!"], ["STUCK!"], "#c2185b"),
    ("wHaha", ["हा-हा!"], ["HA-HA!"], "#e65100"),
    ("wBoing3", ["बोइंग!"], ["BOING!"], "#e3263c"),
]
def overlays():
    w = '<div class="badge">गोलू मस्ती #2 · Golu Masti</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    return w

# Mithu's hat #43 = the paper PARTY HAT (Mithu-local, on his crown)
HATG = f'<g id="m-hat"><g transform="translate(16,-226) rotate(-8)">{party_hat(1.25)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
def crown_svg(w=1.0):
    pts = "M-56,0 L-58,-34 L-44,-16 L-28,-50 L-14,-18 L0,-56 L14,-18 L28,-50 L44,-16 L58,-34 L56,0Z"
    return (f'<g transform="scale({w})"><path d="{pts}" fill="url(#gCrown)" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-58" y="-16" width="116" height="18" rx="6" fill="#ffc21c"/>'
            '<circle cx="-30" cy="-7" r="5" fill="#ff5a8a"/><circle cx="0" cy="-7" r="5" fill="#3fa9f5"/><circle cx="30" cy="-7" r="5" fill="#4cc36a"/>'
            '<circle cx="-28" cy="-50" r="5" fill="#ff5a8a"/><circle cx="0" cy="-57" r="6" fill="#3fa9f5"/><circle cx="28" cy="-50" r="5" fill="#ff5a8a"/></g>')
BUNNY = BUNNY.replace('<ellipse cx="-34" cy="-290"', f'<g id="b-crown" transform="translate(0,-318) rotate(-6)">{crown_svg(1.05)}</g><ellipse cx="-34" cy="-290"', 1)
assert 'id="b-crown"' in BUNNY
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def mtalk(lid, d=None): mithu_talk(CUE[lid], d or D[lid])

# ---------------- computed motion: balloon + Golu body offsets ----------------
EASE = {"lin": lambda u: u, "out": lambda u: 1 - (1 - u) ** 2, "in": lambda u: u * u, "io": lambda u: .5 - .5 * math.cos(math.pi * u),
        "out3": lambda u: 1 - (1 - u) ** 3, "back": lambda u: 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2}
# keyframes: (t, x, y, rot, sx, sy, ease-into-this-key, attached)  attached: 0 free, 1 rides on Golu's head (bob/shake/hops)
K = []
def key(t, x, y, r=0, sx=1, sy=1, e="io", att=0): K.append((round(t, 3), x, y, r, sx, sy, e, att))
up1 = (BX, REST[1] - 46)
key(0, *SQ, 0, 1.18, .8, "lin", 1)
key(.12, *up1, 0, .92, 1.1, "out", 1); key(.42, *REST, 0, 1, 1, "in", 1); key(.52, REST[0], REST[1] + 3, 0, 1.06, .95, "out", 1); key(.64, *REST, 0, 1, 1, "io", 1)
tp = T["tap"]
key(tp - .1, *REST, 0, 1, 1, "io", 1); key(tp, REST[0], REST[1] + 4, 0, 1.1, .9, "in", 1)
key(T["hang"], *HANG, 4, 1, 1, "out3"); key(T["hang"] + .3, HANG[0] - 6, HANG[1] + 4, -4, 1, 1, "io"); key(T["drift"], HANG[0] + 2, HANG[1] + 8, 2, 1, 1, "io")
dr = T["land1"] - T["drift"]
for j, (dx, dr_) in enumerate([(26, 8), (-22, -7), (14, 5)], 1):
    key(T["drift"] + dr * j / 4, BX + dx, HANG[1] + 8 + (REST[1] - HANG[1] - 8) * (j / 4) ** 1.5, dr_, 1, 1, "io")
def land(t, att=1, settle=.4):
    key(t, *SQ, 0, 1.18, .8, "in", att); key(t + .12, *up1, 0, .93, 1.08, "out", att); key(t + .3, *REST, 0, 1, 1, "in", att)
    key(t + .38, REST[0], REST[1] + 3, 0, 1.05, .96, "out", att); key(t + settle + .1, *REST, 0, 1, 1, "io", att)
land(T["land1"])
sw = T["swat"]
key(sw - .05, *REST, 0, 1, 1, "io", 1); key(sw, REST[0] + 6, REST[1] + 2, 0, .9, 1.1, "lin", 1)
key(T["c1"], 372, 1066, -20, 1.14, .86, "out")                    # eave (right of Mithu, above him -> he ducks)
key(T["c1"] + .07, 364, 1074, -24, 1, 1, "out")
key(T["c2"], 258, 1300, -40, .84, 1.14, "in")                      # the clothes-pole, BELOW Mithu
key(T["c2"] + .07, 268, 1298, -44, 1, 1, "out")
key(T["c3"], 846, 1262, 20, .84, 1.14, "io")                       # the door
key(T["c3"] + .07, 836, 1258, 24, 1, 1, "out")
land(T["land2"])
bl = T["blow"]
key(bl - .02, *REST, 0, 1, 1, "io", 1); key(bl + .45, 560, 120, 8, .85, 1.25, "out")
key(T["fall"] - .01, 476, 120, 0, .9, 1.15, "lin"); key(T["land3"] - .02, REST[0], REST[1] - 10, 0, .9, 1.15, "in")
land(T["land3"])
ro, ru, st = T["roll"], T["rub"], T["stick"]
key(ro, *REST, 0, 1, 1, "io", 1); key(ro + .22, 300, 1296, -70, 1, 1, "in", 1); key(ru, 232, 1585, -150, 1, 1, "out", 1)
for j in range(3):                                                  # three rubs on the woolly sweater
    a = ru + j * .35
    key(a + .17, 238, 1512, -120 - 40 * j, 1.04, .96, "io", 1); key(a + .35, 232, 1585, -150 - 40 * j, 1, 1, "io", 1)
key(st, *STICK, 1, 1, "out3", 1)
key(st + .08, STICK[0] - 3, STICK[1] + 3, STICK[2], 1.06, .94, "out", 1); key(st + .2, *STICK, 1, 1, "io", 1)
pu = T["pu"]
for p in pu:                                                         # balloon bobs on each "पूँ"
    key(p - .02, *STICK, 1, 1, "io", 1); key(p + .14, STICK[0], STICK[1] - 22, STICK[2] + 6, .96, 1.05, "out", 1); key(p + .34, *STICK, 1, 1, "in", 1)
us = T["unstick"]
key(us, *STICK, 1, 1, "io", 1); key(us + .1, STICK[0] + 4, STICK[1] + 6, STICK[2], 1.06, .94, "out", 1)
key(T["top"], *HANG, 0, 1, 1, "out3"); key(T["top"] + .45, HANG[0] - 2, HANG[1] + 6, -2, 1, 1, "io")
key(DUR - .02, SQ[0], SQ[1] - 14, 0, 1.1, .88, "in", 1)
K.sort(key=lambda k: k[0])
def headbob(t):   # mirrors the #g-head yoyo (y 0..8, BEAT, sine.inOut, start .1) in world units
    if t < .1: return 0
    u = ((t - .1) / BEAT) % 2; u = u if u <= 1 else 2 - u
    return 8 * GS * (.5 - .5 * math.cos(math.pi * u))
SH0 = T["shake"]
def golu_dx(t):   # head shake (Golu-local units)
    if SH0 <= t <= SH0 + .5:
        u = (t - SH0) / .5; return 14 * math.sin(u * 4 * math.pi) * (1 - u * .3)
    return 0
HOPS = [(CUE["g8"] + .05, .2, 10), (CUE["g5"] + .05, .26, 22), (CUE["g5"] + .55, .26, 18), (CUE["g6"] + .05, .2, 12), (CUE["g6"] + 1.1 - (D["g6"] - 1.1 if D["g6"] < 1.1 else 0), .2, 12)]
def golu_dy(t):   # little laugh hops (Golu-local, negative = up)
    for t0, d, h in HOPS:
        if t0 <= t <= t0 + d: return -h * math.sin(math.pi * (t - t0) / d)
    return 0
def bal(t):
    if t <= K[0][0]: k0 = k1 = K[0]
    else:
        k1 = next((k for k in K if k[0] >= t), K[-1]); k0 = K[K.index(k1) - 1] if K.index(k1) > 0 else k1
    if k1[0] == k0[0]: u = 1
    else: u = EASE[k1[6]](max(0, min(1, (t - k0[0]) / (k1[0] - k0[0]))))
    x, y, r, sx, sy = [a + (b - a) * u for a, b in zip(k0[1:6], k1[1:6])]
    att = k0[7] and k1[7]
    if att: x += golu_dx(t) * GS; y += (golu_dy(t) * GS + headbob(t))
    return x, y, r, sx, sy
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def computed():
    prev = None; pg = None
    for i in range(int(DUR * FPS) + 1):
        t = i / FPS; ts = max(0, t - .004)
        x, y, r, sx, sy = bal(t)
        s = f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({sx:.3f},{sy:.3f})"
        if s != prev: tl(f'tl.set("#bl",{{attr:{{transform:"{s}"}}}},{ts:.3f});'); prev = s
        g = (round(golu_dx(t), 1), round(golu_dy(t), 1))
        if g != pg: tl(f'tl.set("#rgolu",{{x:{g[0]},y:{g[1]}}},{ts:.3f});'); pg = g

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set(".qm",{opacity:0});')
    # frame-1 state written as static sets too (so the very first frame is right without any seek)
    tl('gsap.set("#wBoing",{opacity:1,scale:1}); gsap.set("#gsq",{scaleX:1.05,scaleY:.92,svgOrigin:"0 0"}); gsap.set("#g-ear",{rotation:-16}); gsap.set("#g-ear2",{rotation:16}); gsap.set("#g-eyes",{opacity:0}); gsap.set("#g-happy",{opacity:1}); gsap.set("#gwrap .pup",{x:0,y:-16});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    for i, d in enumerate([40, -30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#garl",{{skewX:-.6}},{{skewX:.6,transformOrigin:"50% 0%",duration:1.6,yoyo:true,repeat:{int(DUR/1.6)},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    computed()
    def boing(t, card_id=None, hold=1.1, first=False):
        """balloon lands on his head: Golu squashes, ears flap out, eyes squeeze, impact sparkle, card"""
        if first:
            tl(f'tl.set("#gsq",{{scaleX:1.05,scaleY:.92,svgOrigin:"0 0"}},0); tl.to("#gsq",{{scaleX:1,scaleY:1,svgOrigin:"0 0",duration:.4,ease:"elastic.out(1,.4)"}},0.03);')
            tl('tl.set("#g-ear",{rotation:-16},0); tl.set("#g-ear2",{rotation:16},0); tl.to("#g-ear",{rotation:0,duration:.35,ease:"back.out(3)"},0.05); tl.to("#g-ear2",{rotation:0,duration:.4,ease:"back.out(3)"},0.09);')
            happy(0, .32)
        else:
            tl(f'tl.fromTo("#gsq",{{scaleX:1,scaleY:1}},{{scaleX:1.05,scaleY:.92,svgOrigin:"0 0",duration:.06,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#gsq",{{scaleX:1,scaleY:1,svgOrigin:"0 0",duration:.4,ease:"elastic.out(1,.4)"}},{f(t+.06)});')
            tl(f'tl.to("#g-ear",{{rotation:-16,duration:.06}},{f(t)}); tl.to("#g-ear2",{{rotation:16,duration:.06}},{f(t)}); tl.to("#g-ear",{{rotation:0,duration:.35,ease:"back.out(3)"}},{f(t+.08)}); tl.to("#g-ear2",{{rotation:0,duration:.4,ease:"back.out(3)"}},{f(t+.12)});')
            happy(t, t + .32); sparkle_at(0, t)
        if card_id:
            if first: tl(f'tl.set("#{card_id}",{{opacity:1,scale:.92}},0); tl.to("#{card_id}",{{scale:1,duration:.3,ease:"back.out(3)"}},0.02); tl.to("#{card_id}",{{opacity:0,scale:.6,duration:.18}},{f(hold)});')
            else: card(card_id, t, t + hold)
    # ===== HOOK: frame 1 = mid-BOING (balloon squashed on his head), card; giggle
    tl('tl.set("#gwrap .pup",{x:0,y:-16},0); tl.set(".bpup",{x:-12,y:-6},0); tl.set(".mpup",{x:4,y:-3},0);')
    boing(0, "wBoing", 1.25, first=True)
    happy(CUE["g1"], END("g1") + .1)
    # ===== BEAT 1: looks up at the empty red clip (ghost balloon), head-bump TAP -> drifts back -> BOING; "उह-ओह!"
    lk = T["look"]; look(0, lk, -16); trunk(-40, lk, .3, "power2.out")
    tl(f'tl.fromTo("#ghost",{{opacity:0}},{{opacity:1,duration:.3,immediateRender:false}},{f(lk+.1)}); tl.to("#ghost",{{opacity:0,duration:.25}},{f(T["drift"]+.2)});')
    tl(f'tl.fromTo("#ghost",{{scale:.9}},{{scale:1.04,transformOrigin:"50% 50%",duration:.3,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(lk+.1)});')
    tp = T["tap"]
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,scaleX:1.03,svgOrigin:"0 0",duration:.1,immediateRender:false}},{f(tp-.12)}); tl.to("#gsq",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.25,ease:"back.out(3)"}},{f(tp-.02)});')
    tl(f'tl.fromTo("#lean",{{y:0}},{{y:-18,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(tp-.02)});')
    trunk(-46, tp - .05, .12, "power2.out"); trunk(-30, tp + .4, .3, "power2.inOut")
    card("wTap", tp, tp + 1.5)
    look(-4, T["drift"] + .3, -12); look(6, T["drift"] + .6, -10); look(0, T["land1"] - .4, -14)
    boing(T["land1"], "wUh", 1.3)
    l1 = T["land1"] + .35
    look(0, l1, 0); tl(f'tl.set("#g-brow",{{opacity:0}},{f(l1)}); tl.set("#g-worry",{{opacity:1}},{f(l1)}); tl.set("#g-brow",{{opacity:1}},{f(END("g2")+.4)}); tl.set("#g-worry",{{opacity:0}},{f(END("g2")+.4)});')
    tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:3}},{f(l1+.15)});')   # double blink at camera
    blook(-16, T["land1"], -6); mlook(5, T["land1"], 3)
    # ===== ASK: Bunny taps her foot, stops, paw up + "?", waits for two nods
    ft = T["ft"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    barm("R", -108, CUE["b1"] - .1, .25); blook(-14, CUE["b1"], -6)
    tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.2)});')
    qmark(0, CUE["b1"] - .05, T["nod"] + .7 - CUE["b1"]); look(13, CUE["b1"] - .1, 4)
    g_nod(T["nod"]); g_nod(T["nod"] + .38); barm("R", 0, T["nod"] + .55, .2, "power2.inOut")
    # ===== BEAT 2: zoom + swat -> pinball (eave, pole under Mithu, door) -> BOING
    zt, sw = T["zoom"], T["swat"]
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zt)});')
    tl(f'tl.fromTo("#rbunny",{{x:0,y:0}},{{x:-154,y:-560,duration:.22,ease:"power2.out",immediateRender:false}},{f(zt)});')
    barm("L", 120, sw - .08, .1, "power2.out"); barm("L", 0, sw + .3, .2, "power2.inOut")
    tl(f'tl.to("#rbunny",{{x:0,y:0,duration:.3,ease:"power2.in"}},{f(sw+.08)});')
    tl(f'tl.fromTo("#bsq",{{scaleY:1}},{{scaleY:.8,scaleX:1.12,svgOrigin:"0 0",duration:.07,yoyo:true,repeat:1,immediateRender:false}},{f(sw+.38)});')
    card("wBop", T["c1"] - .05, T["land2"] + .15)
    look(-13, T["c1"] - .15, -16); look(-13, T["c2"] - .1, -4); look(13, T["c3"] - .2, -6); look(0, T["land2"] - .2, -16)
    blook(-12, T["c1"], -8); blook(-12, T["c2"], 0); blook(8, T["c3"], -2)
    tl(f'tl.fromTo("#mbody",{{scaleY:1}},{{scaleY:.78,scaleX:1.08,svgOrigin:"0 0",duration:.1,immediateRender:false}},{f(T["c1"]-.18)}); tl.to("#mbody",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.35,ease:"back.out(2)"}},{f(T["c2"]+.25)});')
    mtalk("m1"); mlook(5, T["c1"] - .1, -5); mlook(4, T["c2"], 5); mlook(5, T["c3"], 0)
    for k_, t in enumerate((T["c1"], T["c2"], T["c3"])): sparkle_at(k_ + 1, t)
    boing(T["land2"])
    # b2 "ऊप्स!" paws to mouth, glance at Golu -> Golu's okay-nod
    b2 = CUE["b2"]
    barm("L", 70, b2 - .05, .15); barm("R", -70, b2 - .02, .15); barm("L", 0, b2 + .7, .25, "power2.inOut"); barm("R", 0, b2 + .72, .25, "power2.inOut")
    blook(-12, b2 + .2, 0); look(13, T["oknod"] - .2, 4); g_nod(T["oknod"]); happy(T["oknod"], T["oknod"] + .4); bhappy(T["oknod"] + .2, T["oknod"] + .6)
    # ===== BEAT 3: huge breath (inflate, trunk up -46, ears out) -> फूँ! gust -> balloon rockets out; hat flips onto Mithu
    g3, bl = CUE["g3"], T["blow"]
    look(0, g3, -8)
    tl(f'tl.to("#gsq",{{scaleX:1.07,scaleY:1.05,svgOrigin:"0 0",duration:1.2,ease:"sine.inOut"}},{f(g3+.1)}); tl.to("#gsq",{{scaleX:.97,scaleY:1.0,svgOrigin:"0 0",duration:.12,ease:"power3.out"}},{f(bl)}); tl.to("#gsq",{{scaleX:1,scaleY:1,svgOrigin:"0 0",duration:.4,ease:"elastic.out(1,.5)"}},{f(bl+.14)});')
    trunk(-46, g3 + .5, .4, "power2.out"); ears(g3 + .5, 12, .5); ears(bl + .5, 0, .4)
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(bl-.6)}); tl.set("#g-happy",{{opacity:1}},{f(bl-.6)}); tl.set("#g-eyes",{{opacity:1}},{f(bl+.5)}); tl.set("#g-happy",{{opacity:0}},{f(bl+.5)});')
    tl(f'tl.fromTo("#gust",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.2,ease:"power2.out",immediateRender:false}},{f(bl)}); tl.to("#gust",{{opacity:0,y:-80,duration:.4}},{f(bl+.45)});')
    trunk(-30, bl + .8, .35, "power2.inOut")
    card("wWhoosh", bl + .05, bl + 1.6)
    look(0, bl + .1, -16); blook(-4, bl + .1, -8); mlook(5, bl + .1, -5)
    # party hat: off the garland -> flutter -> lands on Mithu (hat #43)
    ho, hl = T["hatoff"], T["hatland"]
    tl(f'tl.set("#hatL",{{opacity:0}},{f(ho)});')
    p0 = (HATL[0], HATL[1] + 118 * .8); p1 = (HAT[0], HAT[1] + 10)
    tl(f'tl.set("#hatF",{{opacity:1}},{f(ho)});')
    path = [(0, p0, 0, .8), (.3, (350, 900), 25, .85), (.6, (250, 870), -20, .88), (1.0, p1, -8, 1.25 * MS)]
    for (ta, pa, ra, sa), (tb, pb, rb, sb) in zip(path, path[1:]):
        tl(f'tl.fromTo("#hatF",{{attr:{{transform:"{tfr(*pa, ra, sa)}"}}}},{{attr:{{transform:"{tfr(*pb, rb, sb)}"}},duration:{(tb-ta)*(hl-ho):.3f},ease:"sine.inOut",immediateRender:false}},{f(ho + ta*(hl-ho))});')
    tl(f'tl.set("#hatF",{{opacity:0}},{f(hl)}); tl.set("#m-hat",{{opacity:1}},{f(hl)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(hl)});')
    sparkle_at(4, hl); mlook(3, hl, -5)
    mtalk("m2"); tl(f'tl.to("#mbody",{{scale:1.07,svgOrigin:"0 -100",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m2"])});')
    look(-13, hl, -10); blook(-12, hl, -8)
    # ===== SLOW BURN: everyone looks up, two ticks, Golu smiles at camera... falling -> BOING
    u = T["up"]
    look(0, u, -16); blook(-6, u, -8); mlook(4, u, -5)
    look(0, u + .75, 0); happy(u + .8, T["fall"] - .05)
    look(0, T["fall"], -16)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["fall"])});')   # double take
    boing(T["land3"], "wBoing2", 1.5)
    # ===== TWIST: roll down, 3 rubs on the sweater (gold twinkles), STICK, tuft stands up
    ro, ru, st, tu = T["roll"], T["rub"], T["stick"], T["tuft"]
    look(-13, ro, 2); look(-13, ru, 11)
    for j in range(3): twk(j, ru + j * .35 + .17)
    look(-13, st, -14)
    tl(f'tl.set("#g-tuft",{{opacity:0}},{f(tu)}); tl.set("#g-zap",{{opacity:1}},{f(tu)}); tl.set("#g-zap",{{opacity:0}},{f(T["calm"])}); tl.set("#g-tuft",{{opacity:1}},{f(T["calm"])});')
    tl(f'tl.fromTo("#g-zapt",{{opacity:.3}},{{opacity:1,duration:.18,yoyo:true,repeat:{int((T["calm"]-tu)/.18)-1},ease:"sine.inOut",immediateRender:false}},{f(tu)});')
    card("wStuck", tu, CUE["g8"] + .2)
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(tu)}); tl.set("#g-worry",{{opacity:1}},{f(tu)}); tl.set("#g-brow",{{opacity:1}},{f(CUE["g8"])}); tl.set("#g-worry",{{opacity:0}},{f(CUE["g8"])});')
    look(0, T["shake"] + .55, -4)
    blook(-12, tu, -6); mlook(5, tu, 0)
    # ===== EVERYONE LAUGHS (Golu first)
    happy(CUE["g8"], END("g8") + .1); garm("L", 95, CUE["g8"], .2); garm("R", -95, CUE["g8"] + .05, .2)
    card("wHaha", CUE["k1"], CUE["g6"] + .2)
    bhappy(CUE["b3"], END("b3") + .3); b_hop(CUE["b3"] + .1, 30); b_hop(CUE["b3"] + .6, 22)
    barm("L", 60, CUE["b3"], .2); barm("R", -60, CUE["b3"] + .05, .2); barm("L", 0, END("b3") + .2, .3, "power2.inOut"); barm("R", 0, END("b3") + .25, .3, "power2.inOut")
    mtalk("m3", min(D["m3"], 1.9)); tl(f'tl.fromTo("#m-all",{{rotation:-6}},{{rotation:6,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(CUE["m3"])}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.15}},{f(CUE["m3"]+1.1)});')
    happy(CUE["g5"], END("g5") + .05); garm("L", 100, CUE["g5"], .2); garm("R", -100, CUE["g5"] + .05, .2)
    garm("L", 0, END("g6"), .3, "power2.inOut"); garm("R", 0, END("g6") + .05, .3, "power2.inOut")
    for p in T["pu"]: trunk(-46, p - .05, .12, "power2.out"); trunk(-34, p + .3, .2, "power2.inOut")
    trunk(-30, END("g6") + .05, .3, "power2.inOut"); happy(T["pu"][0], T["pu"][0] + .3); happy(T["pu"][1], T["pu"][1] + .3)
    # Mithu bows the party hat back onto the garland (loop)
    hb = T["hatback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(hb-.12)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(hb)}); tl.set("#hatF",{{opacity:1}},{f(hb)});')
    path2 = [(0, p1, -8, 1.25 * MS), (.5, (330, 880), 15, .85), (1.0, p0, 0, .8)]
    for (ta, pa, ra, sa), (tb, pb, rb, sb) in zip(path2, path2[1:]):
        tl(f'tl.fromTo("#hatF",{{attr:{{transform:"{tfr(*pa, ra, sa)}"}}}},{{attr:{{transform:"{tfr(*pb, rb, sb)}"}},duration:.35,ease:"power2.{"out" if ta == 0 else "in"}",immediateRender:false}},{f(hb + ta*.7)});')
    tl(f'tl.set("#hatF",{{opacity:0}},{f(hb+.7)}); tl.set("#hatL",{{opacity:1}},{f(hb+.7)});'); sparkle_at(5, hb + .7)
    # ===== CALM + LOOP: tuft flat, balloon floats up off his head and drops (lands at DUR = frame 1)
    look(0, T["unstick"], -16); blook(-12, T["unstick"], -6); mlook(4, T["unstick"], -3)
    word_in("wBoing3", DUR - .5)
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(DUR-.04)}); tl.set("#g-happy",{{opacity:1}},{f(DUR-.04)});')
    t = 3.4
    while t < DUR - 1:
        if not any(a - .3 < t < b for a, b in [(CUE["g8"], END("g6")), (T["land3"], T["land3"] + .4), (T["blow"] - .7, T["blow"] + .6)]):
            tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        if t + 1.3 < DUR - .6: tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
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
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def twk(k, t):
    tl(f'tl.fromTo("#tw{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.1,transformOrigin:"50% 50%",duration:.15,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#tw{k}",{{opacity:0,scale:.5,duration:.2}},{f(t+.25)});')

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#6e6aa0" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g id="bsq"><g filter="url(#f3d)">{BUNNY}</g></g></g></g></g>'
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]-20},{BUN[1]-120+i*40} L{BUN[0]-90},{BUN[1]-420+i*40}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    ballo = f'<g id="bl" transform="translate({SQ[0]:.1f},{SQ[1]:.1f}) rotate(0.0) scale(1.180,0.800)"><g filter="url(#f3d)">{balloon()}</g></g>'
    hatF = f'<g id="hatF" opacity="0" transform="{tfr(HATL[0], HATL[1] + 94, 0, .8)}">{party_hat(1.0)}</g>'
    gust = ('<g id="gust" opacity="0">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r*1.3:.0f}" ry="{r}" fill="url(#gPuff)" opacity=".92"/>' for x, y, r in
            ((640, 1470, 22), (690, 1410, 28), (712, 1335, 34), (690, 1255, 38), (625, 1190, 40), (545, 1150, 38)))
            + "".join(f'<path d="M{x},{y} l{-14},{-120}" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".85"/>' for x, y in ((690, 1400), (700, 1300), (420, 1180), (380, 1120))) + '</g>')
    tws = "".join(f'<g transform="translate({x},{y})"><g id="tw{k}" class="spk">{tw(0, 0, 1.4)}{tw(-34, 22, .7, "#fff3b0")}{tw(30, 26, .6)}</g></g>' for k, (x, y) in enumerate(((180, 1530), (285, 1455), (190, 1620))))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{courtyard()}
{mithu}
{stool()}
{bunny}
{golu}
{gust}
{ballo}
{tws}
{hatF}
{zoomS}
{sparkle("sp0", REST[0], HEADTOP - 10, .9)}{sparkle("sp1", 360, 1040, .7)}{sparkle("sp2", 230, 1300, .7)}{sparkle("sp3", 830, 1250, .7)}{sparkle("sp4", *HAT, .9)}{sparkle("sp5", HATL[0], HATL[1] + 60, .7)}
{qm(0, BUN[0] + 60, BUN[1] - 300)}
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
.word{position:absolute;left:60px;width:860px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.88);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:120px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:76px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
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
print("ok", len(J), "DUR", DUR)
