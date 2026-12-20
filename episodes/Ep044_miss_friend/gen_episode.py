"""Golu & Dost Ep 44 — गोलू की कहानियाँ #12: याद आती है / I Miss My Friend (Golu's bedroom at night, string phone, video call).
usage: python3 gen_episode.py <project dir>"""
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
# indoors at night: no cap / sweater (continuity: no winter clothes indoors)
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
GX, GY, GS = 560, 1850, .80          # Golu sits in bed, quilt over his legs
MI = (868, 1150, .66)                 # Mithu on the window sill
BU = (210, 1712, .5)                  # Bunny on her pillow (left)
FPS = 30
QT = 1748                              # quilt top at Golu
SILL = 1150
def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def mat(v): return f"translate({v[0]:.1f},{v[1]:.1f}) rotate({v[2]:.1f}) scale({v[3]:.3f},{v[4]:.3f})"
def frames(sel, fn, t0=0, t1=None, attr="transform"):
    last = None
    for i in range(int(t0 * FPS), int((DUR if t1 is None else t1) * FPS) + 1):
        v = fn(i / FPS)
        if v != last: tl(f'tl.set("{sel}",{{attr:{{{attr}:"{v}"}}}},{max(0, i/FPS-.004):.4f});'); last = v
def gl(x, t, y=0): look(max(-13, min(13, x)), t, max(-16, min(11, y)))
def bl(x, t, y=0): blook(max(-12, min(12, x)), t, max(-8, min(8, y)))
def ml(x, t, y=0): mlook(max(-5, min(5, x)), t, max(-5, min(5, y)))
def ears(r, t, d=.2): tl(f'tl.to("#b-earL",{{rotation:{-r},duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#b-earR",{{rotation:{r},duration:{d},ease:"back.out(2)"}},{f(t+.05)});')
def gears(r, t, d=.35): tl(f'tl.to("#g-ear",{{rotation:{-r},svgOrigin:"-90 -380",duration:{d},ease:"power2.inOut"}},{f(t)}); tl.to("#g-ear2",{{rotation:{r},svgOrigin:"90 -380",duration:{d},ease:"power2.inOut"}},{f(t+.08)});')
def sad(t0, t1):
    for sel, a, b in (("#g-worry", 1, 0), ("#g-brow", 0, 1), ("#g-frown", 1, 0), ("#g-smile", 0, 1)):
        tl(f'tl.to("{sel}",{{opacity:{a},duration:.2}},{f(t0)}); tl.to("{sel}",{{opacity:{b},duration:.25}},{f(t1)});')
def bsad(t0, t1): tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-sad",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-sad",{{opacity:0}},{f(t1)});')
def viewer(t):
    gl(0, t, 4); bl(0, t, 2); tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-7,svgOrigin:"0 -240",duration:.28,yoyo:true,repeat:1,repeatDelay:.4,ease:"power2.inOut",immediateRender:false}},{f(t)});')
def chhappy(t0, t1): tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-happy",{{opacity:1}},{f(t0)}); tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-happy",{{opacity:0}},{f(t1)});')
def squeak(t): tl(f'tl.set("#mo-o",{{opacity:1}},{f(t)}); tl.set("#mo-smile",{{opacity:0}},{f(t)}); tl.set("#mo-o",{{opacity:0}},{f(t+.28)}); tl.set("#mo-smile",{{opacity:1}},{f(t+.28)}); tl.fromTo("#chunj",{{y:0}},{{y:-18,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def chwave(t, n=3): tl(f'tl.to("#mo-armR",{{rotation:-120,svgOrigin:"36 -50",duration:.15}},{f(t)}); tl.to("#mo-armR",{{rotation:-95,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:{2*n-1}}},{f(t+.15)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.2}},{f(t+.15+.28*n)});')

# ---- string-phone cups (world coords). Cup art: origin = base centre, rim at y=-CUPH (upright)
CUPH = 86; CS = .8
GCUP = (738, 1628, -76, CS, CS)       # in Golu's raised RIGHT hand, rim at his cheek (string never crosses his face)
GCUP_DOWN = (884, 1790, -96, CS, CS)  # lying on the quilt (right)
SILLCUP = (992, SILL, 0, CS, CS)
def hatpt(): return MI[0] + 14 * MI[2], MI[1] - 222 * MI[2]
HATW = (hatpt()[0], hatpt()[1] - CUPH * CS, 180, CS, CS)   # upside-down on Mithu's head (base up)
BEAKCUP = (968, 1080, -64, CS, CS)    # held up to Mithu's beak, rim towards him
def arcv(p0, p1, k, h):
    return tuple([lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k) - 4 * k * (1 - k) * h, lerp(p0[2], p1[2], k), p0[3], p0[4]])
def cupM(t):
    if t < T["grab"]: return SILLCUP
    if t < T["grab"] + .3: return arcv(SILLCUP, BEAKCUP, sm((t - T["grab"]) / .3), 40)
    if t < T["flip"]: return BEAKCUP
    if t < T["hat"]: return arcv(BEAKCUP, HATW, sm((t - T["flip"]) / (T["hat"] - T["flip"])), 150)
    if t < T["coff"]: return HATW
    if t < DUR - .12: return arcv(HATW, SILLCUP, sm((t - T["coff"]) / (DUR - .12 - T["coff"])), 120)
    return SILLCUP
