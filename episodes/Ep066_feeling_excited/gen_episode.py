"""Golu & Dost Ep 66 — गोलू की कहानियाँ #17: उत्साहित होना ठीक है / It's Okay to Feel Excited (New Year's Eve night, Golu's bedroom).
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
BU = (214, 1712, .58)                 # Bunny on her pillow (left)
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

def arcv(p0, p1, k, h):
    return tuple([lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k) - 4 * k * (1 - k) * h, lerp(p0[2], p1[2], k), p0[3], p0[4]])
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



# ===================== Ep66 — उत्साहित होना ठीक है / It's Okay to Feel Excited (New Year's Eve night, Golu's bedroom) =====================
SAFE_BUNNY = BUNNY.replace('<g id="b-happy"', '<g id="b-sleep" opacity="0"><path d="M-62,-252 q24,18 48,0 M14,-252 q24,18 48,0" stroke="#3a2a55" stroke-width="9" fill="none" stroke-linecap="round"/></g><g id="b-happy"', 1)
assert SAFE_BUNNY != BUNNY
BUNNY = SAFE_BUNNY
GSLEEP = ('<g id="g-sleep" opacity="0"><path d="M-104,-398 q36,30 72,0" stroke="#3a2a55" stroke-width="12" fill="none" stroke-linecap="round"/>'
          '<path d="M32,-398 q36,30 72,0" stroke="#3a2a55" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
assert '<g id="g-happy"' in GOLU
GOLU = GOLU.replace('<g id="g-happy"', GSLEEP + '<g id="g-happy"', 1)

def tipw(r):   # Golu's trunk tip in world coords for trunk rotation r (deg)
    ra = math.radians(r); lx, ly = 70 * math.cos(ra) - 84 * math.sin(ra), 70 * math.sin(ra) + 84 * math.cos(ra)
    return GX + lx * GS, GY + (-352 + ly) * GS

# ---- 2027 paper bunting across the headboard; pennant P5 (pink star) = Mithu's hat #59
PCOL = [("#ff6f9f", "2"), ("#ffc93c", "0"), ("#4fb3ff", "2"), ("#4fd65a", "7"), ("#c77dff", "★"), ("#ff6f9f", "★")]
PX = [232, 318, 740, 822, 905]
def bunt_y(x): return 1452 + 40 * (1 - ((x - 560) / 400) ** 2)
def pennant_svg(col, label, s=1.0):   # origin = top centre (on the string), points DOWN
    txt = (f'<path d="M0,22 l6,12 13,2 -10,9 3,13 -12,-7 -12,7 3,-13 -10,-9 13,-2Z" fill="#fff"/>' if label == "★" else
           f'<text x="0" y="48" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="40" fill="#2a1f50">{label}</text>')
    return (f'<g transform="scale({s})"><path d="M-34,0 L34,0 L0,78Z" fill="{col}" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-28,6 L28,6" stroke="#ffe08a" stroke-width="5"/>{txt}</g>')
def bunting_svg():
    s = f'<path d="M160,{bunt_y(160):.0f} Q560,{bunt_y(560)+40:.0f} 925,{bunt_y(925):.0f}" stroke="#f4ead8" stroke-width="4" fill="none"/>'
    for k, x in enumerate(PX[:4]):
        c, l = PCOL[k]; s += f'<g transform="translate({x},{bunt_y(x):.0f}) rotate({(-6, 4, -4, 6)[k]})"><g class="pn" id="pn{k}">{pennant_svg(c, l)}</g></g>'
    return s
P5 = (PX[4], bunt_y(PX[4]), 8, 1.0, 1.0)
def hatpt(): return MI[0] + 14 * MI[2], MI[1] - 226 * MI[2]
HATW = (hatpt()[0], hatpt()[1], 186, .95, .95)     # upside down = a little flag cone on his crown
MIDR = (990, 1110, 100, .8, .8)
MIDH = (1000, 860, 100, .8, .8)                     # arc passes RIGHT of and ABOVE Mithu's head, comes down onto the crown
def pv(t):
    p0, h, b = T["pop"], T["hat"], T["mbow"]
    if t < p0: return P5
    if t < p0 + .5: return arcv(P5, MIDH, sm((t - p0) / .5), 30)
    if t < h: return arcv(MIDH, HATW, sm((t - p0 - .5) / (h - p0 - .5)), 20)
    if t < b: return HATW
    if t < b + .45: return arcv(HATW, MIDR, sm((t - b) / .45), 10)
    if t < b + 1.0: return arcv(MIDR, P5, sm((t - b - .45) / .55), 10)
    return P5

# ---- lamp switch on the bedside table + breath puffs
SW = (142, 1598)
def switch_svg(): return f'<g transform="translate({SW[0]},{SW[1]})"><rect x="-22" y="-18" width="44" height="36" rx="10" fill="#fff4dc"/><circle id="swb" r="10" fill="#ff6f9f"/></g>'
def puffs_svg():
    x0, y0 = tipw(10)
    return "".join(f'<g transform="translate({x0+16:.0f},{y0:.0f})"><g id="pf{k}" opacity="0"><circle r="{18-3*k}" fill="#ffffff" opacity=".85"/><circle cx="12" cy="-6" r="{12-2*k}" fill="#ffffff" opacity=".8"/></g></g>' for k in range(3))

#=== CARDS
FLOWER = ('<svg viewBox="0 0 60 60">' + "".join(f'<circle cx="{30+14*math.cos(math.radians(a)):.1f}" cy="{30+14*math.sin(math.radians(a)):.1f}" r="11" fill="#ff8fb8"/>' for a in range(0, 360, 72)) +
          '<circle cx="30" cy="30" r="9" fill="#ffd23f"/></svg>')
WORDS = [("wWhen", "नया साल कब आएगा?", "When is New Year?", "#d81b45"), ("wBed", "सोने का समय", "Bedtime", "#3949ab"),
         ("wBoing", "बोइंग! बोइंग!", "Boing! Boing!", "#e65100"), ("wExc", "उत्साहित", "Excited", "#d81b45"),
         ("wOk", "उत्साहित होना ठीक है!", "It's okay to feel excited!", "#16853a"), ("wHow", "नींद कैसे आएगी?", "How will I sleep?", "#3949ab"),
         ("wDeep", "गहरी साँस", "Deep breath", "#1565c0"), ("wTry", "तुम भी करो!", "You try!", "#6a1fc2"),
         ("wIn", FLOWER + "फूल सूँघो… सूँ…", "Smell the flower…", "#c2185b"), ("wOut", "फूँ… फूँ…", "Blow slowly…", "#1565c0"),
         ("wBetter", "अब अच्छा लगा!", "I feel better!", "#16853a"), ("wTurn", "मेरी बारी?", "My turn?", "#6a1fc2"),
         ("wYes", "हाँ! धीरे से!", "Yes! Gently!", "#16853a"), ("wMorn", "सुबह उठेंगे — नया साल!", "When we wake up — New Year!", "#d81b45"),
         ("wNight", "शुभ रात्रि!", "Good night!", "#3949ab")]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #17 · Golu\'s Stories</div>'
    for i, hi, en, c in WORDS: w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div class="zz" id="zz"><span id="z1">Z</span><span id="z2">z</span><span id="z3">z</span></div>'
    w += f'<div id="breath"><div id="bring"></div><div id="bflower">{FLOWER}</div></div>'
    return w

#=== TIMELINE
def gsleep(t0, t1=None):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-sleep",{{opacity:1}},{f(t0)});')
    if t1: tl(f'tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-sleep",{{opacity:0}},{f(t1)});')
def bhop(t, h=110, d=.22):
    tl(f'tl.fromTo("#bhop",{{y:0}},{{y:{-h},duration:{d},ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#bhop",{{y:0,duration:{d},ease:"power2.in"}},{f(t+d)});')
    tl(f'tl.fromTo("#bsq",{{scaleY:1,scaleX:1}},{{scaleY:.86,scaleX:1.08,svgOrigin:"0 0",duration:.07,yoyo:true,repeat:1,immediateRender:false}},{f(t+2*d)});')
    tl(f'tl.to("#b-earL",{{rotation:18,duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#b-earR",{{rotation:-14,duration:{d},ease:"power2.out"}},{f(t+.05)});')
    tl(f'tl.to("#b-earL",{{rotation:-10,duration:{d},ease:"power2.in"}},{f(t+d)}); tl.to("#b-earR",{{rotation:12,duration:{d},ease:"power2.in"}},{f(t+d+.05)}); tl.to("#b-earL,#b-earR",{{rotation:0,duration:.25}},{f(t+2*d+.1)});')
def breathe(sel, t, d_in, d_out, s=1.06, o="0 0"):
    tl(f'tl.to("{sel}",{{scale:{s},svgOrigin:"{o}",duration:{d_in},ease:"sine.inOut"}},{f(t)}); tl.to("{sel}",{{scale:1,svgOrigin:"{o}",duration:{d_out},ease:"sine.inOut"}},{f(t+d_in+.15)});')
def lights_set(halo, t=None, d=.4):
    if t is None: tl(f'gsap.set("#lights .bon",{{opacity:1}}); gsap.set("#lights .halo",{{opacity:{halo}}});'); return
    tl(f'tl.to("#lights .halo",{{opacity:{halo},duration:{d}}},{f(t)});')
def build():
    C = CUE
    tl('gsap.set(".word,.thud",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set("#g-worry,#g-frown",{opacity:0}); gsap.set("#breath",{opacity:0,scale:.6}); gsap.set("#zz",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:6}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    lights_set(.5)
    nb = int(DUR / BEAT)
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#lampglow",{{opacity:.85,duration:.7,yoyo:true,repeat:{int(DUR/.7)-1},ease:"sine.inOut"}},0);')
    for k in range(5): tl(f'tl.to("#tw{k}",{{scale:.45,transformOrigin:"50% 50%",duration:{.6+.17*k:.2f},yoyo:true,repeat:{int(DUR/(.6+.17*k))-1},ease:"sine.inOut"}},{.2*k:.2f});')
    for k in range(4): tl(f'tl.fromTo("#pn{k}",{{rotation:-4}},{{rotation:4,svgOrigin:"0 0",duration:{.9+.13*k:.2f},yoyo:true,repeat:{int(DUR/(.9+.13*k))-1},ease:"sine.inOut",immediateRender:false}},0);')
    # bulbs twinkle gently (alternating), all film
    tl(f'tl.to("#lights .bA",{{opacity:.7,duration:.5,yoyo:true,repeat:{int(DUR/.5)-1},ease:"sine.inOut"}},0);')
    frames("#pn5", lambda t: mat(pv(t)))
    # ===== HOOK: frame 1 = Bunny mid-hop, Golu awake looking at her
    tl('gsap.set("#bhop",{y:-80}); tl.set("#bhop",{y:-80},0); gsap.set("#wWhen",{opacity:1,scale:1}); tl.set("#wWhen",{opacity:1,scale:1},0);')
    tl('gsap.set("#b-armL",{rotation:120,svgOrigin:"-60 -148"}); gsap.set("#b-armR",{rotation:-120,svgOrigin:"60 -148"}); tl.set("#b-armL",{rotation:120,svgOrigin:"-60 -148"},0); tl.set("#b-armR",{rotation:-120,svgOrigin:"60 -148"},0);')
    tl('gsap.set("#gwrap .pup",{x:-13,y:4}); tl.set("#gwrap .pup",{x:-13,y:4},0); gsap.set(".bpup",{x:4,y:-6}); tl.set(".bpup",{x:4,y:-6},0);')
    tl(f'tl.to("#bhop",{{y:0,duration:.22,ease:"power2.in"}},0); tl.fromTo("#bsq",{{scaleY:1,scaleX:1}},{{scaleY:.86,scaleX:1.08,svgOrigin:"0 0",duration:.07,yoyo:true,repeat:1,immediateRender:false}},.22);')
    for h in T["hops0"][1:]: bhop(h)
    barm("L", 0, 1.6, .3, "power2.inOut"); barm("R", 0, 1.66, .3, "power2.inOut")
    tl(f'tl.fromTo("#wWhen .card",{{scale:1}},{{scale:1.05,duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(C["b0"]+.1)});')
    # pennant shakes loose -> Mithu's hat
    p = T["pop"]; tl(f'tl.fromTo("#pn5i",{{rotation:0}},{{rotation:14,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:3,immediateRender:false}},{f(p-.3)});')
    ml(5, p, -5); gl(13, p + .2, -14)
    h = T["hat"]; sparkle_at(0, h); ml(0, h, -5)
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h)});')
    mtalk("m1"); m_wing(C["m1"], 3); happy(C["m1"] + .1, END("m1")); word_out("wWhen", T["pop"] + .6)
    # ===== Bedtime / Boing
    g = C["g1"]; gl(-12, g, 4); trunk(-18, g + .1, .3); trunk(6, END("g1") + .1, .3); card("wBed", g + .05, C["b1"] + .1, False)
    bl(10, g, -2)
    for hh in T["hops1"]: bhop(hh, 100)
    card("wBoing", C["b1"] + .15, C["g2"] - .05, False); barm("L", 110, C["b1"] + .05, .2); barm("R", -110, C["b1"] + .1, .2); barm("L", 0, END("b1") + .4, .3); barm("R", 0, END("b1") + .45, .3)
    # ===== Name it (question) -> हाँ! -> kids + Mithu
    g = C["g2"]; tl(f'tl.to("#g-head",{{rotation:-7,svgOrigin:"0 -240",duration:.35,ease:"power2.inOut"}},{f(g)}); tl.to("#g-head",{{rotation:0,svgOrigin:"0 -240",duration:.35}},{f(END("g2")+.1)});')
    gl(-13, g, 6); trunk(-24, g + .4, .3); trunk(6, END("g2"), .3)
    bhop(C["b1b"], 70, .18); bhappy(C["b1b"], END("b1b") + .4)
    card("wExc", C["g2"] + D["g2"] * .45, C["g3"] - .05, False)
    mtalk("m2"); ml(-5, C["m2"], 2)
    tl(f'tl.fromTo("#mhop",{{y:0}},{{y:-30,duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(C["m2"])});')
    gl(10, C["m2"], -12); bl(12, C["m2"], -6)
    # It's okay to feel excited — happy eyes + tiny excited trunk curl, Bunny cheers on the kids line
    g = C["g3"]; g_nod(g + .1); happy(g + .2, END("k2")); gl(-10, g, 4)
    tl(f'tl.to("#g-trunk",{{rotation:-40,svgOrigin:"0 -352",duration:.16,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(g+.5)});')
    card("wOk", g + .05, C["b2"] - .05, False); sparkle_at(1, C["k2"])
    bunny_cheer(C["k2"] + .05, .9)
    # ===== How will I sleep? (small worry)
    b = C["b2"]; bsad(b, END("b2") + .5); ears(-16, b, .3); ears(0, END("b2") + .5, .3); barm("L", 40, b, .25); barm("R", -40, b + .06, .25); barm("L", 0, END("b2") + .3, .3); barm("R", 0, END("b2") + .36, .3)
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(b)}); tl.set("#b-smile",{{opacity:1}},{f(END("b2")+.5)});')
    card("wHow", b + .05, C["g4"] - .05, False); gl(-13, b, 6)
    # ===== Deep breath -> You try -> inhale / exhale (viewer breathes WITH Golu)
    g = C["g4"]; g_hop(g + .05, 14); card("wDeep", g + .05, C["g7"] - .05, False); gl(0, g, 2)
    g = C["g7"]; card("wTry", g + .02, T["inhale"] - .02, False)
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-7,svgOrigin:"0 -240",duration:.25,yoyo:true,repeat:1,repeatDelay:.3,ease:"power2.inOut",immediateRender:false}},{f(g)});'); gl(0, g, 5); bl(0, g, 3)
    ti, di, te, de = T["inhale"], T["inhale_d"], T["exhale"], T["exhale_d"]
    tl(f'tl.to("#breath",{{opacity:1,scale:.7,duration:.2}},{f(ti-.1)}); tl.to("#breath",{{scale:1.45,duration:{di},ease:"sine.inOut"}},{f(ti)}); tl.to("#breath",{{scale:.7,duration:{de},ease:"sine.inOut"}},{f(te)}); tl.to("#breath",{{opacity:0,duration:.25}},{f(te+de)});')
    breathe("#gbr", ti, di, de - .15, 1.06); breathe("#bbr", ti + .1, di, de - .25, 1.08)
    gears(-22, ti, di * .8); gears(0, te, de * .8); trunk(-10, ti, di * .8, "sine.inOut"); trunk(10, te, .6, "sine.inOut")
    tl(f'tl.to("#b-earL",{{rotation:-12,duration:{di*.8:.2f}}},{f(ti+.1)}); tl.to("#b-earR",{{rotation:12,duration:{di*.8:.2f}}},{f(ti+.15)}); tl.to("#b-earL,#b-earR",{{rotation:0,duration:{de*.8:.2f}}},{f(te+.1)});')
    happy(ti + .2, te + de); bhappy(ti + .3, te + de)
    card("wIn", ti, te - .02, False); card("wOut", te, te + de, False)
    for k in range(3):
        x0 = 120 + 60 * k
        tl(f'tl.fromTo("#pf{k}",{{opacity:0,x:0,y:0,scale:.5}},{{opacity:.9,x:{x0},y:{-20+15*k},scale:1.2,duration:{de*.55:.2f},ease:"power1.out",immediateRender:false}},{f(te+.25+.3*k)}); tl.to("#pf{k}",{{opacity:0,duration:.35}},{f(te+.25+.3*k+de*.55)});')
    # ===== I feel better
    b = C["b3"]; bhappy(b + .1, END("b3") + .3); card("wBetter", b + .05, T["taps"] + .3, False); ears(-8, b, .5); ears(0, END("b3") + .3, .4); gl(-12, b, 6); bl(10, b, 0)
    # ===== Bunny's turn: two foot taps -> paw up -> waits -> two nods -> she taps the lamp switch
    for j in (0, .24): tl(f'tl.fromTo("#b-foot",{{y:0}},{{y:-12,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(T["taps"]+j)});')
    b = C["b4"]; barm("R", -108, b, .2); tl(f'tl.to("#b-armR",{{rotation:-96,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(b+.25)});'); bl(12, b, -4); gl(-13, b + .2, -2)
    card("wTurn", b + .05, C["g8"] - .05, False)
    g_nod(T["nod"]); g_nod(T["nod"] + .38); barm("R", 0, C["g8"] + .3, .25)
    card("wYes", C["g8"] + .02, T["lamp"] + .5, False); happy(C["g8"], END("g8"))
    L = T["lamp"]; bl(-12, L - .4, 6)
    tl(f'tl.to("#rbunny",{{x:-40,duration:.3,ease:"power2.inOut"}},{f(L-.4)}); tl.to("#rbunny",{{x:0,duration:.35,ease:"power2.inOut"}},{f(L+.35)});')
    barm("L", 62, L - .35, .3); barm("L", 0, L + .4, .3)
    tl(f'tl.fromTo("#swb",{{scale:1}},{{scale:.6,transformOrigin:"50% 50%",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(L)});')
    tl(f'tl.to("#lampwrap",{{opacity:.15,duration:.35}},{f(L+.05)}); tl.to("#dim",{{opacity:.16,duration:.4}},{f(L+.05)}); tl.to("#shadeon",{{opacity:0,duration:.2}},{f(L+.05)});'); lights_set(.28, L + .05)
    # ===== When we wake up — New Year!
    g = C["g9"]; trunk(-34, g + .1, .35); trunk(6, END("g9") + .2, .35); happy(g + .15, END("g9")); gl(13, g, -14); bl(12, g + .1, -6); happy(C["k4"], END("k4"))
    card("wMorn", g + .05, C["g10"] - .05, False)
    # ===== Good night: yawn -> sleep; Mithu bows the pennant back; Z z
    g = C["g10"]; card("wNight", g + .02, T["tag"] - .05, False); gl(0, g, 4)
    y0 = END("g10") + .05
    tl(f'tl.set("#g-rest",{{opacity:0}},{f(y0)}); tl.set("#g-mouth",{{opacity:1,scaleY:1.5,svgOrigin:"-62 -314"}},{f(y0)}); tl.set("#g-mouth",{{opacity:0,scaleY:1}},{f(y0+.7)}); tl.set("#g-rest",{{opacity:1}},{f(y0+.7)});')
    trunk(-22, y0, .3); trunk(8, y0 + .7, .4, "power2.inOut")
    sl = T["sleep"]; gsleep(min(y0 - .05, sl + .5), DUR - .45)
    tl(f'tl.to("#g-head",{{rotation:5,svgOrigin:"0 -240",duration:.6,ease:"power2.inOut"}},{f(sl+.5)}); tl.to("#g-head",{{rotation:0,svgOrigin:"0 -240",duration:.2}},{f(DUR-.45)});')
    gears(12, sl + .5, .6); gears(0, DUR - .45, .2)
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(sl)}); tl.set("#b-sleep",{{opacity:1}},{f(sl)}); tl.to("#b-head",{{rotation:-10,svgOrigin:"0 -150",duration:.5,ease:"power2.inOut"}},{f(sl)});')
    tl(f'tl.to("#rbunny",{{scaleY:.975,svgOrigin:"0 0",duration:.9,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(sl+.5)});')
    mb = T["mbow"]; tl(f'tl.to("#m-all",{{rotation:18,svgOrigin:"0 0",duration:.18}},{f(mb-.15)}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"back.out(2)"}},{f(mb+.25)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(mb)}); tl.set("#pn5",{{opacity:1}},{f(mb)});')
    tl(f'tl.to("#zz",{{opacity:1,duration:.3}},{f(sl+.6)}); tl.to("#zz",{{opacity:0,duration:.12}},{f(DUR-.5)});')
    for j, zid in enumerate(("#z1", "#z2", "#z3")):
        tl(f'tl.fromTo("{zid}",{{opacity:.25,y:10}},{{opacity:1,y:-14,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(sl+.6+.2*j)});')
    sparkle_at(2, mb + 1.0)
    # ===== LOOP TAG: Bunny's eyes pop, boing into the frame-1 pose; Golu awake; lamp back on, lights full
    tg = DUR - .5
    tl(f'tl.set("#b-sleep",{{opacity:0}},{f(tg)}); tl.set("#b-eyes",{{opacity:1}},{f(tg)}); tl.to("#b-head",{{rotation:0,svgOrigin:"0 -150",duration:.15}},{f(tg)});')
    tl(f'tl.fromTo("#bsq",{{scaleY:1,scaleX:1}},{{scaleY:.84,scaleX:1.1,svgOrigin:"0 0",duration:.08,immediateRender:false}},{f(tg)}); tl.to("#bsq",{{scaleY:1,scaleX:1,duration:.08}},{f(tg+.08)});')
    tl(f'tl.to("#bhop",{{y:-80,duration:{DUR-tg-.27:.3f},ease:"power2.out"}},{f(tg+.16)});')
    barm("L", 120, tg + .14, .2); barm("R", -120, tg + .18, .2)
    tl(f'tl.to(".bpup",{{x:4,y:-6,duration:.1}},{f(tg)}); tl.to("#gwrap .pup",{{x:-13,y:4,duration:.1}},{f(tg+.05)});')
    tl(f'tl.to("#lampwrap",{{opacity:1,duration:.15}},{f(tg+.1)}); tl.to("#dim",{{opacity:0,duration:.15}},{f(tg+.1)}); tl.to("#shadeon",{{opacity:1,duration:.1}},{f(tg+.1)});'); lights_set(.5, tg + .1, .15)
    tl(f'tl.fromTo("#swb",{{scale:1}},{{scale:.6,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1,immediateRender:false}},{f(tg+.08)});')
    tl(f'tl.fromTo("#wWhen",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.26,ease:"back.out(1.4)",immediateRender:false}},{f(DUR-.3)});')
    # blinks
    t = 2.6
    while t < DUR - 1:
        if not (T["sleep"] - .2 < t < DUR):
            tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
            if not (T["inhale"] < t + 1.3 < T["exhale"] + T["exhale_d"]): tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        if t + 1.9 < T["mbow"]: tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        t += 3.1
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
    rg("gWrap", [(0, "#ff8a9a"), (.55, "#e8304e"), (1, "#a8142e")], "36%", "28%", "80%"), lg("gBoxR", [(0, "#ff6f86"), (1, "#d81b45")])])
def bulb_pts():
    pts = []
    for k in range(11):
        a = math.radians(200 + k * 14); pts.append((842 + 196 * math.cos(a), 972 + 196 * math.sin(a)))
    for k in range(13):
        x = 170 + k * 62; y = 1418 + 14 * math.sin(k * 1.1) + (0 if 260 < x < 860 else 30 * (1 - min(abs(x - 260), abs(x - 860)) / 120))
        pts.append((x, y))
    return pts
BCOL = ["#ff4d6d", "#ffd23f", "#4fd65a", "#4fb3ff", "#ff9a3a", "#c77dff"]
def lights_svg():
    pts = bulb_pts(); wire = "M" + " L".join(f"{x:.0f},{y-10:.0f}" for x, y in pts[:11]); wire2 = "M" + " L".join(f"{x:.0f},{y-10:.0f}" for x, y in pts[11:])
    s = f'<path d="{wire}" stroke="#2b6a3a" stroke-width="4" fill="none"/><path d="{wire2}" stroke="#2b6a3a" stroke-width="4" fill="none"/>'
    for k, (x, y) in enumerate(pts):
        c = BCOL[k % len(BCOL)]; ab = "bA" if k % 2 else "bB"
        s += (f'<g transform="translate({x:.0f},{y:.0f})"><circle class="halo" r="30" fill="{c}" opacity="0"/><rect x="-5" y="-16" width="10" height="9" rx="2" fill="#3b5a40"/>'
              f'<ellipse class="boff" rx="9" ry="12" fill="#8a8aa8"/><ellipse class="bon {ab}" rx="9" ry="12" fill="{c}" opacity="0"/><ellipse cx="-3" cy="-4" rx="3" ry="4" fill="#fff" opacity=".6"/></g>')
    return s
def html():
    build()
    hat = f'<g id="m-hat" opacity="0"><g transform="translate(14,-226) rotate(186)">{pennant_svg(PCOL[5][0], "★", .95 / MI[2])}</g></g>'
    mi = MITHU.replace('<g id="m-beak">', hat + '<g id="m-beak">', 1)
    room = bedroom()
    LG = '<circle cx="150" cy="1360" r="520" fill="url(#gLampGlow)" id="lampglow"/>'; assert LG in room
    room = room.replace(LG, f'<g id="lampwrap">{LG}</g>')
    SH = '<path d="M40,1430 L150,1430 L128,1340 L62,1340Z" fill="url(#gShade)"/>'; assert SH in room
    room = room.replace(SH, SH + '<path id="shadeon" d="M40,1430 L150,1430 L128,1340 L62,1340Z" fill="#fff3c4" opacity=".55" style="mix-blend-mode:screen"/>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{DEFS44}<clipPath id="clipWin"><circle cx="842" cy="972" r="158"/></clipPath></defs>
{room}
{switch_svg()}
<g id="lights">{lights_svg()}</g>
{bunting_svg()}
<g transform="translate({MI[0]},{MI[1]}) scale({MI[2]})"><g id="mhop"><g filter="url(#f3d)">{mi}</g></g></g>
<ellipse cx="{GX}" cy="{QT+8}" rx="170" ry="24" fill="#3a1f30" opacity=".2"/>
<g transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gbr"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>
{quilt()}
{puffs_svg()}
<g transform="translate({BU[0]},{BU[1]}) scale({BU[2]})"><g id="rbunny"><g id="bhop"><g id="bsq"><g id="bbr"><g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>
<g id="pn5" transform="{mat(P5)}"><g id="pn5i">{pennant_svg(*PCOL[5])}</g></g>
<rect id="dim" x="0" y="0" width="1080" height="1920" fill="#0b1240" opacity="0"/>
{sparkle("sp0", hatpt()[0], hatpt()[1]-50, 1.0)}{sparkle("sp1", 540, 1400, 1.2)}{sparkle("sp2", P5[0]-20, P5[1]+30, .9)}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#3b3f7a}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam,#punch,#world,#ovl{position:absolute;inset:0}
#world{overflow:visible}
.word{position:absolute;left:60px;width:820px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.94);border-radius:48px;padding:8px 34px 12px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.18)}
.word .en{font-size:60px;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 6px 0 rgba(20,20,60,.18)}
#wExc .hi,#wNight .hi{font-size:124px}#wExc .en,#wNight .en{font-size:72px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.word svg{height:96px;width:96px;vertical-align:-10px;margin-right:14px}
.zz{position:absolute;left:300px;top:1290px;font-size:64px;font-weight:800;color:#dfe4ff;-webkit-text-stroke:8px #3b3f7a;paint-order:stroke fill}
.zz span{display:inline-block;margin-right:6px}#z2{font-size:52px;transform:translateY(-30px)}#z3{font-size:42px;transform:translateY(-60px)}
#breath{position:absolute;left:400px;top:930px;width:260px;height:260px}
#bring{position:absolute;inset:0;border-radius:50%;border:14px solid rgba(255,255,255,.9);background:radial-gradient(circle,rgba(255,200,225,.55),rgba(255,200,225,.15));box-shadow:0 0 40px rgba(255,220,240,.8)}
#bflower{position:absolute;left:75px;top:75px;width:110px;height:110px}#bflower svg{width:110px;height:110px}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 740 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
