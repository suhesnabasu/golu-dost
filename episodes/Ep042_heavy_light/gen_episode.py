"""Golu & Dost Ep 42 — गोलू की पहेली #9: भारी या हल्का? / Heavy or Light? (seesaw riddle, winter park at golden hour)
The plank is a damped spring simulated in Python; objects ride on it (attr transforms, 30 fps). usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes + yellow knot (rig) + Ep26 scarf tail
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)
KIDS = ns["KIDS"]
ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka.replace(' transform="translate(150,1880) scale(.78)"', '')
kb = kb.replace(' transform="translate(930,1880) scale(.78)"', '')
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
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff3c4"), (.45, "#ffe9a088"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gCanopy", [(0, "#a8ef7a"), (.55, "#58c24a"), (1, "#2f8f3a")], "38%", "30%", "75%"),
    rg("gBell", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#c98a10")], "36%", "28%", "78%"),
    rg("gSunPatch", [(0, "#fff7d6aa"), (1, "#fff7d600")], "50%", "50%", "50%"),
    rg("gStarP", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "35%", "70%"),
    rg("gHeartP", [(0, "#ffb3c8"), (.55, "#ff4d6d"), (1, "#d81b45")], "38%", "30%", "75%"),
    lg("gSkyP", [(0, "#8fd0f5"), (.65, "#c9e9fb"), (1, "#fff3dc")]),
    lg("gGrassP", [(0, "#b4e08a"), (1, "#62ad48")]),
    rg("gShowGlow", [(0, "#fffbe6ee"), (.6, "#fff0a0aa"), (1, "#fff0a000")], "50%", "50%", "50%"),
    rg("gYarn", [(0, "#ff9a94"), (.5, "#ee3f4b"), (1, "#a81a30")], "36%", "28%", "78%"),
    rg("gLeafT", [(0, "#ffe08a"), (.6, "#f0a83a"), (1, "#c9762a")], "38%", "30%", "75%"),
    lg("gPole", [(0, "#4fd0e8"), (1, "#1f8fc4")]), lg("gSeat", [(0, "#ffd95a"), (1, "#f09a10")]), lg("gWood", [(0, "#d39a62"), (1, "#a86a3a")]),
])
DEFS42 = "".join([lg("gSkyG", [(0, "#6fbef5"), (.3, "#b5dcf7"), (.52, "#ffe6cf"), (.66, "#ffd9a8"), (1, "#ffe9c7")]), lg("gTrk", [(0, "#8a5530"), (.6, "#c58a56"), (1, "#a86a3a")], 1, 0), lg("gPlank", [(0, "#ffe07a"), (1, "#f2a51e")]),
    rg("gPk0", [(0, "#ffc877"), (.5, "#ff9a3a"), (1, "#e8711a")], "38%", "26%", "85%"), rg("gPk1", [(0, "#ffb55a"), (.55, "#f78a2a"), (1, "#d8600f")], "40%", "26%", "85%"), rg("gPk2", [(0, "#ffa548"), (.55, "#ea7418"), (1, "#c2500c")], "40%", "26%", "85%"),
    rg("gBal", [(0, "#ff9aa6"), (.5, "#ff4d66"), (1, "#c8203f")], "36%", "28%", "80%"), rg("gConeS", [(0, "#e3ab70"), (.6, "#b87842"), (1, "#8f5a30")], "45%", "25%", "85%"),
    rg("gCoco", [(0, "#d39a5c"), (.55, "#a9713f"), (1, "#6e4423")], "36%", "28%", "78%"), rg("gPin", [(0, "#ff9aa6"), (.5, "#f0304a"), (1, "#a8142e")], "36%", "28%", "78%")])
# ---------------- timeline helpers ----------------
J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.03,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def bhappy(t0, t1):
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-happy",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def klook(x, t, y=0): tl(f'tl.to(".kpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def garm(side, rot, t, d=.25, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_nod(t): tl(f'tl.fromTo("#g-head",{{y:0}},{{y:16,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def kids_cheer(t, hold=.9):
    for k, dd, a in (("A", 0, 98), ("B", .08, 118)): kidarms(k, a, t + dd, .18, "back.out(1.4)"); kidarms(k, 0, t + dd + hold, .3, "power2.inOut")
def kids_talk(t, dur):
    for k, d in (("A", 0), ("B", .1)):
        n = int(dur / .11)
        tl(f'tl.set("#kid{k} .ksmile",{{opacity:0}},{f(t+d)});')
        for j in range(n):
            big = j % 2 == 0
            tl(f'tl.set("#kid{k} .kmouth",{{opacity:{1 if big else 0}}},{f(t+d+j*.11)}); tl.set("#kid{k} .ksmall",{{opacity:{0 if big else 1}}},{f(t+d+j*.11)});')
        tl(f'tl.set("#kid{k} .kmouth",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmall",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmile",{{opacity:1}},{f(t+d+n*.11)});')
def ktalk(lid): kids_talk(CUE[lid], D[lid])
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    x = min(0, max(1080 * (1 - s), px * (1 - s))); y = min(0, max(1920 * (1 - s), py * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x:.1f},y:{y:.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, mid=None, hide=True, show=True):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 150)
    if show: tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')

#=== LAYOUT (screen coords, no world zoom)
GX, GY, GS = 500, 1556, .86
PX, PY, ARM = 500, 1500, 330          # seesaw: bolt, distance of both seats (equal!)
AM = 14.0
MI = (138, 1066, .7); BU = (884, 1150, .56)
FPS = 30
def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def rot(x, y, a): a = math.radians(a); return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
# ---- plank physics: damped spring toward a target, soft stops at +-AM (right down = +)
PH = [(0, -AM, 60, 12, None), (T["slam"], AM, 900, 10, None), (T["poff"], 0, 55, 9, None), (T["pin1"], 0, 500, 45, None), (T["out1"], -AM, 170, 4, None),
      (T["pin2"] - .1, 0, 190, 22, None), (T["pin2"] + .4, 0, 500, 45, None), (T["out2"], 0, 85, 3.6, 75), (T["out2"] + 1.9, 0, 300, 34, None), (T["tip"], -AM, 26, 3, None)]
SUB = 16; _a = []; a, v = -AM, 0.0; pi = 0
for i in range(int(DUR * FPS) * SUB + SUB + 1):
    t = i / (FPS * SUB)
    while pi + 1 < len(PH) and t >= PH[pi + 1][0]:
        pi += 1
        if PH[pi][4]: v = PH[pi][4]
    _, tg, k, c, _x = PH[pi]; dt = 1 / (FPS * SUB)
    v += (k * (tg - a) - c * v) * dt; a += v * dt
    if a > AM: a = AM; v = -v * .22 if abs(v) > 8 else 0
    if a < -AM: a = -AM; v = -v * .22 if abs(v) > 8 else 0
    if i % SUB == 0: _a.append(a)
def ang(t): return _a[max(0, min(len(_a) - 1, int(round(t * FPS))))]
assert abs(ang(0) + AM) < .3 and abs(ang(DUR) + AM) < .8, (ang(0), ang(DUR))
def seat(t, side, up=0, x=None):      # point on the plank top at one seat; up = height above the plank
    dx, dy = rot((ARM if x is None else x) * side, -22 - up, ang(t)); return PX + dx, PY + dy
OFF = (-900, -900, 0, 1, 1)
def sq(t, t0, amt): d = t - t0; return 0 if d < 0 else amt * math.exp(-d * 8) * math.cos(d * 24)
def on(t, side, up=0, t0=-9, amt=0): x, y = seat(t, side, up); s = sq(t, t0, amt); return x, y, ang(t), 1 + s * .7, 1 - s
def arc(t, t0, d, p0, p1, h, r=0): k = (t - t0) / d; return p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k - 4 * k * (1 - k) * h, r * k, 1, 1
def drop(t, tl_, side, y0=760, d=.42, dx=0):  # accelerating fall onto a seat
    k = max(0, 1 - (tl_ - t) / d); x, y = seat(tl_, side); return x + dx * (1 - k * k), y - (y - y0) * (1 - k * k), 0, .97, 1.05
# ---- objects: origin = bottom centre
def pumpkin(t):
    if t < T["slam"] or t > DUR - .5:
        u = t if t < 1 else t - DUR; t0 = T["slam"] - .72; k = (u - t0) / .72
        if k < 0: return OFF
        x1, y1 = seat(0, 1); return x1 + 480 * (1 - k) ** 1.5, y1 - 60 * (1 - k) - 420 * k * (1 - k), 40 * (1 - k), 1, 1
    if t <= T["poff"]: return on(t, 1, 0, T["slam"], .2)
    if t < T["poff"] + .62: p = arc(t, T["poff"], .62, seat(T["poff"], 1), (1300, 1560), 190, 70); return p
    return OFF
CS = 1.28
def coco1(t):
    if t < T["c1"] - .42: return OFF
    if t < T["c1"]: return drop(t, T["c1"], -1, 640, .42, 215)
    if t < T["coff"]: return on(t, -1, 0, T["c1"], .16)
    if t < T["coff"] + .55: return arc(t, T["coff"], .55, seat(T["coff"], -1), (-190, 1560), 170, -90)
    return OFF
def coco2(t):
    if t < T["c2"] - .42: return OFF
    if t < T["c2"]: return drop(t, T["c2"], 1, 1160, .34, 130)
    if t < T["coff"]: return on(t, 1, 0, T["c2"], .16)
    if t < T["coff"] + .55: return arc(t, T["coff"], .55, seat(T["coff"], 1), (1270, 1560), 190, 90)
    return OFF
def balloon(t):
    b0 = T["bal"] - 1.75
    if t < b0: return OFF
    if t < T["bal"]:
        k = (t - b0) / 1.75; e = 1 - (1 - k) ** 1.6; x, y = seat(T["bal"], 1); return x + 330 * (1 - e) ** 1.5 + 22 * math.sin(k * 9) * (1 - k), y - 120 * (1 - e) - 70 * math.sin(math.pi * k), 9 * math.sin(k * 9) * (1 - k), 1, 1
    if t < T["boff"]:
        x, y, r, _, _ = on(t, 1); w = t - T["bal"]; lift = 10 * abs(math.sin(w * 3.2)) if t > T["out1"] + .3 else 0
        return x, y - lift, r * .35 + 3.5 * math.sin(w * 3.1), 1, 1
    if t < T["boff"] + .9: k = (t - T["boff"]) / .9; x, y = seat(T["boff"], 1); return x + 480 * k ** 1.3, y - 70 * math.sin(math.pi * k) + 60 * k, 50 * k, 1, 1
    return OFF
def hatpt(): return MI[0] + 14 * MI[2], MI[1] - 226 * MI[2]
def cone(t):      # pine cone: seat -> Mithu -> on the coconut -> seat
    if t <= T["slam"] + .04: return on(t, -1)
    if t < T["hat"]: p0 = seat(T["slam"], -1); v = arc(t, T["slam"] + .04, T["hat"] - T["slam"] - .04, p0, (hatpt()[0], hatpt()[1] + 8), 290, 354); k = (t - T["slam"] - .04) / (T["hat"] - T["slam"] - .04); return (v[0] + 118 * math.sin(math.pi * k),) + v[1:]
    if t < T["drop"]: return OFF
    if t < T["tip"]: p1 = seat(T["tip"], -1, 136); k = (t - T["drop"]) / (T["tip"] - T["drop"]); h = hatpt(); return h[0] + (p1[0] - h[0]) * k + 105 * math.sin(math.pi * k ** .7) , h[1] + (p1[1] - h[1]) * k * k, 0, 1, 1
    up = 136
    if t > T["coff"]: up = 136 * max(0, 1 - ((t - T["coff"]) / .26) ** 2)
    return on(t, -1, up, T["tip"] if t < T["coff"] else T["coff"] + .26, .14)
def mat(v): return f"translate({v[0]:.1f},{v[1]:.1f}) rotate({v[2]:.1f}) scale({v[3]:.3f},{v[4]:.3f})"
# Chunmun + pin
PINT = [(T["pin1"], 1), (T["out1"], 0), (T["pin2"], 1), (T["out2"], 0)]
def pinned(t):
    v_ = 0.0
    for t0, s in PINT:
        k = sm((t - t0 + .16) / .16) if s else sm((t - t0) / .16); v_ = v_ + (s - v_) * k if t > t0 - .17 else v_
    return v_
def pin(t):
    k = pinned(t); dx, dy = rot(54, -98, ang(t) * .5); return f"translate({PX + dx * (1 - k):.1f},{PY - 14 * 0 + dy * (1 - k):.1f}) rotate({ang(t) * .5 * (1 - k):.1f}) scale({1.0:.2f})"

#=== ART
def pumpkin_svg():
    lobes = "".join(f'<ellipse cx="{x}" cy="-92" rx="{rx}" ry="{ry}" fill="url(#gPk{i})"/>' for x, rx, ry, i in ((-84, 46, 76, 2), (84, 46, 76, 2), (-48, 52, 86, 1), (48, 52, 86, 1), (0, 50, 92, 0)))
    cr = "".join(f'<path d="{d}" stroke="#c9560f" stroke-width="5" fill="none" stroke-linecap="round" opacity=".45"/>' for d in ("M-26,-176 Q-52,-92 -26,-12", "M26,-176 Q52,-92 26,-12", "M-66,-164 Q-104,-92 -66,-20", "M66,-164 Q104,-92 66,-20"))
    return (f'{lobes}{cr}<path d="M-12,-176 Q-16,-206 6,-222 L30,-214 Q14,-200 16,-176Z" fill="#5e9b3c"/><path d="M14,-184 q34,-26 62,-4 q-28,26 -62,4Z" fill="#7cc04e"/><ellipse cx="-44" cy="-138" rx="22" ry="12" fill="#fff" opacity=".5" transform="rotate(-34 -44 -138)"/>')
def balloon_svg():
    return ('<g transform="translate(18,0) scale(.88)"><path d="M-13,0 L13,0 L5,-18 L-5,-18Z" fill="#c2203f"/><path d="M0,-14 C-62,-52 -118,-112 -118,-178 C-118,-246 -66,-292 0,-292 C66,-292 118,-246 118,-178 C118,-112 62,-52 0,-14Z" fill="url(#gBal)"/>'
            '<path d="M-84,-200 Q-78,-252 -34,-268" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" opacity=".8"/><circle cx="-86" cy="-168" r="10" fill="#fff" opacity=".75"/><path d="M96,-150 Q78,-86 26,-48" stroke="#ffd0d8" stroke-width="9" fill="none" stroke-linecap="round" opacity=".5"/></g>')
def cone_svg(s=1.0):      # origin = bottom
    rows = ""
    for j, (y, w, n) in enumerate(((-92, 20, 2), (-74, 33, 3), (-54, 41, 4), (-34, 39, 3), (-16, 28, 3))):
        for i in range(n):
            x = -w + (2 * w) * (i / (n - 1)); r = 15 if j else 12
            rows += f'<path d="M{x-r:.0f},{y-5} Q{x:.0f},{y-18} {x+r:.0f},{y-5} Q{x+r*.7:.0f},{y+13} {x:.0f},{y+15} Q{x-r*.7:.0f},{y+13} {x-r:.0f},{y-5}Z" fill="url(#gConeS)"/><path d="M{x-r*.55:.0f},{y+8} Q{x:.0f},{y+16} {x+r*.55:.0f},{y+8}" stroke="#ffe3bb" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return f'<g transform="scale({s})"><path d="M0,-112 C34,-104 54,-72 50,-40 C46,-12 26,0 0,0 C-26,0 -46,-12 -50,-40 C-54,-72 -34,-104 0,-112Z" fill="#8a5430"/>{rows}<path d="M0,-108 q-3,-12 4,-18" stroke="#8a5430" stroke-width="8" stroke-linecap="round" fill="none"/></g>'
def coco_svg():
    import random; random.seed(39); fib = ""
    for k in range(30):
        an = random.uniform(0, 2*math.pi); r = 52*math.sqrt(random.random())*.9; x, y = r*math.cos(an), r*math.sin(an)
        fib += f'<path d="M{x:.0f},{y:.0f} q{random.uniform(-8,8):.0f},{random.uniform(6,10):.0f} {random.uniform(-4,4):.0f},{random.uniform(16,24):.0f}" stroke="{random.choice(("#7a4a22","#e6bd86","#8f5c2a"))}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".65"/>'
    edge = "".join(f'<path d="M{52*math.cos(t):.0f},{52*math.sin(t):.0f} q{6*math.cos(t+.8):.0f},{6*math.sin(t+.8):.0f} {10*math.cos(t+.4):.0f},{10*math.sin(t+.4):.0f}" stroke="#a87340" stroke-width="4" fill="none" stroke-linecap="round"/>' for t in [q*math.pi/9 + .1*((q*7)%3) for q in range(18)])
    piece = ('<g transform="translate(30,34) rotate(-14)"><path d="M-40,-10 A40,40 0 0 0 40,-10 Z" fill="#8f5c2a"/><path d="M-34,-10 A34,33 0 0 0 34,-10 Z" fill="#ffffff"/><path d="M-20,-10 A20,15 0 0 0 20,-10 Z" fill="#e9f3fb"/><ellipse cx="0" cy="-10" rx="40" ry="5" fill="#fffdf6"/></g>')
    return (f'<g transform="scale({CS}) translate(0,-57)">{edge}<circle r="58" fill="url(#gCoco)"/><g clip-path="url(#clipCoco)">{fib}</g><ellipse cx="-22" cy="-28" rx="18" ry="10" fill="#fff0d4" opacity=".5" transform="rotate(-30 -22 -28)"/>{piece}</g>')
BASE = (f'<ellipse cx="{PX}" cy="1642" rx="430" ry="22" fill="#2a5a3a" opacity=".2"/><path d="M{PX-20},{PY+4} L{PX-96},1640 M{PX+20},{PY+4} L{PX+96},1640" stroke="url(#gPole)" stroke-width="42" stroke-linecap="round"/><path d="M{PX-74},1586 H{PX+74}" stroke="#3fc0c8" stroke-width="24" stroke-linecap="round"/>'
        f'<path d="M{PX-34},{PY+20} L{PX-102},1630" stroke="#d6fbff" stroke-width="7" stroke-linecap="round" opacity=".7"/>')
PLANK = ('<rect x="-412" y="-22" width="824" height="46" rx="23" fill="url(#gPlank)"/><rect x="-392" y="-16" width="784" height="11" rx="5.5" fill="#fff6c4" opacity=".85"/>'
         + "".join(f'<rect x="{x-26}" y="-24" width="52" height="50" rx="22" fill="#ff7fa8"/><rect x="{x-18}" y="-18" width="36" height="9" rx="4.5" fill="#ffd6e4" opacity=".9"/>' for x in (-398, 398))
         + "".join(f'<rect x="{x-92}" y="-30" width="184" height="16" rx="8" fill="#5fd0e8"/><rect x="{x-80}" y="-28" width="160" height="5" rx="2.5" fill="#e6fbff" opacity=".9"/>' for x in (-ARM, ARM)))
BOLT = f'<circle cx="{PX}" cy="{PY}" r="31" fill="url(#gStarP)"/><circle cx="{PX}" cy="{PY}" r="12" fill="#a86a10" opacity=".55"/>'
PIN = '<path d="M0,0 V30" stroke="#c7d3e6" stroke-width="10" stroke-linecap="round"/><circle r="23" fill="url(#gPin)"/><ellipse cx="-7" cy="-8" rx="8" ry="5" fill="#fff" opacity=".75"/>'
def dust(i, x, y): return f'<g id="{i}" opacity="0"><g transform="translate({x},{y})">' + "".join(f'<circle class="{i}c" cx="{dx}" cy="{dy}" r="{r}" fill="#fff3da"/>' for dx, dy, r in ((-96, 4, 24), (-58, -12, 30), (64, -10, 30), (104, 4, 24), (0, 6, 22))) + '</g></g>'
def tree_left():
    return ('<ellipse cx="-10" cy="1632" rx="150" ry="20" fill="#2a5a3a" opacity=".2"/><path d="M-90,1640 C-60,1480 -70,1200 -70,700 L26,700 C30,1000 14,1300 30,1500 C36,1570 56,1612 84,1640Z" fill="url(#gTrk)"/><path d="M-10,1030 C70,1076 170,1086 262,1066" stroke="#b87442" stroke-width="32" fill="none" stroke-linecap="round"/><path d="M6,1026 C80,1066 170,1076 250,1057" stroke="#e8b880" stroke-width="8" fill="none" stroke-linecap="round" opacity=".85"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gLeafT)"/>' for x, y, r in ((-20, 640, 120), (70, 700, 84), (-30, 800, 104), (58, 800, 66), (120, 650, 46))) + '<g transform="translate(258,1046) rotate(-30)">' + leaf("#f0a83a", .8) + '</g>')
def stump():
    x, y, _ = BU
    return (f'<ellipse cx="{x}" cy="{y+112}" rx="104" ry="15" fill="#2a5a3a" opacity=".22"/><path d="M{x-76},{y} L{x-86},{y+110} Q{x},{y+126} {x+86},{y+110} L{x+76},{y}Z" fill="url(#gWood)"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="76" ry="16" fill="#f3d09a"/><ellipse cx="{x}" cy="{y}" rx="48" ry="9" fill="none" stroke="#c98a4e" stroke-width="4"/>')

LEAFC = ["#ffb020", "#ff7a2a", "#e85a1a", "#ffd34a", "#c9a227"]
def leaf(c, s=1): return f'<g transform="scale({s})"><path d="M-22,0 Q0,-24 22,0 Q0,24 -22,0Z" fill="{c}"/><path d="M-18,0 L20,0" stroke="#8a4a10" stroke-width="3" opacity=".6"/></g>'
def park():
    trees = "".join(f'<g transform="translate({x},{y}) scale({s})" filter="url(#fblurT)"><rect x="-12" y="-30" width="24" height="110" rx="8" fill="#a8714a"/><circle cy="-80" r="78" fill="url(#{c})"/><circle cx="-56" cy="-46" r="48" fill="url(#{c})"/><circle cx="58" cy="-48" r="50" fill="url(#{c})"/></g>'
                    for x, y, s, c in [(60, 1120, 1.25, "gLeafT"), (250, 1090, .9, "gCanopy"), (470, 1110, .75, "gLeafT"), (800, 1105, .8, "gCanopy"), (1010, 1115, 1.2, "gLeafT")])
    ground = "".join(f'<g transform="translate({x},{y}) rotate({r})">{leaf(LEAFC[i%5], .9)}</g>' for i, (x, y, r) in enumerate([(60, 1560, 20), (330, 1600, -30), (590, 1770, 60), (760, 1790, -10), (990, 1580, 40), (110, 1840, -50), (960, 1830, 15), (520, 1850, 35)]))
    flowers = "".join(ns["flower"](x, y, c, i) for i, (x, y, c) in enumerate([(60, 1440, "#ffc51c"), (285, 1455, "#ff6b9a"), (1005, 1455, "#a66bff")]))
    tufts = "".join(f'<path d="M{x},{y} q-6,-22 -14,-28 M{x},{y} q0,-26 2,-36 M{x},{y} q6,-22 16,-26" stroke="#4f9a3c" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y in [((i * 173) % 1060 + 10, 1530 + (i * 97) % 370) for i in range(16)])
    return (f'<g filter="url(#fblurH)"><ellipse cx="200" cy="1210" rx="560" ry="170" fill="#bfe3c8"/><ellipse cx="900" cy="1220" rx="600" ry="190" fill="#aedcb4"/></g>{trees}'
            f'<g id="mist" opacity=".6">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#ffffff" filter="url(#fblurH)"/>' for x, y, rx in ((120, 1185, 260), (560, 1200, 300), (980, 1180, 260), (1300, 1195, 280))) + '</g>'
            f'<path d="M0,1230 Q540,1180 1080,1230 V1980 H0Z" fill="url(#gGrassP)"/><path d="M0,1500 Q540,1455 1080,1505 L1080,1560 Q540,1505 0,1555Z" fill="#d3f2a8" opacity=".45"/>{tufts}{ground}{flowers}')

#=== CARDS
DN = '<svg viewBox="0 0 60 60"><path d="M22,4 h16 v26 h16 L30,57 L6,30 h16Z" fill="#e0282e"/></svg>'; UP = '<svg viewBox="0 0 60 60"><path d="M22,56 h16 v-26 h16 L30,3 L6,30 h16Z" fill="#1e88e5"/></svg>'
EQ = '<svg viewBox="0 0 60 60"><path d="M8,20 h44 M8,42 h44" stroke="#16853a" stroke-width="12" stroke-linecap="round"/></svg>'
WORDS = [("wHook", "भारी या हल्का?", "Heavy or Light?", "#6a1fc2"), ("wHeavy", DN + "भारी", "Heavy", "#e0282e"), ("wLight", UP + "हल्का", "Light", "#1565c0"),
         ("wRule", "जो भारी, वो नीचे!", "Heavy goes down!", "#e0282e"), ("wYou1", "तुम बताओ! ?", "You tell!", "#6a1fc2"), ("wCoco", DN + "नारियल भारी!", "Coconut is heavy!", "#e0282e"),
         ("wBal", UP + "गुब्बारा हल्का!", "Balloon is light!", "#1565c0"), ("wBig", "बड़ा हमेशा भारी नहीं!", "Big is not always heavy!", "#b8400a"),
         ("wTwo", "कौन-सा भारी है?", "Which is heavy?", "#6a1fc2"), ("wEq", EQ + "बराबर", "Equal", "#16853a"), ("wHome", "तुम्हारे घर में क्या हल्का है?", "What's light at home?", "#1565c0"),
         ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2")]
REC = [("r0", DN, "भारी", "Heavy", "#e0282e"), ("r1", UP, "हल्का", "Light", "#1565c0"), ("r2", EQ, "बराबर", "Equal", "#16853a")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #9 · Golu\'s Riddles</div>'
    for i, hi, en, c in WORDS: w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div id="nums">' + "".join(f'<div class="num" data-layout-allow-overflow id="{i}"><div class="ic">{ic}</div><div class="nh" style="color:{c}">{h}</div><div class="ne">{e}</div></div>' for i, ic, h, e, c in REC) + '</div>'
    w += '<div class="word two" id="wNames"><div class="nm" id="nmC"><div class="nh" style="color:#8a4a12">नारियल</div><div class="ne">Coconut</div></div><div class="or">?</div><div class="nm" id="nmB"><div class="nh" style="color:#d81b45">गुब्बारा</div><div class="ne">Balloon</div></div></div>'
    w += '<div class="thud" id="thud">धम! <span>THUD!</span></div>'
    return w
#=== TIMELINE
def frames(sel, fn, t0=0, t1=None, only_change=True):
    last = None
    for i in range(int(t0 * FPS), int((DUR if t1 is None else t1) * FPS) + 1):
        v = fn(i / FPS)
        if v != last: tl(f'tl.set("{sel}",{{attr:{{transform:"{v}"}}}},{max(0, i/FPS-.004):.4f});'); last = v
def gl(x, t, y=0): look(max(-13, min(13, x)), t, max(-16, min(11, y)))
def bl(x, t, y=0): blook(max(-12, min(12, x)), t, max(-8, min(8, y)))
def ml(x, t, y=0): mlook(max(-5, min(5, x)), t, max(-5, min(5, y)))
def chl(t, dx, dy): tl(f'tl.to("#mo-pu",{{x:{dx},y:{dy},duration:.15}},{f(t)});')
def chhappy(t0, t1): tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-happy",{{opacity:1}},{f(t0)}); tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-happy",{{opacity:0}},{f(t1)});')
def charm(rot_, t, d=.15): tl(f'tl.to("#mo-armR",{{rotation:{rot_},svgOrigin:"36 -50",duration:{d},ease:"power2.out"}},{f(t)});')
def thudfx(i, t):
    tl(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:.95,duration:.06,immediateRender:false}},{f(t)}); tl.to("#{i}",{{opacity:0,duration:.45,ease:"power1.in"}},{f(t+.16)});')
    tl(f'tl.fromTo(".{i}c",{{attr:{{r:8}}}},{{attr:{{r:34}},duration:.5,ease:"power2.out",immediateRender:false}},{f(t)});')
def shake(t, a=7):
    for j, (x, y) in enumerate(((0, a), (-a * .5, -a * .6), (a * .4, a * .35), (0, 0))): tl(f'tl.to("#punch",{{x:{x},y:{y},duration:.05}},{f(t+j*.05)});')
def ears(r, t, d=.2): tl(f'tl.to("#b-earL",{{rotation:{-r},duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#b-earR",{{rotation:{r},duration:{d},ease:"back.out(2)"}},{f(t+.05)});')
def paw(t0, t1):
    barm("R", -108, t0, .2); tl(f'tl.to("#b-armR",{{rotation:-90,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:{max(1, 2*int((t1-t0-.3)/.3)-1)},ease:"sine.inOut"}},{f(t0+.22)});'); barm("R", 0, t1, .25, "power2.inOut")
def viewer(t):      # 1 s thinking pause
    gl(0, t, 4); bl(0, t, 2); tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-7,svgOrigin:"0 -240",duration:.28,yoyo:true,repeat:1,repeatDelay:.4,ease:"power2.inOut",immediateRender:false}},{f(t)});')
def build():
    C = CUE
    tl('gsap.set(".word,.num,.thud",{opacity:0,scale:.3}); gsap.set(".spk,#b-stars",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:8}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.965,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#mo-head",{{rotation:4,svgOrigin:"0 -50",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.3);')
    tl(f'tl.fromTo("#mist",{{x:0}},{{x:-120,duration:{DUR/2},yoyo:true,repeat:1,ease:"sine.inOut"}},0); tl.fromTo("#cl0",{{x:0}},{{x:60,duration:{DUR/2},yoyo:true,repeat:1,ease:"sine.inOut"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-50,duration:{DUR/2},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    for k in range(9):
        a0 = (k * 5.1) % (DUR - 7); tl(f'tl.fromTo("#fl{k}",{{x:0,y:0,rotation:0}},{{x:{-120 if k%2 else 120},y:760,rotation:{300 if k%2 else -260},duration:6.5,ease:"none",immediateRender:false}},{f(a0)}); tl.to("#fl{k}",{{opacity:.85,duration:.5}},{f(a0)}); tl.to("#fl{k}",{{opacity:0,duration:.6}},{f(a0+5.9)});')
    for k in range(int(DUR / 3)):
        t = 2.9 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # computed motion
    frames("#plank", lambda t: f"translate({PX},{PY}) rotate({ang(t):.2f})")
    frames("#chun", lambda t: f"translate({PX + 22 * math.sin(math.radians(ang(t))):.1f},{PY-24}) rotate({ang(t)*.5:.2f}) scale(.76)")
    frames("#pin", pin)
    for s, fn in (("#oP", pumpkin), ("#oC1", coco1), ("#oC2", coco2), ("#oB", balloon), ("#oN", cone)): frames(s, lambda t, fn=fn: mat(fn(t)))
    # ===== HOOK
    tl('gsap.set("#wHook",{opacity:1,scale:1}); tl.set("#wHook",{opacity:1,scale:1},0); gsap.set("#gwrap .pup",{x:13,y:4}); tl.set("#gwrap .pup",{x:13,y:4},0); gsap.set("#mo-armR",{rotation:-118,svgOrigin:"36 -50"}); tl.set("#mo-armR",{rotation:-118,svgOrigin:"36 -50"},0);')
    s = T["slam"]; thudfx("du", s + .1); shake(s + .08, 9); bl(-8, 0, 8); ml(5, 0, 5)
    tl(f'tl.fromTo("#thud",{{opacity:0,scale:.3,rotation:-8}},{{opacity:1,scale:1,rotation:-8,duration:.16,ease:"back.out(2.5)",immediateRender:false}},{f(s+.06)}); tl.to("#thud",{{opacity:0,duration:.2}},{f(s+1.15)});')
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-34,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(s+.1)}); tl.fromTo("#rbunny",{{y:0}},{{y:-30,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(s+.14)}); tl.fromTo("#chunj",{{y:0}},{{y:-30,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(s+.05)});')
    ears(14, s + .1); ears(0, s + .8, .3)
    gl(-12, s + .45, -14); bl(-12, s + .4, -4); trunk(-30, s + .1, .15); trunk(8, s + 1.0, .35)
    h = T["hat"]; tl(f'tl.set("#m-hat",{{opacity:1}},{f(h)});'); sparkle_at(2, h)
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h)});'); ml(0, h, -5)
    mtalk("m1"); m_wing(C["m1"], 4); happy(C["m1"] + .2, END("m1") - .1); bhappy(C["m1"] + .3, END("m1")); gl(-12, C["m1"], -10)
    word_out("wHook", C["g2"] - .05)
    # ===== भारी / हल्का
    gl(13, C["g2"] - .1, 10); bl(-4, C["g2"], 8); ml(5, C["g2"], 5); trunk(30, C["g2"], .25); g_nod(C["g2"] + .5)
    tl(f'tl.fromTo("#oPj",{{scaleX:1,scaleY:1}},{{scaleX:1.07,scaleY:.92,transformOrigin:"50% 100%",duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(C["k1"]+.02)});')
    card("wHeavy", C["g2"] + .35, C["g3"] + .05); sparkle_at(0, C["k1"])
    bunny_cheer(C["k1"], .7)
    gl(-13, C["g3"] - .05, -14); bl(-12, C["g3"], -3); trunk(-40, C["g3"], .25); garm("L", 108, C["g3"] + .05, .22); garm("L", 0, C["k2"] + .3, .3, "power2.inOut"); trunk(8, C["k2"] + .5, .3)
    tl(f'tl.fromTo("#m-all",{{y:0}},{{y:-26,duration:.2,yoyo:true,repeat:5,ease:"power2.out",immediateRender:false}},{f(C["g3"]+.3)});')
    card("wLight", C["g3"] + .9, C["g4"] - .0); m_wing(C["k2"], 3)
    gl(13, C["g4"], 10); g_nod(C["g4"] + .7); trunk(30, C["g4"], .2); trunk(8, T["poff"] + .1, .3); card("wRule", C["g4"] + .1, C["g5"] + .02); bl(-2, C["g4"], 8)
    def pinin(t): charm(10, t - .2, .2); tl(f'tl.fromTo("#chunj",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t-.02)}); tl.fromTo("#pinr",{{attr:{{r:26}},opacity:.9}},{{attr:{{r:62}},opacity:0,duration:.35,immediateRender:false}},{f(t)});')
    def pinout(t): charm(-118, t, .16); chhappy(t + .05, t + 1.3); tl(f'tl.fromTo("#chunj",{{y:0}},{{y:-16,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#pinr",{{attr:{{r:26}},opacity:.9}},{{attr:{{r:62}},opacity:0,duration:.35,immediateRender:false}},{f(t)});')
    pinin(T["pin1"])
    # ===== riddle 1
    word_in("wNames", C["g5"] + .02, False); word_out("wNames", C["g6"] - .02)
    tl(f'tl.fromTo("#nmC",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(T["c1"])}); tl.fromTo("#nmB",{{scale:1}},{{scale:1.05,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(C["g5"]+1.4)});')
    gl(-13, C["g5"], -6); gl(-13, T["c1"], 10); bl(-12, C["g5"], 6); ml(3, C["g5"], 5); gl(13, T["c1"] + .35, 2); bl(6, T["c1"] + .35, 8); ml(5, T["c1"] + .4, 3)
    thudfx("dc", T["c1"]); shake(T["c1"], 3)
    b = C["b1"]; barm("R", -108, b, .16); b_hop(b + .05, 44); b_hop(b + .5, 30); barm("R", 0, END("b1") + .1, .3, "power2.inOut"); ears(10, b, .15); ears(0, END("b1"), .3); gl(13, b, -12)
    card("wYou1", C["g6"] - .0, T["out1"]); garm("R", -100, C["g6"], .22); garm("R", 0, C["g6"] + 1.2, .3, "power2.inOut"); viewer(C["g6"] + .6)
    for j in (.12, .56): tl(f'tl.fromTo("#wYou1 .card",{{scale:1}},{{scale:1.06,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["p1"]+j)});'); chl(T["p1"] + j, 3 if j < .3 else -3, 0)
    chl(T["out1"], 0, 0)
    pinout(T["out1"]); gl(-13, T["out1"] + .05, 11); bl(-12, T["out1"] + .1, 8); ml(3, T["out1"], 5); thudfx("dl", T["out1"] + .36); shake(T["out1"] + .34, 6)
    card("wCoco", C["g7"] + .1, C["b2"] + .02); trunk(-34, C["g7"], .22); trunk(8, C["b2"], .3); g_nod(C["g7"] + .5)
    b = C["b2"]; bl(0, b, 8); ears(16, b, .15); b_hop(b + .02, 36); ears(0, b + .9, .4); barm("L", 100, b + .05); barm("R", -100, b + .08); barm("L", 0, b + 1.1, .3, "power2.inOut"); barm("R", 0, b + 1.1, .3, "power2.inOut"); bhappy(b + 1.25, END("m2") + .1)
    card("wBal", b + .35, C["g8"] - .02); gl(13, b + .1, 4); mtalk("m2"); m_wing(C["m2"], 3); happy(C["m2"], END("m2"))
    g = C["g8"]; gl(0, g, 4); bl(-8, g, 2); tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-5,svgOrigin:"0 -240",duration:.18,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(g+.25)});')
    card("wBig", g + .05, C["g9"] - .04); happy(C["k4"], T["boff"] + .1); gl(13, T["boff"] + .1, 0); bl(10, T["boff"], 8); b_hop(C["k4"] + .1, 26); bunny_cheer(C["k4"] + .05, .8)
    pinin(T["pin2"])
    # ===== riddle 2
    g = C["g9"]; gl(-13, g + .05, 10); gl(13, T["c2"] - .3, -6); gl(13, T["c2"], 11); bl(-2, T["c2"], 8); thudfx("dr", T["c2"]); shake(T["c2"], 3); ml(5, T["c2"], 5)
    card("wTwo", g + .9, C["b4"] - .02)
    paw(C["b3"] - .05, C["b4"] - .1); b_hop(C["b3"], 24); gl(13, C["b3"], -14); g_nod(C["b3"] + .45); g_nod(C["b3"] + .85); bl(-12, C["b3"], 4)
    bl(0, C["b3"] + .8, 2); gl(0, T["p2"] + .5, 4)
    for j in (.12, .56): tl(f'tl.fromTo("#wTwo .card",{{scale:1}},{{scale:1.06,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["p2"]+j)});')
    b = C["b4"]; b_hop(b, 40); bhappy(b + .1, END("b4")); pinout(T["out2"]); gl(-8, T["out2"], 11); gl(8, T["out2"] + .4, 11); gl(0, T["out2"] + .9, 8); bl(-8, T["out2"], 8)
    card("wEq", b + .75, T["tip"] + .02); bhappy(C["k5"], END("k5") + .3); happy(C["k5"], END("k5")); bunny_cheer(C["k5"], 1.2); b_hop(C["k5"] + .1, 30); b_hop(C["k5"] + .65, 30); g_hop(C["k5"] + .1, 18); sparkle_at(3, C["k5"])
    # ===== pine cone gag
    mtalk("m3"); d = T["drop"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.16,ease:"power2.out"}},{f(d-.14)}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.3,ease:"back.out(2)"}},{f(d+.25)}); tl.set("#m-hat",{{opacity:0}},{f(d)});')
    ml(2, d, 5); gl(-13, d + .05, 0); gl(-13, T["tip"], 11); bl(-12, d + .1, 8); ears(14, T["tip"], .15); ears(0, T["tip"] + .9, .3)
    g = C["g11"]; trunk(-34, g, .2); garm("L", 60, g, .2); garm("L", 0, g + 1.1, .3, "power2.inOut"); trunk(8, g + 1.3, .3); happy(g + .9, END("g11")); chhappy(g + .4, g + 1.6); bhappy(g + .8, END("g11") + .2)
    # ===== recap pills, viewer, bye
    for j, (i, *_x) in enumerate(REC):
        t = T["rec"][j]; tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.26,ease:"back.out(2.2)",immediateRender:false}},{f(t-.04)}); tl.to("#{i}",{{opacity:0,scale:.6,duration:.16}},{f(C["g12"]-.12)});')
        g_hop(t, 18); b_hop(t + .06, 24)
    gl(0, C["k6"], -10); bl(-8, C["k6"], -6); ml(5, C["k6"], -4); bunny_cheer(C["k6"], 2.6); garm("L", 108, T["rec"][0], .2); garm("L", 0, T["rec"][0] + .9, .25); garm("R", -108, T["rec"][1], .2); garm("R", 0, T["rec"][1] + .9, .25)
    garm("L", 100, T["rec"][2], .2); garm("R", -100, T["rec"][2] + .04, .2); garm("L", 0, END("k6"), .3); garm("R", 0, END("k6"), .3); happy(T["rec"][2], END("k6"))
    g = C["g12"]; card("wHome", g, C["g13"] - .02); viewer(g + .3); ml(5, g, 0); viewer(T["p3"] + .1)
    for j in (.12, .56): tl(f'tl.fromTo("#wHome .card",{{scale:1}},{{scale:1.04,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["p3"]+j)});')
    y = C["g13"]; card("wBye", y, DUR - .42); happy(y + .1, y + 1.0); garm("L", 112, y + .05, .2); tl(f'tl.to("#g-armL",{{rotation:88,svgOrigin:"-128 -226",duration:.14,yoyo:true,repeat:5}},{f(y+.27)});'); garm("L", 0, y + 1.15, .25, "power2.inOut"); paw(y + .1, y + 1.0); m_wing(y + .1, 4); chhappy(y, y + 1)
    gl(13, DUR - .4, 4); bl(-8, DUR - .4, 8); ml(5, DUR - .4, 5)
    tl(f'tl.fromTo("#wHook",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.26,ease:"back.out(1.4)",immediateRender:false}},{f(DUR-.3)});')
    t = 3.4
    while t < DUR - 1:
        for s_, dd in (("#gwrap .pup", 0), (".mpup", 1.9), (".bpup", 1.3), ("#mo-pu", .7)):
            if t + dd < DUR - .6: tl(f'tl.to("{s_}",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+dd)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, vv in enumerate(Lv):
            tt = round(max(0, i / lips["fps"] - .004), 4)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = vv
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["bunny"], "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'
def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-128 L-11,-128Z" fill="#ffd27a" transform="rotate({a_})"/>' for a_ in range(0, 360, 30))
    P22 = __import__("props22"); mouse = P22.mouse()
    e0 = mouse.index('<g id="mo-eyes">'); e1 = mouse.index('</g>', e0); inner = mouse[e0 + len('<g id="mo-eyes">'):e1]; mouse = mouse[:e0] + f'<g id="mo-eyes"><g id="mo-pu">{inner}</g>' + mouse[e1:]
    hat = f'<g id="m-hat" opacity="0"><g transform="translate(14,-222) rotate(-6)">{cone_svg(.9 / MI[2])}</g></g>'
    mi = MITHU.replace('<g id="m-beak">', hat + '<g id="m-beak">', 1)
    obj = lambda i, svg, fn, j="", fl=' filter="url(#f3d)"': f'<g id="{i}" transform="{mat(fn(0))}"><g{j}><g{fl}>{svg}</g></g></g>'
    leaves = "".join(f'<g transform="translate({(k*211+60)%1040},{640+(k*67)%120})"><g id="fl{k}" opacity="0">{leaf(LEAFC[k%5], .75)}</g></g>' for k in range(9))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{P22.DEFS}{DEFS42}<clipPath id="clipCoco"><circle r="57"/></clipPath><filter id="fblurH" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="7"/></filter><filter id="fblurT" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3.2"/></filter></defs>
<rect y="-100" width="1080" height="2120" fill="url(#gSkyG)"/>
<g transform="translate(960,700) scale(.62)"><circle r="300" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
<g id="cl0">{cloud("cl0i", 330, 780, .6)}</g><g id="cl1">{cloud("cl1i", 700, 720, .5)}</g>
{park()}
{leaves}
<g>{tree_left()}</g>
<g transform="translate({MI[0]},{MI[1]}) scale({MI[2]})"><g filter="url(#f3d)">{mi}</g></g>
{stump()}
<g transform="translate({BU[0]},{BU[1]}) scale({BU[2]})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>
<ellipse cx="{GX}" cy="{GY+6}" rx="170" ry="26" fill="#2a5a3a" opacity=".22"/>
<g transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>
{BASE}{dust("dl", 176, 1606)}{dust("dr", 824, 1486)}{dust("dc", 176, 1486)}{dust("du", 824, 1606)}
{obj("oB", balloon_svg(), balloon, "", "")}
<g id="plank" transform="translate({PX},{PY}) rotate({ang(0):.2f})">{PLANK}</g>
{obj("oP", pumpkin_svg(), pumpkin, ' id="oPj"')}{obj("oC1", coco_svg(), coco1)}{obj("oC2", coco_svg(), coco2)}{obj("oN", cone_svg(.95), cone)}
<g id="chun" transform="translate({PX},{PY-24})"><g id="chunj"><g filter="url(#f3d)">{mouse}</g></g></g>
{BOLT}<circle id="pinr" cx="{PX}" cy="{PY}" r="26" fill="none" stroke="#ff4d6d" stroke-width="8" opacity="0"/><g id="pin" transform="{pin(0)}">{PIN}</g>
{sparkle("sp2", hatpt()[0], hatpt()[1]-50, 1.1)}{sparkle("sp3", PX, 1280, 2.2)}{sparkle("sp0", 824, 1330, 1.5)}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffe9c7}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam,#punch,#world,#ovl{position:absolute;inset:0}
#world{overflow:visible}
.word{position:absolute;left:24px;width:840px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 34px 12px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.18)}
.word .hi.lat{font-size:86px;line-height:1.06}
.word .en{font-size:60px;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 6px 0 rgba(20,20,60,.18)}
#wHeavy .hi,#wLight .hi,#wEq .hi{font-size:136px}#wHeavy svg,#wLight svg,#wEq svg{height:116px;width:116px}#wHeavy .en,#wLight .en,#wEq .en{font-size:76px}
.kw{display:inline-block;margin:0 .05em}.kn{display:inline-block;color:#6b6480;font-size:.72em}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.word svg{height:88px;width:88px;vertical-align:-8px;margin-right:14px}.num .ic svg{height:74px;width:74px;display:block;margin:10px auto 0}.word.two{display:flex;gap:18px;justify-content:center;align-items:center}.nm{background:rgba(255,246,232,.95);border-radius:40px;padding:10px 20px 14px;min-width:330px;box-shadow:0 6px 0 rgba(20,20,60,.18)}.nm .nh{font-size:78px;line-height:1.08;font-weight:800}.nm .ne{font-size:52px;line-height:1.05;font-weight:800;color:#1565c0}.or{font-size:96px;font-weight:800;color:#6a1fc2;-webkit-text-stroke:12px #fff;paint-order:stroke fill}.thud span{font-size:76px;color:#1565c0}.thud{position:absolute;left:490px;top:1612px;width:520px;white-space:nowrap;text-align:center;font-size:104px;line-height:1.1;font-weight:800;color:#e0282e;-webkit-text-stroke:16px #fff;paint-order:stroke fill}
#nums{position:absolute;top:388px;left:36px;width:830px;display:flex;justify-content:space-between}
.num{width:262px;background:rgba(255,246,232,.95);border-radius:40px;text-align:center;padding:0 4px 10px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.num .dg{font-size:108px;line-height:1.02;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill}
.num .nh{font-size:78px;line-height:1.05;font-weight:800;color:#43307a}.num .ne{font-size:54px;line-height:1.05;font-weight:800;color:#1565c0}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 750 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