def cupG(t):
    if t < T["cupdown"]: return GCUP
    if t < T["cupdown"] + .4: return arcv(GCUP, GCUP_DOWN, sm((t - T["cupdown"]) / .4), 30)
    if t < T["coff"] + .1: return GCUP_DOWN
    if t < DUR - .1: return arcv(GCUP_DOWN, GCUP, sm((t - T["coff"] - .1) / (DUR - .2 - T["coff"])), 30)
    return GCUP
def strd(t):
    a, b = cupG(t), cupM(t)
    x1, y1 = a[0], a[1]; x2, y2 = b[0], b[1]
    if T["cupdown"] <= t < DUR - .1:
        pass
    mx, my = (x1 + x2) / 2, max(y1, y2) + 60
    return f"M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}"
def cup_svg(s=1.0, c1="#7ec8f2", c2="#3d8fd6"):
    return (f'<g transform="scale({s})"><path d="M-30,0 L-40,-{CUPH} L40,-{CUPH} L30,0Z" fill="url(#gCupB)"/>'
            f'<path d="M-35,-44 L35,-44 L33,-30 L-33,-30Z" fill="{c2}" opacity=".85"/><path d="M-38,-70 L38,-70 L37,-60 L-37,-60Z" fill="{c1}"/>'
            f'<ellipse cx="0" cy="-{CUPH}" rx="40" ry="8" fill="#e8f1ff"/><ellipse cx="0" cy="-{CUPH}" rx="32" ry="5" fill="#b9cce8"/>'
            f'<path d="M-26,-12 L-34,-76" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/><ellipse cx="0" cy="0" rx="30" ry="5" fill="#c9d8ee"/></g>')

# ---- drawing paper on Golu's lap board
PAP = (662, 1742)
STROKES = [  # (id, d, colour, width) in paper-local coords (paper 240 x 176, centre 0,0)
    ("s0", "M-114,-8 a22,22 0 1,0 44,0 a22,22 0 1,0 -44,0 M-30,-8 a22,22 0 1,0 44,0 a22,22 0 1,0 -44,0", "#3d6fe0", 6),            # elephant ears
    ("s1", "M-84,2 a34,34 0 1,0 68,0 a34,34 0 1,0 -68,0", "#3d6fe0", 7),                                 # elephant head
    ("s2", "M-60,-4 v2 M-40,-4 v2 M-50,12 q-2,30 14,40", "#3d6fe0", 7),     # eyes + trunk
    ("s3", "M34,-8 a12,12 0 1,0 24,0 a12,12 0 1,0 -24,0 M70,-8 a12,12 0 1,0 24,0 a12,12 0 1,0 -24,0", "#9a78c8", 6),               # mouse ears
    ("s4", "M40,16 a24,24 0 1,0 48,0 a24,24 0 1,0 -48,0", "#9a78c8", 7),                                  # mouse head
    ("s5", "M56,12 v2 M72,12 v2 M60,26 q4,5 8,0", "#9a78c8", 6),             # mouse face
    ("s6", "M8,-46 c-6,-9 -20,-2 -10,10 l10,10 l10,-10 c10,-12 -4,-19 -10,-10z", "#ff3d6e", 6),   # heart
]
CTR = [[(-92, -8, 22), (-8, -8, 22)], [(-50, 2, 34)], [(-50, 30, 6)], [(46, -8, 12), (82, -8, 12)], [(64, 16, 24)], [(64, 20, 8)], [(8, -40, 10)]]
def crtip(t):       # crayon point: circles each shape while its stroke draws
    d0, d1 = T["draw0"], T["draw1"]; per = (d1 - d0) / len(CTR)
    if t < d0: return PAP[0] - 20, PAP[1] - 30
    if t > d1: return PAP[0] + 30, PAP[1] - 50
    k = min(len(CTR) - 1, int((t - d0) / per)); u = (t - d0 - k * per) / per; parts = CTR[k]
    j = min(len(parts) - 1, int(u * len(parts))); v = u * len(parts) - j; cx, cy, r = parts[j]
    a = math.pi + 2 * math.pi * v
    return PAP[0] + cx + r * math.cos(a), PAP[1] + cy + r * math.sin(a)
def crd(t, tip=False, point=False):   # crayon from the trunk tip (approx. world) to the point
    d0 = T["draw0"]; r = -20 if t < d0 else (-14 + 16 * (1 - math.cos(math.pi * (t - d0) / .2)) / 2 if t < T["draw1"] + .05 else 6)
    ra = math.radians(r); lx, ly = 72 * math.cos(ra) - 94 * math.sin(ra), 72 * math.sin(ra) + 94 * math.cos(ra)
    bx, by = GX + lx * GS, GY + (-352 + ly) * GS
    px, py = crtip(t); dx, dy = px - bx, py - by; L = math.hypot(dx, dy) or 1
    if point: return f"M{px - dx/L*6:.1f},{py - dy/L*6:.1f} L{px:.1f},{py:.1f}"
    if tip: return f"M{px - dx/L*20:.1f},{py - dy/L*20:.1f} L{px:.1f},{py:.1f}"
    return f"M{bx:.1f},{by:.1f} L{px - dx/L*20:.1f},{py - dy/L*20:.1f}"
