"""Golu & Dost Ep 64 — गोलू मस्ती #3: माला गिर गई! | Golu Masti #3: The Slippy Garland (silent slapstick, New Year's Eve-eve).
NEW set: Golu's hut VERANDAH (बरामदा) at winter golden hour — cream wall, blue door, hanging nameplate with a centre NAIL, two wooden
pillars with brass HOOKS, a wall shelf for Mithu. NEW prop: marigold GARLAND गेंदे की माला (computed chain, 30 fps) with a red-gold
TASSEL फुंदना = Mithu's hat #57. All motion that touches the garland (Golu, Bunny, Mithu, garland) is computed in Python and written
as per-frame sets (4 ms early) so the garland ends stay exactly in the trunk / paw / beak.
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
for k in ('id="g-sweat" opacity="0"',):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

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
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffd27a"), (1, "#ffb347")], "40%", "38%", "65%"),
    rg("gGlowS", [(0, "#fff3c4"), (.45, "#fff3c488"), (1, "#fff3c400")], "50%", "50%", "50%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gHillB", [(0, "#e3cfe6"), (1, "#c1a8d6")], "40%", "20%", "80%"),
    rg("gBrass", [(0, "#fff4b0"), (.5, "#f4c542"), (1, "#b07a10")], "35%", "30%", "75%"),
    rg("gTas", [(0, "#ff8a8a"), (.55, "#e0303f"), (1, "#a8121f")], "40%", "30%", "80%"),
    lg("gSkyG", [(0, "#9ec3ea"), (.55, "#f6d6c2"), (1, "#ffe9c7")]),
    lg("gWallV", [(0, "#fff3dc"), (1, "#f6d9b0")]),
    lg("gTile", [(0, "#ef7a5a"), (1, "#b8442f")]),
    lg("gPillar", [(0, "#a8693a"), (.45, "#e0a868"), (1, "#8a5228")], 1, 0),
    lg("gDoor", [(0, "#4aa8d8"), (1, "#2a7ab0")]),
    lg("gFloorV", [(0, "#f2dcb6"), (1, "#e2c08e")]),
    lg("gYard", [(0, "#d9c79a"), (1, "#c2a878")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
    lg("gWin", [(0, "#ffe9c7"), (1, "#f6c7a2")]),
])

# ---------------- layout (screen coords, no world zoom) ----------------
GS, GY = .85, 1800                 # Golu scale / feet line
HL, HR = (342, 1480), (728, 1480)  # brass hooks on the pillars
NAIL = (520, 1150)                 # where Mithu carries the middle (above the door)
HL2, HR2 = (342, 1110), (728, 1110)  # high hooks at the top of the pillars (Mithu's fix)
GG = 1650                          # verandah floor line where a fallen garland lies
LEN = 520.0                        # garland length
XR, XL = 728 - GS * 109, 342 - GS * 109   # Golu x with his trunk tip (R=-46) on a hook
BUN0 = (880, 1712); BS = .58      # Bunny on her पीढ़ा (right)
BSPOT = (800, 1738)                # Bunny's spot right of the right pillar
MI = (150, 1080); MS = .7          # Mithu on the wall shelf (left)
NB = 26                            # garland sample points

# ---------------- set ----------------
def verandah():
    rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(880,560) scale(.5)"><circle r="240" fill="url(#gGlowS)"/><g id="sunr">{rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    s = f'<rect y="-10" width="1100" height="800" fill="url(#gSkyG)"/>{sun}{cloud("cl0", 360, 610, .5)}'
    s += '<g filter="url(#fblurH)"><ellipse cx="200" cy="760" rx="420" ry="120" fill="url(#gHillB)"/><ellipse cx="900" cy="750" rx="380" ry="110" fill="url(#gHillB)"/></g>'
    # wall + roof eave
    s += '<rect x="-10" y="760" width="1100" height="890" fill="url(#gWallV)"/>'
    s += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#f0cf9e" opacity=".6"/>' for x, y in [(90, 900), (380, 980), (700, 920), (980, 1010), (60, 1320), (990, 1280), (860, 1560), (170, 1580)])
    s += '<rect x="-10" y="700" width="1100" height="92" fill="url(#gTile)"/>'
    s += "".join(f'<path d="M{x},700 q30,30 60,0" stroke="#a83a26" stroke-width="5" fill="none"/>' for x in range(-10, 1100, 60))
    s += '<rect x="-10" y="782" width="1100" height="26" rx="6" fill="#9a5a30"/><rect x="-10" y="786" width="1100" height="6" fill="#c98a4e"/>'
    s += "".join(f'<path d="M{x},808 q9,16 0,26 q-9,-10 0,-26Z" fill="#a83a26" opacity=".0"/>' for x in range(40, 1080, 120))
    # window (left, warm light) + Mithu's shelf
    s += ('<rect x="40" y="880" width="200" height="170" rx="16" fill="#8a5a30"/><rect x="52" y="892" width="176" height="146" rx="12" fill="url(#gWin)"/>'
          '<path d="M140,892 V1038 M52,965 H228" stroke="#8a5a30" stroke-width="8"/><ellipse cx="140" cy="965" rx="100" ry="70" fill="#fff2c0" opacity=".25"/>'
          '<rect x="60" y="1080" width="190" height="20" rx="8" fill="url(#gWood)"/><path d="M80,1100 l20,30 M230,1100 l-20,30" stroke="#8a5a30" stroke-width="9" stroke-linecap="round"/>')
    # door
    s += ('<path d="M400,1640 V1120 Q400,1060 520,1050 Q640,1060 640,1120 V1640Z" fill="#8a5a30"/>'
          '<path d="M414,1640 V1124 Q414,1074 520,1064 Q626,1074 626,1124 V1640Z" fill="url(#gDoor)"/>'
          '<path d="M520,1068 V1640" stroke="#24689a" stroke-width="6"/>'
          '<rect x="438" y="1420" width="64" height="170" rx="10" fill="none" stroke="#6cc0ec" stroke-width="5" opacity=".7"/><rect x="538" y="1420" width="64" height="170" rx="10" fill="none" stroke="#6cc0ec" stroke-width="5" opacity=".7"/>'
          '<circle cx="500" cy="1500" r="9" fill="url(#gBrass)"/><circle cx="540" cy="1500" r="9" fill="url(#gBrass)"/>')
    # hanging nameplate on two strings from the eave + NAIL under it
    s += ('<path d="M430,808 L430,1292 M610,808 L610,1292" stroke="#c9a476" stroke-width="4"/>'
          '<g transform="translate(520,1320)"><rect x="-122" y="-34" width="244" height="68" rx="14" fill="#c98a4e"/><rect x="-114" y="-26" width="228" height="52" rx="10" fill="#e2a868"/>'
          '<text x="0" y="13" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="34" fill="#5a3210">गोलू और दोस्त</text></g>'
          '')
    # pillars with brass hooks
    for cx, hk, side in ((320, HL, 1), (750, HR, -1)):
        s += (f'<rect x="{cx-24}" y="792" width="48" height="860" rx="10" fill="url(#gPillar)"/>'
              f'<rect x="{cx-34}" y="792" width="68" height="34" rx="8" fill="#8a5228"/><rect x="{cx-34}" y="1620" width="68" height="40" rx="8" fill="#8a5228"/>'
              f'<path d="M{cx-14},840 V1600" stroke="#f0c088" stroke-width="5" opacity=".5"/>'
              f'<circle cx="{cx + 22*side}" cy="{hk[1]-8}" r="8" fill="url(#gBrass)"/>'
              f'<path d="M{cx + 22*side},{hk[1]-6} v10 q0,10 {10*side},8" stroke="#c98a10" stroke-width="6" fill="none" stroke-linecap="round"/>'
              f'<circle cx="{cx + 22*side}" cy="{HL2[1]-8}" r="8" fill="url(#gBrass)"/>'
              f'<path d="M{cx + 22*side},{HL2[1]-6} v10 q0,10 {10*side},8" stroke="#c98a10" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # verandah floor + step + yard
    s += ('<rect x="-10" y="1640" width="1100" height="110" fill="url(#gFloorV)"/><rect x="-10" y="1640" width="1100" height="10" fill="#d8b888"/>'
          '<rect x="-10" y="1744" width="1100" height="18" rx="6" fill="#cfa878"/><rect x="-10" y="1760" width="1100" height="170" fill="url(#gYard)"/>')
    s += "".join(f'<path d="M{x},{y} q4,-16 8,0 q4,-12 8,0" stroke="#7fa858" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in [(60, 1840), (980, 1860), (420, 1900), (760, 1890)])
    # potted tulsi left of the door
    s += ('<g transform="translate(200,1648)"><ellipse cx="0" cy="6" rx="34" ry="8" fill="#4a3a2a" opacity=".2"/><path d="M-26,-36 L26,-36 L19,4 L-19,4Z" fill="url(#gPot)"/>'
          '<rect x="-30" y="-44" width="60" height="12" rx="6" fill="#b07a52"/><g id="tulsi"><ellipse cx="0" cy="-78" rx="26" ry="34" fill="url(#gPlant)"/>'
          '<ellipse cx="-17" cy="-58" rx="15" ry="13" fill="url(#gPlant)"/><ellipse cx="17" cy="-60" rx="15" ry="13" fill="url(#gPlant)"/></g></g>')
    return s

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#4a3a2a" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

def tassel_svg(s=1.0):
    """red-gold TASSEL फुंदना: gold cap + red fringe (hangs DOWN from its origin)"""
    fr = "".join(f'<path d="M{x},10 q{x*.15:.1f},22 {x*.3:.1f},44" stroke="#e0303f" stroke-width="5" stroke-linecap="round" fill="none"/>' for x in (-12, -6, 0, 6, 12))
    return (f'<g transform="scale({s})"><path d="M0,-14 v6" stroke="#f4c542" stroke-width="4"/>{fr}'
            '<ellipse cx="0" cy="22" rx="15" ry="22" fill="url(#gTas)"/><path d="M-8,10 q8,4 16,0" stroke="#ffb0b0" stroke-width="3" fill="none" opacity=".7"/>'
            '<ellipse cx="0" cy="0" rx="13" ry="11" fill="url(#gBrass)"/><rect x="-14" y="8" width="28" height="7" rx="3" fill="#f4c542"/></g>')

WORDS = [
    ("wFlop", ["गिर गई!"], ["FLOP!"], "#e65100"),
    ("wSlip", ["फिसल गई!"], ["SLIP!"], "#6a1fc2"),
    ("wBoing", ["बोइंग-बोइंग!"], ["BOING-BOING!"], "#c2185b"),
    ("wThud", ["धप!"], ["THUD!"], "#d84315"),
    ("wSwoosh", ["सर्र!"], ["SWOOSH!"], "#00838f"),
    ("wHaha", ["हा-हा!"], ["HA-HA!"], "#2e7d32"),
    ("wTada", ["ता-दा!"], ["TA-DA!"], "#e65100"),
]
def overlays():
    w = '<div class="badge">गोलू मस्ती #3 · Golu Masti</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    return w

HATG = f'<g id="m-hat"><g transform="translate(18,-250) rotate(-16)">{tassel_svg(1.7)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

# ======================= computed motion =======================
def sm(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def lp(p, q, u): return (lerp(p[0], q[0], u), lerp(p[1], q[1], u))
def keyed(keys, t):
    """keys: [(t, value_tuple)], smooth between; value tuples"""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = sm((t - t0) / (t1 - t0)) if t1 > t0 else 1
            return tuple(lerp(a, b, u) for a, b in zip(v0, v1))
    return keys[-1][1]

w1, w2 = T["walk1"], T["walk2"]
XM = NAIL[0] - GS * 109 - 0          # Golu x when lifting the middle under the nail
# Golu keys: (x, lift, R, lean)
GK = [(0, (XR, 28, -46, 0)), (T["hookR"], (XR, 28, -46, 0)), (T["down"] + .15, (XR, 0, -30, 0)),
      (w1[0], (XR, 0, -30, 0)), (w1[1], (XL, 0, -24, 0)),
      (T["grab1"] - .2, (XL, 0, 22, 4)), (T["grab1"], (XL, 0, 24, 5)), (T["rise1"][0], (XL, 0, 10, 2)), (T["hookL"], (XL, 28, -46, 0)),
      (T["slip"] + .1, (XL, 28, -46, 0)), (T["slip"] + .35, (XL, 0, -30, 0)),
      (w2[0], (XL, 0, -30, 0)), (w2[1], (XM, 0, -24, 0)),
      (T["grabM"] - .2, (XM, 0, 22, 4)), (T["grabM"], (XM, 0, 24, 5)), (T["riseM"][0], (XM, 0, 10, 2)), (T["riseM"][1], (XM, 46, -46, 0)),
      (T["sling"], (XM, 46, -46, 0)), (T["drape"], (XM, 0, -20, 0)),
      (T["gwalk"][0], (XM, 0, -20, 0)), (T["gwalk"][1], (XR, 0, -30, 0)),
      (CUE["g6"] - .1, (XR, 0, -30, 0)), (CUE["g6"] + .15, (XR, 0, -46, 0)), (T["lp"], (XR, 0, -46, 0)),
      (T["lp"] + .5, (XR, 28, -46, 0)), (DUR + 1, (XR, 28, -46, 0))]
def golu(t):
    x, lift, R, lean = keyed(GK, t)
    for (a, b) in (w1, w2, T["gwalk"]):
        if a < t < b: lift += 16 * abs(math.sin(math.pi * 3 * (t - a) / (b - a)))
    if T["riseM"][1] + .1 < t < T["sling"]:          # wobble on full tiptoe
        lean += 5 * math.sin(2 * math.pi * 1.6 * (t - T["riseM"][1])) * min(1, (t - T["riseM"][1]) / .4)
    return x, lift, R, lean
def tip(t):
    x, lift, R, lean = golu(t)
    r = math.radians(R); dx, dy = 70, 84
    tx, ty = dx * math.cos(r) - dy * math.sin(r), -352 + dx * math.sin(r) + dy * math.cos(r)
    a = math.radians(lean); tx, ty = tx * math.cos(a) - ty * math.sin(a), tx * math.sin(a) + ty * math.cos(a)
    return (x + GS * tx, GY + GS * ty - lift)
def gl(t, p):    # Golu-local point -> screen
    x, lift, R, lean = golu(t); a = math.radians(lean)
    px, py = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return (x + GS * px, GY + GS * py - lift)

# Bunny: (x, y, armL)
zp = T["zip"]
BK = [(0, (*BUN0, 0)), (zp, (*BUN0, 0)), (T["zipend"], (*BSPOT, 0)), (T["bgrab"], (*BSPOT, 40)), (T["braise"], (*BSPOT, 120)),
      (T["bslip"], (*BSPOT, 120)), (T["bslip"] + .3, (*BSPOT, 60)), (T["bback"], (*BSPOT, 40)), (T["bback"] + .3, (*BUN0, 0)), (DUR + 1, (*BUN0, 0))]
HOPH = [30, 44, 58, 72, 88, 108]
def bunny(t):
    x, y, a = keyed(BK, t)
    hs = T["hops"]
    for k, h0 in enumerate(hs):
        d = (hs[k + 1] - h0) if k + 1 < len(hs) else .4
        if h0 <= t < h0 + d: y -= HOPH[k] * math.sin(math.pi * (t - h0) / d)
    return x, y, a
def paw(t):
    x, y, a = bunny(t); r = math.radians(a); vx, vy = -22, 73
    px, py = -60 + vx * math.cos(r) - vy * math.sin(r), -148 + vx * math.sin(r) + vy * math.cos(r)
    return (x + BS * px, y + BS * py)

# Mithu: home on the shelf; flies to Golu's head, carries the middle to the nail, flies home
def head_top(t): return gl(t, (-40, -500))
MK_FLY = [(T["mfly"], None), (T["mgrab"], "head"), (T["mnail"], "nail"), (T["tassel"], "nail"), (T["mhome"], "home")]
BEAK = (92 * MS, -150 * MS)
def mithu(t):
    home = MI
    def pos(tag, tt):
        if tag is None or tag == "home": return home
        if tag == "head":
            hx, hy = head_top(tt); return (hx - BEAK[0], hy - BEAK[1])
        return (NAIL[0] - BEAK[0], NAIL[1] + 10 - BEAK[1])
    if t <= T["mfly"] or t >= T["mhome"]: return home
    for (t0, a), (t1, b) in zip(MK_FLY, MK_FLY[1:]):
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0) if t1 > t0 else 1; us = sm(u)
            p0, p1 = pos(a, t), pos(b, t)
            arc = 90 * math.sin(math.pi * u) if a != b else 0
            return (lerp(p0[0], p1[0], us), lerp(p0[1], p1[1], us) - arc)
    return home
def beak(t): m = mithu(t); return (m[0] + BEAK[0], m[1] + BEAK[1])

# ---- garland shapes
def plen(P): return sum(math.dist(a, b) for a, b in zip(P, P[1:]))
def resample(P, n=NB):
    L = [0.]
    for a, b in zip(P, P[1:]): L.append(L[-1] + math.dist(a, b))
    out = []; j = 0
    for i in range(n):
        s = L[-1] * i / (n - 1)
        while j < len(L) - 2 and L[j + 1] < s: j += 1
        u = (s - L[j]) / max(1e-6, L[j + 1] - L[j]); out.append(lp(P[j], P[j + 1], u))
    return out
def span(A, B, L, n=NB, floor=GG):
    def pts(sag): return [(lerp(A[0], B[0], i / (n - 1)), lerp(A[1], B[1], i / (n - 1)) + sag * 4 * (i / (n - 1)) * (1 - i / (n - 1))) for i in range(n)]
    if math.dist(A, B) >= L: P = pts(0)
    else:
        lo, hi = 0., 2 * L
        for _ in range(30):
            mid = (lo + hi) / 2
            if plen(pts(mid)) < L: lo = mid
            else: hi = mid
        P = pts(lo)
    return [(x, min(y, floor)) for x, y in P]
def hang3(A, M, B, L):
    h = NB // 2 + 1
    P1 = span(A, M, L / 2, h); P2 = span(M, B, L / 2, h)
    return P1 + P2[1:]
# drape: a messy "wig" over the top-left of Golu's head and his LEFT ear (Golu-local), never across brows/eyes/chin
DRAPE = [(70, -478), (20, -506), (-40, -514), (-100, -500), (-158, -468), (-200, -420), (-214, -362), (-202, -306), (-176, -280),
         (-146, -300), (-152, -348), (-186, -372), (-226, -344), (-240, -292), (-226, -246)]
def drape(t): return resample([gl(t, p) for p in DRAPE])
def blendP(P, Q, u): return [lp(a, b, u) for a, b in zip(P, Q)]

FLOOR_L, FLOOR_R = (HL[0] + 26, GG), (HR[0] - 26, GG)
def flop_path(t, t0, A, H, F):
    """end falls from hook H to floor F between t0 and t0+.6 (fast drop, slight outward swing)"""
    u = max(0., min(1., (t - t0) / .6))
    out = (H[0] - A[0]) / max(1, abs(H[0] - A[0])) * 30 * math.sin(math.pi * u)
    return (lerp(H[0], F[0], u) + out, H[1] + (F[1] - H[1]) * (u ** 1.5))
def E1(t):
    if t < T["flop1"] + .3 or t >= DUR - .25:
        t0 = T["flop0"] if t < 5 else DUR - .25
        return flop_path(t, t0, HR, HL, FLOOR_L)
    if t < T["grab1"]: return FLOOR_L
    if t < T["grab1"] + .15: return lp(FLOOR_L, tip(t), sm((t - T["grab1"]) / .15))
    if t < T["hookL"]: return tip(t)
    if t < T["pop"]: return HL
    if t < T["pop"] + .45:
        u = (t - T["pop"]) / .45; return (lerp(HL[0], HL[0] + 40, u), HL[1] - 60 * math.sin(math.pi * u) + (GG - HL[1]) * u * u)
    return (HL[0] + 40, GG)
def E2(t):
    if t < T["hookR"] or t >= DUR - .25: return tip(t)
    if t < T["slip"]: return HR
    if t < T["bgrab"]: return flop_path(t, T["slip"], HL, HR, FLOOR_R)
    if t < T["bgrab"] + .15: return lp(FLOOR_R, paw(t), sm((t - T["bgrab"]) / .15))
    if t < T["bslip"]: return paw(t)
    if t < T["bslip"] + .35:
        u = (t - T["bslip"]) / .35; p = paw(T["bslip"]); return (lerp(p[0], HR[0] - 30, u), lerp(p[1], GG, u * u))
    return (HR[0] - 30, GG)
def floorline(): return span((HL[0] + 40, GG), (HR[0] - 30, GG), LEN)
def shape(t):
    if t < T["grabM"]:
        P = span(E1(t), E2(t), LEN)
        if T["hops"][0] <= t < T["pop"]:      # skipping-rope jiggle while Bunny hops
            k = math.sin(2 * math.pi * 2.2 * (t - T["hops"][0])) * 38 * min(1, (t - T["hops"][0]) / .6)
            P = [(x, min(GG, y + k * math.sin(math.pi * i / (NB - 1)))) for i, (x, y) in enumerate(P)]
        return P
    if t < T["sling"]:
        u = sm((t - T["grabM"]) / .5); M = tip(t) if t > T["grabM"] + .12 else lp((520, GG), tip(t), sm((t - T["grabM"]) / .12))
        A = lp((HL[0] + 40, GG), (M[0] - 46, GG), u); B = lp((HR[0] - 30, GG), (M[0] + 46, GG), u)
        return hang3(A, M, B, LEN)
    if t < T["drape"]:
        u = (t - T["sling"]) / (T["drape"] - T["sling"]); M = tip(T["sling"])
        P0 = hang3((M[0] - 46, GG), M, (M[0] + 46, GG), LEN); P1 = drape(t)
        P = blendP(P0, P1, sm(u)); return [(x, y - 260 * math.sin(math.pi * u)) for x, y in P]
    if t < T["mgrab"]: return drape(t)
    if t < T["mnail"] + .1:
        M = beak(t)
        P1 = hang3((M[0] - 18, min(GG, M[1] + 250)), M, (M[0] + 18, min(GG, M[1] + 250)), LEN)
        if t < T["mgrab"] + .25: return blendP(drape(t), P1, sm((t - T["mgrab"]) / .25))
        return P1
    fest = span(HL2, HR2, LEN)
    if t < T["endsin"]:
        u = sm((t - T["ends"]) / (T["endsin"] - T["ends"])); M = NAIL
        A = lp((M[0] - 18, M[1] + 250), HL2, u); B = lp((M[0] + 18, M[1] + 250), HR2, u)
        return hang3((A[0], A[1] - 50 * math.sin(math.pi * u)), M, (B[0], B[1] - 50 * math.sin(math.pi * u)), LEN)
    if t < T["tassel"]:
        return blendP(hang3(HL2, NAIL, HR2, LEN), fest, sm((t - T["endsin"]) / (T["tassel"] - T["endsin"])))
    if t < T["lp"]:
        if CUE["g5"] < t < T["lp"]:          # gentle swing in the laughter
            w = 6 * math.sin(2 * math.pi * 1.2 * (t - CUE["g5"]))
            fest = [(x + w * math.sin(math.pi * (i % (NB // 2)) / (NB // 2)), y) for i, (x, y) in enumerate(fest)]
        return fest
    if t < DUR - .25:
        return blendP(fest, span(HL, HR, LEN), sm((t - T["lp"]) / (DUR - .25 - T["lp"] - .05)))
    return span(E1(t), E2(t), LEN)
def front(t): return (T["riseM"][0] + .2 <= t < T["mgrab"] + .05)
def held(t):   # which garland point is in the trunk (for the knot) — None if not held
    if t < T["hookR"] or t >= T["lp"] + .5: return "E2"
    if T["grab1"] + .1 <= t < T["hookL"]: return "E1"
    if T["grabM"] + .1 <= t < T["sling"]: return "M"
    return None

def pathd(P):
    s = f"M{P[0][0]:.1f},{P[0][1]:.1f}"
    for i in range(1, len(P) - 1):
        mx, my = (P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2
        s += f" Q{P[i][0]:.1f},{P[i][1]:.1f} {mx:.1f},{my:.1f}"
    s += f" L{P[-1][0]:.1f},{P[-1][1]:.1f}"
    return s

def frames():
    last = {}
    def put(sel, prop, val, t):
        if last.get((sel, prop)) == val: return
        last[(sel, prop)] = val
        if t <= 0: tl(f'gsap.set("{sel}",{{{prop}:{val}}});')
        else: tl(f'tl.set("{sel}",{{{prop}:{val}}},{t:.3f});')
    n = int(DUR * FPS)
    for i in range(n + 1):
        t = i / FPS; ts = 0 if i == 0 else t - .004
        x, lift, R, lean = golu(t)
        put("#pgolu", "attr", f'{{transform:"translate({x:.1f},{GY - lift:.1f}) scale({GS})"}}', ts)
        put("#lean", "attr", f'{{transform:"rotate({lean:.2f})"}}', ts)
        put("#g-trunk", "rotation", f'{R:.1f},svgOrigin:"0 -352"', ts)
        put("#gshadow", "attr", f'{{cx:{x:.1f},rx:{140 - lift * .8:.1f}}}', ts)
        bx, by, ba = bunny(t)
        put("#pbunny", "attr", f'{{transform:"translate({bx:.1f},{by:.1f}) scale({BS})"}}', ts)
        put("#b-armL", "rotation", f'{ba:.1f},svgOrigin:"-60 -148"', ts)
        sh = 1 - max(0, BUN0[1] - by if abs(bx - BSPOT[0]) < 5 else 0) / 300
        mx, my = mithu(t)
        put("#pmithu", "attr", f'{{transform:"translate({mx:.1f},{my:.1f}) scale({MS})"}}', ts)
        P = shape(t)
        put("#gp", "attr", f'{{d:"{pathd(P)}"}}', ts)
        fr = front(t)
        put("#gback", "opacity", "0" if fr else "1", ts); put("#gfront", "opacity", "1" if fr else "0", ts)
        M = P[NB // 2]
        tas_vis = t < T["tassel"] or t >= T["lp"] + .3
        put("#tasb", "attr", f'{{transform:"translate({M[0]:.1f},{M[1]+6:.1f})"}}', ts)
        put("#tasb", "opacity", "1" if (tas_vis and not fr) else "0", ts)
        put("#tasf", "attr", f'{{transform:"translate({M[0]:.1f},{M[1]+6:.1f})"}}', ts)
        put("#tasf", "opacity", "1" if (tas_vis and fr and t < T["sling"]) else "0", ts)
        h = held(t)
        if h:
            kp = P[0] if h == "E1" else P[-1] if h == "E2" else M
            put("#knot", "attr", f'{{transform:"translate({kp[0]:.1f},{kp[1]:.1f})"}}', ts)
        put("#knot", "opacity", "1" if h else "0", ts)

# ======================= timeline =======================
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def ghost(t0, t1):
    tl(f'tl.fromTo("#ghost",{{opacity:0}},{{opacity:.85,duration:.2,immediateRender:false}},{f(t0)}); tl.to("#ghost",{{opacity:.35,duration:.25,yoyo:true,repeat:{max(1, int((t1 - t0 - .4) / .25))},ease:"sine.inOut"}},{f(t0 + .2)}); tl.to("#ghost",{{opacity:0,duration:.2}},{f(t1)});')
def hookspark(k, t):
    tl(f'tl.fromTo("#hs{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.15,immediateRender:false}},{f(t)}); tl.to("#hs{k}",{{opacity:0,duration:.25}},{f(t+.25)});')
def gsq(t, sy=.9, sx=1.06):
    tl(f'tl.fromTo("#gsq",{{scaleY:1,scaleX:1}},{{scaleY:{sy},scaleX:{sx},svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def bsq(t):
    tl(f'tl.fromTo("#bsq",{{attr:{{transform:"scale(1,1)"}}}},{{attr:{{transform:"scale(1.08,.88)"}},duration:.07,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set("#ghost",{opacity:0}); gsap.set(".hs",{opacity:0});')
    tl('gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#qb",{opacity:0}); gsap.set("#flopl",{opacity:1});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:50,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-2}},{{rotation:2,transformOrigin:"50% 100%",duration:1.4,yoyo:true,repeat:{int(DUR/1.4)},ease:"sine.inOut"}},0);')
    # ===== HOOK: left end mid-flop, FLOP card on frame 1, Golu's eyes on it
    tl('gsap.set("#gwrap .pup",{x:-12,y:6}); gsap.set(".bpup",{x:-12,y:2}); gsap.set(".mpup",{x:4,y:2}); gsap.set("#wFlop",{opacity:1,scale:.92});')
    tl('gsap.set("#g-ear",{rotation:14}); gsap.set("#g-ear2",{rotation:-14});')
    tl('tl.to("#wFlop",{scale:1,duration:.3,ease:"back.out(3)"},0.02); tl.to("#flopl",{opacity:0,duration:.3},0.35);')
    word_out("wFlop", 1.25)
    ears(.5, 0, .3); look(-13, .05, 8)
    ghost(.5, 1.6)
    # hook the right end, down off tiptoe, jog left
    look(10, T["hookR"] - .1, -6); look(-13, T["down"] + .1, 6)
    gsq(T["down"] + .1)
    # pick up + hook left end
    look(-6, T["grab1"] - .3, 11); look(-13, T["rise1"][0], -10)
    happy(T["hookL"], T["hookL"] + .3)
    # SLIP of the right end
    card("wSlip", T["slip"] + .05, T["slip"] + 1.3); look(13, T["slip"] + .05, 2); ears(T["slip"] + .1, 14, .2); ears(T["slip"] + .6, 0, .3)
    gsq(T["slip"] + .35)
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(CUE["g2"])}); tl.set("#g-brow",{{opacity:0}},{f(CUE["g2"])}); tl.set("#g-worry",{{opacity:0}},{f(T["cam"]+.7)}); tl.set("#g-brow",{{opacity:1}},{f(T["cam"]+.7)});')
    look(0, T["cam"], 0)   # the take: look at camera
    tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.12,yoyo:true,repeat:1}},{f(T["cam"]+.35)});')
    ghost(T["ghost2"], T["ghost2"] + .6)
    # ===== PATIENCE (silent): Bunny taps twice, paw up "?", waits for two nods
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["taps"]+j*.2)});')
    barm("R", -112, CUE["b1"] - .1, .25); blook(-12, CUE["b1"], -4)
    tl(f'tl.fromTo("#qb",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 100%",duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(CUE["b1"])}); tl.to("#qb",{{opacity:0,duration:.2}},{f(T["nods"][1]+.3)});')
    look(13, CUE["b1"], -2)
    for t in T["nods"]: g_nod(t)
    happy(T["nods"][0], T["nods"][1] + .35); barm("R", 0, T["nods"][1] + .25, .2)
    # zip to the right pillar
    tl(f'tl.fromTo("#streak",{{opacity:0}},{{opacity:.85,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(zp)});')
    blook(-10, T["bgrab"], 8); blook(-8, T["braise"], -8); bhappy(T["braise"] + .1, T["hops"][2])
    card("wBoing", T["hops"][0], T["hops"][0] + 1.6)
    for k, t in enumerate(T["hops"]): bsq(t)
    look(13, T["hops"][0], -4)
    ears(T["pop"], 16, .15); ears(T["land"] + .3, 0, .3)
    card("wThud", T["land"], T["land"] + .9)
    tl(f'tl.fromTo("#dust",{{opacity:0,scale:.4}},{{opacity:.9,scale:1.2,transformOrigin:"50% 50%",duration:.25,immediateRender:false}},{f(T["land"])}); tl.to("#dust",{{opacity:0,duration:.3}},{f(T["land"]+.3)});')
    bsq(T["land"] - .2)
    # Mithu gasps; Bunny: ears droop, sheepish shrug + "ऊप्स!"; Golu's kind okay-nod
    mtalk("m1"); tl(f'tl.fromTo("#mbody",{{scale:1}},{{scale:1.12,svgOrigin:"0 -100",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["m1"])});'); mlook(4, CUE["m1"], 5)
    tl(f'tl.to("#b-earL",{{rotation:-30,duration:.25}},{f(CUE["b2"]-.2)}); tl.to("#b-earR",{{rotation:26,duration:.28}},{f(CUE["b2"]-.15)});')
    barm("R", -50, CUE["b2"] - .1, .2); blook(-12, CUE["b2"], -2)
    tl(f'tl.to("#b-earL",{{rotation:0,duration:.3}},{f(T["oknod"]+.35)}); tl.to("#b-earR",{{rotation:0,duration:.3}},{f(T["oknod"]+.4)});'); barm("R", 0, T["oknod"] + .3, .25)
    look(13, T["oknod"] - .2, -2); g_nod(T["oknod"]); happy(T["oknod"], T["oknod"] + .5)
    tl(f'tl.fromTo("#streak",{{opacity:0}},{{opacity:.85,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["bback"])});')
    # ===== BIGGEST: middle up on full tiptoe, wobble, SWOOSH onto his own head
    look(4, T["grabM"] - .3, 11); look(0, T["riseM"][0], -16)
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(CUE["g3"])}); tl.set("#g-brow",{{opacity:0}},{f(CUE["g3"])}); tl.set("#g-worry",{{opacity:0}},{f(T["drape"])}); tl.set("#g-brow",{{opacity:1}},{f(T["drape"])});')
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:1.05,scaleX:.97,svgOrigin:"0 0",duration:.3,immediateRender:false}},{f(T["riseM"][0])}); tl.to("#gsq",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.15}},{f(T["sling"])});')
    ghost(CUE["g3"] + .3, CUE["g3"] + 1.4)
    card("wSwoosh", T["sling"] + .05, T["sling"] + 1.1)
    gsq(T["drape"], .88, 1.08); ears(T["drape"], 10, .15); ears(T["drape"] + .4, 0, .3)
    look(-13, T["drape"] + .1, -14)
    look(0, CUE["g4"], 0)    # double take at camera
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-18,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g4"])});')
    happy(CUE["g7"], END("g7") + .1)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:0}},{f(CUE["g7"])});')
    # ===== TWIST: Mithu flies down, takes the middle to the nail, ends spring onto the hooks; tassel = hat #57
    tl(f'tl.to("#m-wing",{{rotation:-60,svgOrigin:"-24 -140",duration:.08,yoyo:true,repeat:{int((T["mhome"]-T["mfly"])/.08)},ease:"sine.inOut"}},{f(T["mfly"])});')
    mlook(5, T["mfly"], 5); look(-13, T["mfly"] + .2, -16); look(6, T["mnail"], -14)
    sparkle_at(0, T["ends"] + .1); hookspark(2, T["endsin"]); hookspark(3, T["endsin"] + .03)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["tassel"])});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["tassel"])});')
    sparkle_at(1, T["mhome"] - .05)
    mtalk("m2"); tl(f'tl.to("#mbody",{{scale:1.08,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m2"])});'); mlook(5, CUE["m2"], 2)
    look(-13, CUE["m2"], -10); blook(-12, CUE["m2"], -6)
    # ===== LAUGH: Golu first, then kids, Bunny, Mithu; trumpet = ta-da
    happy(CUE["g5"], END("g6") + .05); bhappy(CUE["b3"], END("m3") + .1)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-14,duration:.16,yoyo:true,repeat:5,immediateRender:false}},{f(CUE["g5"])});')
    card("wHaha", CUE["k1"], CUE["g6"] - .05)
    bunny_cheer(CUE["b3"], 1.0)
    mtalk("m3")
    card("wTada", CUE["g6"], T["lp"] + .1)
    ears(CUE["g6"], 18, .2); ears(END("g6"), 0, .3)
    sparkle_at(2, CUE["g6"] + .2)
    # ===== LOOP: magic sparkle reset to frame 1
    l0 = T["lp"]
    sparkle_at(3, l0); tl(f'tl.to("#m-hat",{{opacity:0,duration:.2}},{f(l0)});')
    look(-13, DUR - .3, 8); blook(-12, DUR - .3, 2); mlook(4, DUR - .3, 2)
    tl(f'tl.to("#g-ear",{{rotation:14,duration:.15}},{f(DUR-.2)}); tl.to("#g-ear2",{{rotation:-14,duration:.15}},{f(DUR-.18)});')
    tl(f'tl.fromTo("#flopl",{{opacity:0}},{{opacity:1,duration:.1,immediateRender:false}},{f(DUR-.12)});')
    word_in("wFlop", DUR - .4)
    t = 2.9
    while t < DUR - 1:
        if not any(a - .3 < t < b for a, b in [(T["cam"], T["cam"] + .8), (CUE["g5"], END("g6"))]):
            tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.1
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
    frames()

exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')

def garland_layer(id_):
    return (f'<g id="{id_}">'
            '<use href="#gp" stroke="#2f7a2f" stroke-width="5" fill="none"/>'
            '<use href="#gp" stroke="#e8590c" stroke-width="44" stroke-dasharray="0 38" stroke-linecap="round" fill="none"/>'
            '<use href="#gp" stroke="#ff8c1a" stroke-width="38" stroke-dasharray="0 38" stroke-linecap="round" fill="none"/>'
            '<use href="#gp" stroke="#ffb020" stroke-width="35" stroke-dasharray="0 38" stroke-dashoffset="19" stroke-linecap="round" fill="none"/>'
            '<use href="#gp" stroke="#ffd23f" stroke-width="14" stroke-dasharray="0 19" stroke-linecap="round" fill="none"/>'
            '<use href="#gp" stroke="#fff3b0" stroke-width="7" stroke-dasharray="0 38" stroke-dashoffset="5" stroke-linecap="round" fill="none" opacity=".8"/></g>')

def html():
    build()
    ghostd = pathd(span(HL, HR, LEN))
    mithu = f'<g id="pmithu" transform="translate({MI[0]},{MI[1]}) scale({MS})"><g filter="url(#f3d)"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse id="gshadow" cx="{XR:.0f}" cy="{GY+8}" rx="140" ry="20" fill="#4a3a2a" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({XR:.1f},{GY-28}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<ellipse cx="{BUN0[0]}" cy="{BUN0[1]+8}" rx="70" ry="12" fill="#4a3a2a" opacity="0"/>'
             f'<g id="pbunny" transform="translate({BUN0[0]},{BUN0[1]}) scale({BS})"><g id="rbunny"><g id="bsq" transform="scale(1,1)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g>'
             '<g id="streak" opacity="0"><path d="M120,-160 h220 M140,-110 h180 M130,-60 h200" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/></g>'
             '<g transform="translate(-20,-470)"><g id="qb"><circle r="54" fill="#fff" opacity=".95"/><text x="0" y="30" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="86" fill="#d81b60">?</text></g></g></g>')
    hs = "".join(f'<g transform="translate({x},{y})"><g id="hs{k}" class="hs"><circle r="26" fill="#fff6b0" opacity=".9"/><path d="M0,-30 L5,-6 L30,0 L5,6 L0,30 L-5,6 L-30,0 L-5,-6Z" fill="#fff"/></g></g>'
                 for k, (x, y) in enumerate((HL, HR, HL2, HR2)))
    flopl = ('<g id="flopl" opacity="0" transform="translate(30,0)"><path d="M262,1560 q-30,10 -44,34 M290,1590 q-26,16 -32,40 M236,1528 q-30,0 -48,18" stroke="#ffffff" stroke-width="9" stroke-linecap="round" fill="none" opacity=".9"/></g>')
    dust = ('<g transform="translate(520,1652)"><g id="dust" opacity="0">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#fff6e0" opacity=".85"/>' for dx, dy, r in
            [(-180, -10, 22), (-120, -24, 16), (-40, -16, 20), (40, -22, 18), (120, -14, 22), (190, -20, 15)]) + '</g></g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter>
<path id="gp" d="{ghostd}"/></defs>
{verandah()}
<path id="ghost" d="{ghostd}" stroke="#ff9a3c" stroke-width="14" stroke-dasharray="6 24" stroke-linecap="round" fill="none" opacity="0"/>
{garland_layer("gback")}
<g id="tasb" transform="translate(0,0)">{tassel_svg(1.0)}</g>
{dust}{flopl}
{pidha(BUN0[0], BUN0[1] + 6, 160)}
{bunny}
{golu}
{garland_layer("gfront")}
<g id="tasf" opacity="0" transform="translate(0,0)">{tassel_svg(1.0)}</g>
<g id="knot" opacity="0"><circle r="15" fill="url(#gTas)"/><circle r="7" fill="url(#gBrass)"/></g>
{mithu}
{hs}
<rect id="warm" x="0" y="0" width="1100" height="2000" fill="#ffb86b" opacity=".08" style="mix-blend-mode:screen"/>
{sparkle("sp0", NAIL[0], NAIL[1] + 40, 1.0)}
{sparkle("sp1", MI[0] + 12 * MS, MI[1] - 230 * MS, .9)}
{sparkle("sp2", 520, 1420, 1.3)}
{sparkle("sp3", 540, 1500, 1.4)}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffe9c7}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:110px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:66px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#c2185b;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  var lim = 720;
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > lim && fs > 30) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