def paper_svg():
    st = "".join(f'<path id="{i}" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i, d, c, w in STROKES)
    return (f'<rect x="-136" y="-100" width="272" height="200" rx="18" fill="#c98a4e"/><rect x="-120" y="-88" width="240" height="176" rx="8" fill="#fffdf4"/>'
            f'<path d="M-120,-60 H120 M-120,-26 H120 M-120,8 H120 M-120,42 H120" stroke="#d7e6f7" stroke-width="2"/>{st}'
            f'<g id="star" opacity="0" transform="translate(88,-56)"><path d="M0,-26 L7,-8 L26,-8 L11,4 L17,23 L0,12 L-17,23 L-11,4 L-26,-8 L-7,-8Z" fill="url(#gStarP)" stroke="#e09400" stroke-width="2"/></g>')
def cdraw_svg():   # Chunmun's drawing of Golu (paper-local, centre 0,0)
    return ('<rect x="-60" y="-48" width="120" height="96" rx="6" fill="#fffdf4" stroke="#e0d6c4" stroke-width="3"/>'
            '<circle cx="-8" cy="-2" r="24" fill="none" stroke="#3d6fe0" stroke-width="5"/><path d="M-32,-12 q-18,-2 -16,14 q3,12 16,6 M16,-12 q18,-2 16,14 q-3,12 -16,6 M-8,10 q0,16 10,20" stroke="#3d6fe0" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<path d="M-18,22 h22" stroke="#ff8a1a" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M40,-30 c-5,-7 -15,-1 -7,7 l7,7 l7,-7 c8,-8 -2,-14 -7,-7z" fill="#ff3d6e"/>')

# ---- Mummy's arm + phone (group slides in from the right; hand grips the phone's lower right)
PH = (548, 980)       # phone centre (final)
def phone_svg(mouse):
    return (f'<rect x="-168" y="-262" width="336" height="524" rx="44" fill="#3a2f5e"/><rect x="-150" y="-236" width="300" height="472" rx="26" fill="url(#gNani)"/>'
            f'<g clip-path="url(#clipScr)">'
            f'<rect x="38" y="-200" width="96" height="110" rx="12" fill="#2f3a7a"/><circle cx="96" cy="-160" r="18" fill="#fff3c4"/><path d="M86,-176 a22,22 0 1,0 24,26 a18,18 0 1,1 -24,-26z" fill="#2f3a7a" opacity=".0"/>'
            f'<rect x="-130" y="-120" width="70" height="90" rx="10" fill="#ffcf8a"/><circle cx="-95" cy="-150" r="34" fill="url(#gHaloN)"/><path d="M-118,-160 h46 l-10,-26 h-26z" fill="#ff9a5c"/>'
            f'<rect x="-150" y="150" width="300" height="90" fill="#e8a46a"/><path d="M-150,150 H150" stroke="#f6c48e" stroke-width="6"/>'
            f'<g transform="translate(-4,206) scale(1.55)"><g id="chunj"><g filter="url(#f3d)">{mouse}</g></g></g>'
            f'<g id="cdraw" opacity="0" transform="translate(-96,64) rotate(-8)">{cdraw_svg()}</g>'
            f'</g><rect x="-36" y="-254" width="72" height="10" rx="5" fill="#1e1838"/>'
            f'<rect x="-150" y="-236" width="300" height="472" rx="26" fill="none" stroke="#fff" stroke-width="3" opacity=".25"/>')
def arm_svg():   # phone-local coords: the hand wraps the lower right corner, arm runs down-right off screen
    return ('<path d="M640,640 C500,520 330,380 176,236" stroke="url(#gArmM)" stroke-width="96" fill="none" stroke-linecap="round"/>'
            '<path d="M620,600 C480,480 330,350 196,214" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".18"/>'
            '<path d="M236,288 L268,318" stroke="#fff3e0" stroke-width="106" stroke-linecap="butt"/><path d="M236,288 L268,318" stroke="#f0dcc0" stroke-width="106" stroke-linecap="butt" stroke-dasharray="4 10" opacity=".5"/>'
            '<ellipse cx="150" cy="226" rx="60" ry="54" fill="url(#gHandM)"/><path d="M112,188 q-16,26 0,58 M134,180 q-16,30 0,64" stroke="#7c93cf" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<ellipse cx="112" cy="206" rx="22" ry="30" fill="url(#gHandM)" transform="rotate(-30 112 206)"/><ellipse cx="106" cy="198" rx="8" ry="11" fill="#fff" opacity=".35"/>')

# ---- bedroom set
def bedroom():
    stars = "".join(f'<g transform="translate({x},{y}) scale({s})"><path id="tw{k}" d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="#fff6c8"/></g>' for k, (x, y, s) in enumerate(((760, 880, 1), (930, 860, .8), (980, 960, .6), (700, 990, .7), (880, 1040, .55))))
    dots = "".join(f'<circle cx="{(k*137)%1080}" cy="{560+(k*211)%560}" r="{4+(k%3)*2}" fill="#5c62a8" opacity=".5"/>' for k in range(26))
    quilt_dots = "".join(f'<circle cx="{110+(k*97)%860}" cy="{1790+(k*53)%120}" r="14" fill="#f7b267" opacity=".9"/>' for k in range(22))
    return (f'<rect y="-100" width="1080" height="2120" fill="url(#gWall)"/>{dots}'
            f'<circle cx="150" cy="1360" r="520" fill="url(#gLampGlow)" id="lampglow"/>'
            # window
            f'<circle cx="842" cy="972" r="178" fill="#e9d2a8"/><circle cx="842" cy="972" r="158" fill="url(#gNight)"/>'
            f'<g clip-path="url(#clipWin)">{stars}<g transform="translate(900,920)"><circle r="46" fill="#fff3c4"/><circle cx="-14" cy="-6" r="5" fill="#c9b27a"/><circle cx="12" cy="-6" r="5" fill="#c9b27a"/><path d="M-12,12 q12,10 24,0" stroke="#c9b27a" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
            f'<path d="M842,814 V1130 M684,972 H1000" stroke="#e9d2a8" stroke-width="12"/></g>'
            f'<path d="M640,{SILL} H1044" stroke="#c98a4e" stroke-width="30" stroke-linecap="round"/><path d="M650,{SILL-10} H1034" stroke="#f0c48c" stroke-width="7" stroke-linecap="round"/>'
            # framed drawing of Golu + Chunmun on the wall
            f'<g transform="translate(250,980) rotate(-4)"><rect x="-128" y="-100" width="256" height="200" rx="14" fill="#f0a04a"/><rect x="-112" y="-84" width="224" height="168" rx="6" fill="#fffdf4"/>'
            f'<circle cx="-34" cy="0" r="40" fill="#a6c0f7"/><circle cx="-76" cy="-10" r="24" fill="#a6c0f7"/><circle cx="8" cy="-10" r="24" fill="#a6c0f7"/><path d="M-34,10 q0,26 16,30" stroke="#7d9be6" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="-46" cy="-8" r="5" fill="#333"/><circle cx="-22" cy="-8" r="5" fill="#333"/><path d="M-56,26 h30" stroke="#ff8a1a" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="56" cy="20" r="26" fill="#c3b4e0"/><circle cx="38" cy="-6" r="13" fill="#c3b4e0"/><circle cx="74" cy="-6" r="13" fill="#c3b4e0"/><circle cx="49" cy="16" r="3.5" fill="#333"/><circle cx="63" cy="16" r="3.5" fill="#333"/><circle cx="56" cy="26" r="4" fill="#ff8aa0"/>'
            f'<path d="M8,-58 c-5,-7 -15,-1 -7,7 l7,7 l7,-7 c8,-8 -2,-14 -7,-7z" fill="#ff3d6e"/><circle cx="0" cy="-92" r="8" fill="#e0282e"/></g>'
            # lamp + bedside table (far left)
            f'<rect x="10" y="1520" width="170" height="26" rx="10" fill="#b87442"/><rect x="24" y="1546" width="142" height="260" rx="12" fill="url(#gWood)"/>'
            f'<rect x="84" y="1420" width="22" height="100" rx="8" fill="#e6cfa4"/><path d="M40,1430 L150,1430 L128,1340 L62,1340Z" fill="url(#gShade)"/><ellipse cx="95" cy="1520" rx="50" ry="10" fill="#e6cfa4"/>'
            # headboard
            f'<path d="M150,1760 V1500 Q150,1400 260,1396 L860,1396 Q970,1400 970,1500 V1760Z" fill="url(#gHeadB)"/><path d="M190,1500 Q196,1440 266,1436 L854,1436 Q924,1440 930,1500" stroke="#f3c890" stroke-width="10" fill="none" opacity=".6"/>'
            f'<rect x="0" y="1830" width="1080" height="200" fill="#7a5236"/>')
def quilt():
    qd = "".join(f'<circle cx="{120+(k*97)%850}" cy="{1800+(k*53)%110}" r="13" fill="#f7b267" opacity=".9"/>' for k in range(20))
    return (f'<path d="M100,1920 L120,{QT+40} Q300,{QT-6} 560,{QT} Q800,{QT-6} 990,{QT+30} L1010,1920Z" fill="url(#gQuilt)"/>{qd}'
            f'<path d="M126,{QT+40} Q300,{QT+4} 560,{QT+10} Q800,{QT+4} 984,{QT+34}" stroke="#ffd0b8" stroke-width="10" fill="none" opacity=".8"/>'
            f'<ellipse cx="215" cy="{BU[1]+6}" rx="104" ry="40" fill="url(#gPillow)"/><ellipse cx="200" cy="{BU[1]-8}" rx="60" ry="12" fill="#fff" opacity=".6"/>')

#=== CARDS
HEART = '<svg viewBox="0 0 60 60"><path d="M30,52 L8,30 C-2,18 8,2 22,8 C26,10 28,13 30,16 C32,13 34,10 38,8 C52,2 62,18 52,30Z" fill="#ff3d6e"/></svg>'
PENCIL = '<svg viewBox="0 0 60 60"><path d="M10,50 L14,36 L42,8 L52,18 L24,46Z" fill="#ffb020"/><path d="M42,8 L52,18 L56,14 Q58,10 54,6 L50,4 Q46,2 44,6Z" fill="#ff6b9a"/><path d="M10,50 L14,36 L24,46Z" fill="#f3d6a8"/><path d="M10,50 L12,43 L17,48Z" fill="#333"/></svg>'
PHONE = '<svg viewBox="0 0 60 60"><rect x="16" y="4" width="28" height="52" rx="7" fill="#3a2f5e"/><rect x="20" y="10" width="20" height="36" rx="3" fill="#ffd27a"/><circle cx="30" cy="50" r="2.5" fill="#ffd27a"/></svg>'
MOON = '<svg viewBox="0 0 60 60"><path d="M40,8 A24,24 0 1,0 52,40 A20,20 0 1,1 40,8Z" fill="#ffd23f"/></svg>'
WORDS = [("wHello", "हैलो? चुनमुन?", "Hello? Chunmun?", "#6a1fc2"), ("wMiss", HEART + "याद आती है", "I miss you", "#d81b45"),
         ("wNight", MOON + "रात में बाहर नहीं!", "Not outside at night!", "#3949ab"), ("wMake", PENCIL + "कुछ बनाओ", "Make something", "#e65100"),
         ("wTalk", PHONE + "बात करो", "Talk", "#16853a"), ("wOk", "याद आना ठीक है!", "It's okay to miss!", "#d81b45"),
         ("wMoral", "याद आए?<br>कुछ बनाओ, बात करो!", "Miss someone? Make something, talk!", "#6a1fc2"), ("wWho", "तुम्हें किसकी याद आती है?", "Who do you miss?", "#1565c0"),
         ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2")]
REC = [("r0", HEART, "याद आती है", "I miss you", "#d81b45"), ("r1", PENCIL, "कुछ बनाओ", "Make", "#e65100"), ("r2", PHONE, "बात करो", "Talk", "#16853a")]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #12 · Golu\'s Stories</div>'
    for i, hi, en, c in WORDS: w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div id="nums">' + "".join(f'<div class="num" id="{i}"><div class="ic">{ic}</div><div class="nh" style="color:{c}">{h}</div><div class="ne">{e}</div></div>' for i, ic, h, e, c in REC) + '</div>'
    w += '<div class="thud" id="ring">ट्रिन-ट्रिन! <span>RING!</span></div>'
    return w

#=== TIMELINE
def build():
    C = CUE
    tl('gsap.set(".word,.num,.thud",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set("#g-worry,#g-frown",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:6}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#g-armR",{rotation:-122,svgOrigin:"128 -226"}); tl.set("#g-armR",{rotation:-122,svgOrigin:"128 -226"},0);')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.97,scaleX:1.014,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#lampglow",{{opacity:.9,duration:.7,yoyo:true,repeat:{int(DUR/.7)-1},ease:"sine.inOut"}},0);')
    for k in range(5): tl(f'tl.to("#tw{k}",{{scale:.45,transformOrigin:"50% 50%",duration:{.6+.17*k:.2f},yoyo:true,repeat:{int(DUR/(.6+.17*k))-1},ease:"sine.inOut"}},{.2*k:.2f});')
    for k in range(int(DUR / 3.4)):
        t = 6.5 + k * 3.4
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#b-earR",{{rotation:0}},{{rotation:10,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{t:.2f});')
    # computed motion
    frames("#cupM", lambda t: mat(cupM(t)))
    frames("#cupG", lambda t: mat(cupG(t)))
    frames("#str", strd, attr="d")
    for i_, kw in (("#cr1", {}), ("#cr2", {"tip": True}), ("#cr3", {"tip": True, "point": True})): frames(i_, lambda t, kw=kw: crd(t, **kw), T["paper"] - .1, T["draw1"] + .5, attr="d")
    # ===== HOOK: Hello?
    tl('gsap.set("#wHello",{opacity:1,scale:1}); tl.set("#wHello",{opacity:1,scale:1},0); gsap.set("#gwrap .pup",{x:10,y:-12}); tl.set("#gwrap .pup",{x:10,y:-12},0);')
    gl(-13, C["g1"] + .9, -14); trunk(20, C["g1"] + .2, .3); trunk(6, C["m1"] + .3, .3)
    tl(f'tl.fromTo("#cupG .cupi",{{scaleY:1}},{{scaleY:1.08,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:5,immediateRender:false}},{f(C["g1"]+.1)});')
    ml(-5, C["g1"], 3); bl(10, C["g1"], -4)
    mtalk("m1"); m_wing(C["m1"], 3); ml(-3, T["grab"], 2)
    # loud echo -> Golu's ears flap, eyes squeeze
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,svgOrigin:"-90 -380",duration:.1,yoyo:true,repeat:5,immediateRender:false}},{f(C["m1"]+.15)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,svgOrigin:"90 -380",duration:.1,yoyo:true,repeat:5,immediateRender:false}},{f(C["m1"]+.2)});')
    happy(C["m1"] + .2, C["m1"] + .9)
    h = T["hat"]; tl(f'tl.set("#m-hat",{{opacity:1}},{f(h)}); tl.set("#cupM",{{opacity:0}},{f(h)});'); sparkle_at(0, h)
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h)});'); ml(0, h, -5)
    bhappy(h, h + .9); b_hop(h + .05, 24); word_out("wHello", h - .1)
    # ===== Chunmun is at Nani's
    b = C["b1"]; barm("L", 110, b + .1, .2); barm("L", 0, END("b1") + .1, .3, "power2.inOut"); bl(-6, b, -8); gl(-13, b + .3, -12)
    garm("R", 0, T["cupdown"], .35, "power2.inOut"); tl(f'tl.to("#str",{{opacity:0,duration:.25}},{f(T["cupdown"])});')
    # ===== sad: I miss you
    g = C["g2"]; sad(g - .1, C["b3"] + .4); gears(14, g - .05, .5); gl(0, g, 9); bl(10, g, 4); ml(-4, g, 4)
    tl(f'tl.to("#g-head",{{rotation:-6,svgOrigin:"0 -240",duration:.6,ease:"power2.inOut"}},{f(g)}); tl.to("#g-head",{{rotation:0,svgOrigin:"0 -240",duration:.4}},{f(C["b3"])});')
    cam(g + .1, 1.1, 560, 1560, 1.6)
    card("wMiss", g + .15, END("m2") + .15); bsad(g + .3, C["b2"] - .1)
    tl(f'tl.fromTo("#wMiss svg",{{scale:1}},{{scale:1.18,transformOrigin:"50% 50%",duration:.25,yoyo:true,repeat:5,immediateRender:false}},{f(C["k1"])});')
    mtalk("m2"); tl(f'tl.to("#m-wing",{{rotation:18,svgOrigin:"-24 -140",duration:.3}},{f(C["m2"])}); tl.to("#m-wing",{{rotation:0,svgOrigin:"-24 -140",duration:.3}},{f(END("m2"))});')
    # ===== Bunny zooms (only to the bed edge) -> stop
    cam(C["b2"] - .1, 1.0, 540, 960, .5)
    z = T["zoom"]; ears(18, C["b2"], .15); bl(-12, C["b2"], 0)
    tl(f'tl.to("#rbunny",{{x:-104,duration:.22,ease:"power3.in"}},{f(z)}); tl.set("#speed",{{opacity:1}},{f(z+.1)}); tl.set("#speed",{{opacity:0}},{f(z+.6)});')
    gl(13, C["g3"] + .2, -16); gl(-13, C["g3"] + 1.0, -4); trunk(-28, C["g3"], .22); garm("R", -110, C["g3"] + .05, .2); garm("R", 0, C["b3"] + .1, .3, "power2.inOut"); trunk(6, C["b3"], .3)
    card("wNight", C["g3"] + .35, C["b3"] + .3)
    s = T["skid"]; tl(f'tl.to("#rbunny",{{x:0,duration:.45,ease:"back.out(1.6)"}},{f(s)});'); ears(-16, s + .1, .3); ears(0, C["b3"] + .6, .35); bl(10, s, 0)
    b = C["b3"]; barm("R", -60, b, .2); barm("R", 0, END("b3") + .2, .3); gears(4, b + .2, .4)
    # ===== Make something
    g = C["g4"]; gears(-6, g, .2); gears(0, g + .5, .3); happy(g + .1, g + .8); g_hop(g + .05, 18); trunk(-20, g, .2)
    tl(f'tl.fromTo("#paper",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(1.6)",immediateRender:false}},{f(T["paper"])}); tl.set("#crayon",{{opacity:1}},{f(T["paper"])});')
    card("wMake", g + .3, C["b4"] - .05); gl(8, T["paper"], 11); bl(12, T["paper"], 8)
    d0, d1 = T["draw0"], T["draw1"]; n = len(STROKES); per = (d1 - d0) / n
    for k, (i, *_x) in enumerate(STROKES):
        tl(f'tl.to("#{i}",{{attr:{{"stroke-dashoffset":0}},duration:{per*.9:.3f},ease:"none"}},{f(d0+k*per)});')
    nw = int((d1 - d0) / .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-14}},{{rotation:2,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:{2*(nw//2)-1},ease:"sine.inOut",immediateRender:false}},{f(d0)}); tl.to("#g-trunk",{{rotation:6,svgOrigin:"0 -352",duration:.3}},{f(d1+.05)});')
    bhappy(C["k2"], C["b4"]); ml(-2, d0, 5)
    tl(f'tl.to("#crayon",{{opacity:0,duration:.2}},{f(d1+.3)});')
    # Bunny: my turn? -> nod -> star
    b = C["b4"]; barm("R", -112, b, .18); bl(12, b, -4); gl(-13, b + .2, -6)
    g_nod(T["nod"]); g_nod(T["nod"] + .4); barm("R", 0, C["b5"] - .2, .25)
    st = T["star"]
    tl(f'tl.set("#starfly",{{opacity:1}},{f(st-.45)});'); fly("#starfly", st - .45, (BU[0] + 40, BU[1] - 120), (PAP[0] + 88, PAP[1] - 56), -40, 0, .6, 1.0, .45)
    tl(f'tl.set("#star",{{opacity:1}},{f(st)});'); sparkle_at(1, st); bunny_cheer(st, .7); bhappy(st, END("b5") + .2); happy(st + .1, END("b5"))
    # ===== RING: Mummy's arm brings the phone
    r = T["ring"]
    tl(f'tl.fromTo("#ring",{{opacity:0,scale:.3,rotation:-6}},{{opacity:1,scale:1,rotation:-6,duration:.18,ease:"back.out(2.5)",immediateRender:false}},{f(r)}); tl.to("#ring",{{opacity:0,duration:.2}},{f(r+1.1)});')
    tl(f'tl.fromTo("#marm",{{x:700,y:600}},{{x:0,y:0,duration:.7,ease:"power3.out",immediateRender:false}},{f(T["arm"])});')
    tl(f'tl.fromTo("#phonei",{{rotation:0}},{{rotation:4,svgOrigin:"0 0",duration:.06,yoyo:true,repeat:7,immediateRender:false}},{f(T["arm"]+.6)});')
    gl(13, r, -16); bl(12, r, -6); ml(-5, r, 0); ears(14, r, .15); ears(0, r + .8, .3); g_hop(r + .1, 20)
    tl(f'tl.fromTo("#chunsc",{{opacity:0}},{{opacity:1,duration:.3,immediateRender:false}},{f(T["call"])});')
    card("wTalk", C["g5"] + .5, C["g6"] - .05); happy(C["g5"] + .2, C["g5"] + 1.0)
    chwave(T["call"] + .1, 4); squeak(T["call"] + .3); chhappy(T["call"] + .2, T["call"] + 1.6)
    bhappy(C["k3"], END("k3")); bunny_cheer(C["k3"], .8)
    # Golu shows his drawing
    g = C["g6"]; tl(f'tl.to("#paper",{{y:-34,rotation:-8,svgOrigin:"{PAP[0]} {PAP[1]}",duration:.35,ease:"back.out(1.6)"}},{f(T["lift"])}); tl.to("#paper",{{y:0,rotation:0,svgOrigin:"{PAP[0]} {PAP[1]}",duration:.4}},{f(END("g6")+.3)});')
    trunk(-26, g, .25); trunk(6, END("g6") + .2, .3); gl(10, g, -16)
    # Chunmun's drawing: he misses Golu too
    c = T["cdraw"]; tl(f'tl.fromTo("#cdraw",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.3,ease:"back.out(1.8)",immediateRender:false}},{f(c)});'); squeak(c + .1); chhappy(c + .2, END("b6") + .4)
    tl(f'tl.fromTo("#cdraw",{{scale:1}},{{scale:1.12,svgOrigin:"-96 64",duration:.2,yoyo:true,repeat:3,immediateRender:false}},{f(c+.35)});')
    b = C["b6"]; barm("L", 100, b, .2); barm("L", 0, END("b6") + .1, .3); bl(12, b, -6); happy(b + .5, END("g6b")); g_hop(b + .6, 16)
    g = C["g6b"]; card("wOk", g + .05, C["g7"] - .05); g_nod(g + .5); squeak(g + .9); tl(f'tl.fromTo("#chunj",{{y:0}},{{y:10,duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(g+1.2)});')
    # bye: Chunmun waves, phone leaves with Mummy's hand
    by = T["bye"]; chwave(by - .1, 3); tl(f'tl.to("#marm",{{x:700,y:600,duration:.9,ease:"power2.in"}},{f(T["armout"])});')
    card("wMoral", C["g7"] + .1, C["k4"] - .02); garm("R", -100, by, .2); tl(f'tl.to("#g-armR",{{rotation:-80,svgOrigin:"128 -226",duration:.14,yoyo:true,repeat:3}},{f(by+.22)});'); garm("R", 0, by + .9, .3)
    gl(13, by, -10); gl(0, T["armout"] + .6, 6); happy(T["armout"] + .5, END("g7"))
    # ===== recap pills
    for j, (i, *_x) in enumerate(REC):
        t = T["rec"][j]; tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.2)",immediateRender:false}},{f(t-.04)}); tl.to("#{i}",{{opacity:0,scale:.6,duration:.16}},{f(C["g8"]-.14)});')
        g_hop(t, 14); b_hop(t + .06, 22)
    bunny_cheer(C["k4"], 2.2); happy(T["rec"][2], END("k4")); gl(0, C["k4"], -6)
    # ===== viewer question + bye + loop
    g = C["g8"]; card("wWho", g, C["g9"] - .02); viewer(g + .3); viewer(T["p3"] + .1); ml(-5, g, 0)
    for j in (.12, .56): tl(f'tl.fromTo("#wWho .card",{{scale:1}},{{scale:1.04,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["p3"]+j)});')
    y = C["g9"]; card("wBye", y, DUR - .42); happy(y + .1, y + 1.0); garm("L", 112, y + .05, .2); tl(f'tl.to("#g-armL",{{rotation:88,svgOrigin:"-128 -226",duration:.14,yoyo:true,repeat:5}},{f(y+.27)});'); garm("L", 0, y + 1.15, .25, "power2.inOut")
    barm("L", 110, y + .1, .2); barm("L", 0, y + 1.0, .3); m_wing(y + .1, 4)
    co = T["coff"]; tl(f'tl.to("#m-all",{{rotation:-20,svgOrigin:"0 0",duration:.16}},{f(co-.14)}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.3,ease:"back.out(2)"}},{f(co+.2)}); tl.set("#m-hat",{{opacity:0}},{f(co)}); tl.set("#cupM",{{opacity:1}},{f(co)});')
    garm("R", -122, co + .1, .4, "power2.inOut"); tl(f'tl.to("#paper",{{y:90,opacity:0,duration:.35,ease:"power2.in"}},{f(co-.5)});'); tl(f'tl.to("#str",{{opacity:1,duration:.2}},{f(co+.2)});')
    gl(10, DUR - .4, -12); bl(10, DUR - .4, -4); ml(-5, DUR - .4, 3); trunk(20, DUR - .35, .3)
    tl(f'tl.fromTo("#wHello",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.26,ease:"back.out(1.4)",immediateRender:false}},{f(DUR-.3)});')
    t = 3.4
    while t < DUR - 1:
        for s_, dd in (("#gwrap .pup", 0), (".mpup", 1.9), (".bpup", 1.3)):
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
DEFS44 = "".join([lg("gWall", [(0, "#2e3270"), (.5, "#3b3f7a"), (1, "#4a4f8c")]), lg("gNight", [(0, "#232a66"), (1, "#5a4e9c")]),
    rg("gLampGlow", [(0, "#ffc46b88"), (.45, "#ffb04a33"), (1, "#ffb04a00")], "50%", "50%", "50%"), lg("gShade", [(0, "#ffe3a0"), (1, "#ffb84a")]),
    lg("gHeadB", [(0, "#c98a56"), (1, "#9a643a")]), lg("gQuilt", [(0, "#f08070"), (1, "#d9584a")]), rg("gPillow", [(0, "#ffffff"), (.7, "#eef0ff"), (1, "#c8cdf0")], "40%", "30%", "75%"),
    lg("gCupB", [(0, "#ffffff"), (1, "#e2ebf8")], 1, 0), lg("gArmM", [(0, "#a9b8f2"), (1, "#7d8fd8")]), rg("gHandM", [(0, "#c3d2fb"), (.6, "#99aeea"), (1, "#7088d0")], "40%", "30%", "75%"),
    lg("gNani", [(0, "#ffe6b8"), (1, "#ffc890")]), rg("gHaloN", [(0, "#fff3c4"), (1, "#fff3c400")], "50%", "50%", "50%")])
def html():
    build()
    P22 = __import__("props22"); mouse = P22.mouse()
    hat = f'<g id="m-hat" opacity="0"><g transform="translate(14,{-222-CUPH*CS/MI[2]:.1f}) rotate(180)">{cup_svg(CS / MI[2])}</g></g>'
    mi = MITHU.replace('<g id="m-beak">', hat + '<g id="m-beak">', 1)
    # crayon in Golu's trunk tip (hidden until the paper comes)
    golu = GOLU.replace('<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>', '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>', 1)
    speed = '<g id="speed" opacity="0">' + "".join(f'<path d="M{BU[0]-10},{y} h{90-abs(y-BU[1]+60)//3}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for y in (BU[1] - 120, BU[1] - 80, BU[1] - 40)) + '</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{P22.DEFS}{DEFS44}<clipPath id="clipWin"><circle cx="842" cy="972" r="158"/></clipPath><clipPath id="clipScr"><rect x="-150" y="-236" width="300" height="472" rx="26"/></clipPath></defs>
{bedroom()}
<g transform="translate({MI[0]},{MI[1]}) scale({MI[2]})"><g filter="url(#f3d)">{mi}</g></g>
<g id="cupM" transform="{mat(SILLCUP)}"><g filter="url(#f3d)">{cup_svg()}</g></g>
<ellipse cx="{GX}" cy="{QT+8}" rx="170" ry="24" fill="#3a1f30" opacity=".2"/>
<g transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{golu}</g></g></g>
{quilt()}
<path id="str" d="{strd(0)}" stroke="#f4ead8" stroke-width="4" fill="none" stroke-linecap="round"/>
<g id="cupG" transform="{mat(GCUP)}"><g class="cupi"><g filter="url(#f3d)">{cup_svg(1.0, "#ffb3c8", "#ff6f9f")}</g></g></g>
<g id="paper" opacity="0"><g transform="translate({PAP[0]},{PAP[1]}) rotate(-3)">{paper_svg()}</g></g>
<g id="crayon" opacity="0"><path id="cr1" d="{crd(0)}" stroke="#ff4d6d" stroke-width="20" stroke-linecap="round" fill="none"/><path id="cr2" d="{crd(0, True)}" stroke="#f3d6a8" stroke-width="20" stroke-linecap="round" fill="none"/><path id="cr3" d="{crd(0, True, True)}" stroke="#c2185b" stroke-width="12" stroke-linecap="round" fill="none"/></g>
<g transform="translate({BU[0]},{BU[1]}) scale({BU[2]})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>
{speed}
<g id="starfly" opacity="0" transform="translate(0,0)"><path d="M0,-26 L7,-8 L26,-8 L11,4 L17,23 L0,12 L-17,23 L-11,4 L-26,-8 L-7,-8Z" fill="url(#gStarP)" stroke="#e09400" stroke-width="2"/></g>
<g id="marm" transform="translate(700,600)"><g transform="translate({PH[0]},{PH[1]})"><g id="phonei"><g id="chunsc">{phone_svg(mouse)}</g></g></g><g transform="translate({PH[0]},{PH[1]})">{arm_svg()}</g></g>
{sparkle("sp0", hatpt()[0], hatpt()[1]-60, 1.1)}{sparkle("sp1", PAP[0]+88, PAP[1]-56, 1.2)}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#3b3f7a}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam,#punch,#world,#ovl{position:absolute;inset:0}
#world{overflow:visible}
.word{position:absolute;left:24px;width:840px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.94);border-radius:48px;padding:8px 34px 12px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.18)}
.word .en{font-size:60px;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 6px 0 rgba(20,20,60,.18)}
#wMiss .hi,#wMake .hi,#wTalk .hi{font-size:124px}#wMiss .en,#wMake .en,#wTalk .en{font-size:72px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.word svg{height:96px;width:96px;vertical-align:-10px;margin-right:14px}.num .ic svg{height:110px;width:110px;display:block;margin:10px auto 0}
.thud span{font-size:70px;color:#1565c0}.thud{position:absolute;left:300px;top:640px;width:640px;white-space:nowrap;text-align:center;font-size:96px;line-height:1.1;font-weight:800;color:#e0282e;-webkit-text-stroke:16px #fff;paint-order:stroke fill}
#nums{position:absolute;top:384px;left:20px;width:1040px;display:flex;justify-content:center;gap:16px}
.num{width:330px;background:rgba(255,246,232,.95);border-radius:40px;text-align:center;padding:0 4px 10px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.num .nh{font-size:66px;line-height:1.2;font-weight:800;white-space:nowrap}.num .ne{font-size:58px;line-height:1.05;font-weight:800;color:#1565c0}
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
