"""Golu & Dost Ep 52 — गोलू की कहानियाँ #14: तोहफ़ा दिल से / A Gift from the Heart (Christmas Eve, Golu's bedroom, handmade gifts).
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


# ===================== Ep52 — तोहफ़ा दिल से / A Gift from the Heart (Christmas Eve, Golu's bedroom) =====================
SAFE_BUNNY = BUNNY.replace('<g id="b-happy"', '<g id="b-sleep" opacity="0"><path d="M-62,-252 q24,18 48,0 M14,-252 q24,18 48,0" stroke="#3a2a55" stroke-width="9" fill="none" stroke-linecap="round"/></g><g id="b-happy"', 1)
assert SAFE_BUNNY != BUNNY
BUNNY = SAFE_BUNNY

def tipw(r):   # Golu's trunk tip in world coords for trunk rotation r (deg)
    ra = math.radians(r); lx, ly = 70 * math.cos(ra) - 84 * math.sin(ra), 70 * math.sin(ra) + 84 * math.cos(ra)
    return GX + lx * GS, GY + (-352 + ly) * GS

# ---- wrapping paper: flat sheet on the sill -> crumpled cone cap on Mithu (hat #45)
SHEET = (1000, SILL - 6)
def sheet_svg():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffd23f"/>' for x, y in ((-40, -6), (-14, -12), (12, -5), (38, -11), (-26, 2), (26, 3)))
    return f'<path d="M-58,4 L-48,-16 L54,-18 L60,4Z" fill="url(#gWrap)"/>{dots}<path d="M-48,-14 L54,-16" stroke="#ff9aa6" stroke-width="3"/>'
def cone_svg(s=1.0):   # origin = cone base centre; points up
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="#ffd23f"/>' for x, y in ((-22, -12), (8, -22), (24, -8), (-6, -44), (12, -60), (-10, -80)))
    return (f'<g transform="scale({s})"><path d="M-40,0 Q-30,-6 -24,-30 L-4,-104 Q2,-112 8,-104 L30,-34 Q36,-8 42,0 Q0,12 -40,0Z" fill="url(#gWrap)"/>'
            f'<path d="M-20,-40 L-2,-98 M4,-30 L12,-80" stroke="#ff9aa6" stroke-width="4" stroke-linecap="round" opacity=".8"/>{dots}'
            f'<path d="M-40,0 Q0,12 42,0" stroke="#b81d3a" stroke-width="5" fill="none"/><path d="M2,-104 l-10,-14 l20,4z" fill="#ffd23f"/></g>')
def hatpt(): return MI[0] + 14 * MI[2], MI[1] - 224 * MI[2]
HATW = (hatpt()[0], hatpt()[1], 14, 1.0, 1.0)
SHEETV = (SHEET[0], SHEET[1], 0, .5, .5)
def conev(t):
    f0, h = T["flip"], T["hat"]
    if t < f0: return SHEETV
    if t < h: return arcv(SHEETV, HATW, sm((t - f0) / (h - f0)), 130)
    if t < T["coff"]: return HATW
    if t < T["coff"] + .55: return arcv(HATW, SHEETV, sm((t - T["coff"]) / .55), 110)
    return SHEETV

# ---- drawing paper on Golu's lap board: Bunny's face + heart
PAP = (662, 1742)
STROKES = [
    ("s0", "M-78,-24 C-96,-70 -88,-92 -74,-90 C-60,-88 -60,-56 -62,-26 M-44,-26 C-46,-60 -38,-92 -24,-88 C-10,-84 -18,-56 -30,-22", "#b07ad8", 6),   # ears
    ("s1", "M-90,14 a38,34 0 1,0 76,0 a38,34 0 1,0 -76,0", "#b07ad8", 7),                                   # head
    ("s2", "M-66,6 v3 M-38,6 v3 M-56,22 q4,6 8,0 M-58,30 q6,6 12,0", "#b07ad8", 6),                         # face
    ("s3", "M50,-12 c-14,-20 -46,-6 -24,22 l24,24 l24,-24 c22,-28 -10,-42 -24,-22z", "#ff3d6e", 8),             # big heart
    ("s4", "M-96,66 l8,-8 M84,-70 l6,-10 l6,10 M100,60 l10,0", "#ffb020", 5),                                  # sparkle marks
]
CTR = [[(-75, -60, 14), (-35, -60, 14)], [(-52, 14, 36)], [(-52, 16, 12)], [(50, 6, 26)], [(0, 0, 70)]]
def crtip(t):
    d0, d1 = T["draw0"], T["draw1"]; per = (d1 - d0) / len(CTR)
    if t < d0: return PAP[0] - 20, PAP[1] - 30
    if t > d1: return PAP[0] + 30, PAP[1] - 50
    k = min(len(CTR) - 1, int((t - d0) / per)); u = (t - d0 - k * per) / per; parts = CTR[k]
    j = min(len(parts) - 1, int(u * len(parts))); v = u * len(parts) - j; cx, cy, r = parts[j]
    a = math.pi + 2 * math.pi * v
    return PAP[0] + cx + r * math.cos(a), PAP[1] + cy + r * math.sin(a)
def crd(t, tip=False, point=False):
    d0 = T["draw0"]; r = -20 if t < d0 else (-14 + 16 * (1 - math.cos(math.pi * (t - d0) / .2)) / 2 if t < T["draw1"] + .05 else 6)
    ra = math.radians(r); lx, ly = 72 * math.cos(ra) - 94 * math.sin(ra), 72 * math.sin(ra) + 94 * math.cos(ra)
    bx, by = GX + lx * GS, GY + (-352 + ly) * GS
    px, py = crtip(t); dx, dy = px - bx, py - by; L = math.hypot(dx, dy) or 1
    if point: return f"M{px - dx/L*6:.1f},{py - dy/L*6:.1f} L{px:.1f},{py:.1f}"
    if tip: return f"M{px - dx/L*20:.1f},{py - dy/L*20:.1f} L{px:.1f},{py:.1f}"
    return f"M{bx:.1f},{by:.1f} L{px - dx/L*20:.1f},{py - dy/L*20:.1f}"
def board_svg():
    return '<rect x="-136" y="-100" width="272" height="200" rx="18" fill="#c98a4e"/><rect x="-136" y="-100" width="272" height="200" rx="18" fill="none" stroke="#e8b47a" stroke-width="5"/>'
def paper_svg():
    st = "".join(f'<path id="{i}" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i, d, c, w in STROKES)
    return (f'<rect x="-120" y="-88" width="240" height="176" rx="8" fill="#fffdf4"/>'
            f'<path d="M-120,-60 H120 M-120,-26 H120 M-120,8 H120 M-120,42 H120" stroke="#e6eef8" stroke-width="2"/>{st}')
def bstar_svg(s=1.0):   # Bunny's crooked yellow crayon-drawn paper star
    return (f'<g transform="scale({s}) rotate(-9)"><path d="M2,-58 L17,-18 L60,-20 L25,6 L40,50 L0,24 L-38,52 L-24,8 L-58,-16 L-14,-18Z" fill="#fff2a8" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-8,-30 l10,-6 M20,-6 l12,2 M-30,-6 l10,4 M10,20 l-6,10 M-14,22 l8,4" stroke="#ffbf1f" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="-8" cy="0" r="4" fill="#5a3a20"/><circle cx="12" cy="0" r="4" fill="#5a3a20"/><path d="M-8,12 q10,9 20,0" stroke="#5a3a20" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
STARP_PILLOW = (150, 1736, -20, .55, .55)   # under the pillow edge (peeks out)
STARP_PAWS = (432, 1650, 0, .95, .95)       # held out in Bunny's paws after her hop
STARP_BOARD = (735, 1748, 6, 1.1, 1.1)    # on Golu's board, he lifts it
STARP_HANG = (905, 1452, 0, .8, .8)         # hung on the headboard garland
def starv(t):
    s0, o, tk = T["star"], T["offer"], T["take"]
    if t < s0: return STARP_PILLOW
    if t < s0 + .35: return arcv(STARP_PILLOW, (300, 1668, 0, .85, .85), sm((t - s0) / .35), 40)
    if t < o: return (300, 1668, 0, .85, .85)
    if t < o + .3: return arcv((300, 1668, 0, .85, .85), STARP_PAWS, sm((t - o) / .3), 20)
    if t < tk: return STARP_PAWS
    if t < tk + .4: return arcv(STARP_PAWS, STARP_BOARD, sm((t - tk) / .4), -30)
    if t < T["hang"]: return STARP_BOARD
    if t < T["hang"] + .5: return arcv(STARP_BOARD, STARP_HANG, sm((t - T["hang"]) / .5), 70)
    return STARP_HANG
# Golu's card goes to Bunny: slides along the quilt, then she stands it by her pillow
CARD0 = (PAP[0], PAP[1], -3, 1.0, 1.0); CARD1 = (338, 1716, 8, .58, .58); CARD2 = (150, 1760, -6, .45, .45)
def cardv(t):
    g, p = T["give"], T["putdown"]
    if t < g: return CARD0
    if t < g + .7: return arcv(CARD0, CARD1, sm((t - g) / .7), 16)
    if t < p: return CARD1
    if t < p + .4: return arcv(CARD1, CARD2, sm((t - p) / .4), 20)
    return CARD2

# ---- fairy lights: arc over the window + garland along the headboard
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
        c = BCOL[k % len(BCOL)]
        s += (f'<g transform="translate({x:.0f},{y:.0f})"><circle class="halo" r="30" fill="{c}" opacity="0"/><rect x="-5" y="-16" width="10" height="9" rx="2" fill="#3b5a40"/>'
              f'<ellipse class="boff" rx="9" ry="12" fill="#8a8aa8"/><ellipse class="bon" rx="9" ry="12" fill="{c}" opacity="0"/><ellipse cx="-3" cy="-4" rx="3" ry="4" fill="#fff" opacity=".6"/></g>')
    return s
def wstar_svg():   # red/gold paper star hanging in the window top (decoration, not Bunny's)
    return ('<path d="M842,786 V830" stroke="#f4ead8" stroke-width="3"/><g transform="translate(842,862)"><path d="M0,-32 L9,-10 L32,-10 L14,5 L21,28 L0,14 L-21,28 L-14,5 L-32,-10 L-9,-10Z" fill="#e0282e" stroke="#ffd23f" stroke-width="4" stroke-linejoin="round"/></g>')
def bubble_svg():   # Golu's thought bubble: a BIG gift box that shrinks to card size
    box = ('<g id="bbox"><rect x="-90" y="-60" width="180" height="140" rx="14" fill="url(#gBoxR)"/><rect x="-104" y="-92" width="208" height="42" rx="12" fill="#ff6f86"/>'
           '<rect x="-16" y="-92" width="32" height="172" fill="#ffd23f"/><path d="M0,-92 C-40,-150 -90,-110 -40,-96Z M0,-92 C40,-150 90,-110 40,-96Z" fill="#ffd23f" stroke="#e09400" stroke-width="4"/></g>')
    return ('<g id="bub" opacity="0"><circle cx="452" cy="1420" r="14" fill="#fff" opacity=".92"/><circle cx="410" cy="1360" r="22" fill="#fff" opacity=".92"/>'
            '<ellipse cx="300" cy="1180" rx="190" ry="150" fill="#fff" opacity=".95"/><g transform="translate(300,1188)">' + box +
            '<g id="bcard" opacity="0" transform="translate(0,10) scale(.36)"><rect x="-120" y="-88" width="240" height="176" rx="8" fill="#fffdf4" stroke="#c98a4e" stroke-width="10"/><path d="M50,-12 c-14,-20 -46,-6 -24,22 l24,24 l24,-24 c22,-28 -10,-42 -24,-22z" fill="#ff3d6e"/></g></g></g>')

#=== CARDS
HEART = '<svg viewBox="0 0 60 60"><path d="M30,52 L8,30 C-2,18 8,2 22,8 C26,10 28,13 30,16 C32,13 34,10 38,8 C52,2 62,18 52,30Z" fill="#ff3d6e"/></svg>'
GIFT = '<svg viewBox="0 0 60 60"><rect x="8" y="24" width="44" height="32" rx="4" fill="#ff4d66"/><rect x="5" y="16" width="50" height="11" rx="3" fill="#ff7a8e"/><rect x="26" y="16" width="8" height="40" fill="#ffd23f"/><path d="M30,16 C20,2 8,8 22,16Z M30,16 C40,2 52,8 38,16Z" fill="#ffd23f"/></svg>'
STAR = '<svg viewBox="0 0 60 60"><path d="M30,4 L37,22 L56,22 L41,34 L47,54 L30,42 L13,54 L19,34 L4,22 L23,22Z" fill="#ffc21f" stroke="#e09400" stroke-width="2"/></svg>'
SMILEY = '<svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="26" fill="#ffd23f"/><circle cx="21" cy="25" r="4" fill="#5a3a20"/><circle cx="39" cy="25" r="4" fill="#5a3a20"/><path d="M17,36 q13,13 26,0" stroke="#5a3a20" stroke-width="4.5" fill="none" stroke-linecap="round"/></svg>'
WORDS = [("wShh", "शशश!", "Shh!", "#6a1fc2"), ("wXmas", STAR + "कल क्रिसमस है!", "Tomorrow is Christmas!", "#d81b45"),
         ("wGift", GIFT + "तोहफ़ा", "Gift", "#d81b45"), ("wSmall", "बहुत छोटा…", "Too small…", "#3949ab"),
         ("wPyara", "प्यारा!", "Pretty!", "#16853a"), ("wNot", "छोटा नहीं, प्यारा!", "Not small — lovely!", "#e65100"),
         ("wHeart", HEART + "तोहफ़ा दिल से", "A gift from the heart", "#d81b45"), ("wHappy", SMILEY + "देने में ख़ुशी है!", "Giving makes us happy!", "#16853a"),
         ("wWho", "तुम किसे तोहफ़ा दोगे?", "Who will you give a gift to?", "#1565c0"), ("wMerry", "क्रिसमस मुबारक!", "Merry Christmas!", "#d81b45"),
         ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2")]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #14 · Golu\'s Stories</div>'
    for i, hi, en, c in WORDS: w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div class="zz" id="zz"><span id="z1">Z</span><span id="z2">z</span><span id="z3">z</span></div>'
    return w

#=== TIMELINE
def lights_on(t, d=.5):
    tl(f'tl.to("#lights .bon",{{opacity:1,duration:.05,stagger:.03}},{f(t)}); tl.to("#lights .halo",{{opacity:.55,duration:.2,stagger:.03}},{f(t)}); tl.to("#warm",{{opacity:.16,duration:{d}}},{f(t)});')
def lights_off(t, d=.4):
    tl(f'tl.to("#lights .bon",{{opacity:0,duration:{d}}},{f(t)}); tl.to("#lights .halo",{{opacity:0,duration:{d}}},{f(t)}); tl.to("#warm",{{opacity:0,duration:{d}}},{f(t)});')
def build():
    C = CUE
    tl('gsap.set(".word,.thud",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set("#g-worry,#g-frown",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:6}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    # frame 1: Bunny asleep (sleep eyes), Golu trunk up "shh"
    tl('gsap.set("#b-eyes",{opacity:0}); gsap.set("#b-sleep",{opacity:1}); tl.set("#b-eyes",{opacity:0},0); tl.set("#b-sleep",{opacity:1},0);')
    tl('gsap.set("#b-head",{rotation:-10,svgOrigin:"0 -150"}); tl.set("#b-head",{rotation:-10,svgOrigin:"0 -150"},0);')
    tl('gsap.set("#g-trunk",{rotation:-30}); tl.set("#g-trunk",{rotation:-30,svgOrigin:"0 -352"},0);')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.97,scaleX:1.014,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#lampglow",{{opacity:.9,duration:.7,yoyo:true,repeat:{int(DUR/.7)-1},ease:"sine.inOut"}},0);')
    for k in range(5): tl(f'tl.to("#tw{k}",{{scale:.45,transformOrigin:"50% 50%",duration:{.6+.17*k:.2f},yoyo:true,repeat:{int(DUR/(.6+.17*k))-1},ease:"sine.inOut"}},{.2*k:.2f});')
    # sleeping Bunny breathes + Z z (until she wakes) and again in the loop
    wk = T["wake"]
    tl(f'tl.to("#rbunny",{{scaleY:.975,svgOrigin:"0 0",duration:.9,yoyo:true,repeat:{2*int(wk/1.8)-1},ease:"sine.inOut"}},0);')
    tl('gsap.set("#zz",{opacity:1}); tl.set("#zz",{opacity:1},0);')
    for j, zid in enumerate(("#z1", "#z2", "#z3")):
        tl(f'tl.fromTo("{zid}",{{opacity:.25,y:10}},{{opacity:1,y:-14,duration:.6,yoyo:true,repeat:{2*int((wk-.2)/1.2)-1},ease:"sine.inOut",immediateRender:false}},{.2*j:.2f});')
    tl(f'tl.to("#zz",{{opacity:0,duration:.2}},{f(wk)});')
    # computed motion
    frames("#cone", lambda t: mat(conev(t)))
    frames("#bstar", lambda t: mat(starv(t)))
    frames("#card", lambda t: mat(cardv(t)))
    for i_, kw in (("#cr1", {}), ("#cr2", {"tip": True}), ("#cr3", {"tip": True, "point": True})): frames(i_, lambda t, kw=kw: crd(t, **kw), T["crayon"] - .1, T["draw1"] + .5, attr="d")
    # ===== HOOK: Shh!
    tl('gsap.set("#wShh",{opacity:1,scale:1}); tl.set("#wShh",{opacity:1,scale:1},0); gsap.set("#gwrap .pup",{x:-12,y:6}); tl.set("#gwrap .pup",{x:-12,y:6},0);')
    tl(f'tl.fromTo("#wShh .card",{{scale:1}},{{scale:1.05,duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(C["g1"]+.1)});')
    ml(-5, C["g1"], 4)
    mtalk("m1"); m_wing(T["flap"], 4)
    tl(f'tl.set("#sheet",{{opacity:0}},{f(T["flip"])}); tl.set("#cone",{{opacity:1}},{f(T["flip"])}); tl.set("#cone",{{opacity:0}},{f(T["hat"])}); tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    h = T["hat"]; sparkle_at(0, h)
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h)});'); ml(0, h, -5)
    mtalk("m2"); gl(13, C["m2"], -14); happy(C["m2"] + .2, END("m2")); trunk(6, C["m2"], .3)
    word_out("wShh", C["m2"] - .1)
    # ===== Tomorrow is Christmas -> I'll make a gift
    g = C["g2"]; g_hop(g + .05, 20); gears(-8, g, .2); gears(0, g + .5, .3); gl(4, g, -10); happy(g + .1, g + .8)
    card("wXmas", g + .05, C["k1"] - .02)
    g = C["g3"]; gl(8, g + .3, 11); trunk(-20, g + .2, .2)
    tl(f'tl.set("#crayon",{{opacity:1}},{f(T["crayon"])});')
    card("wGift", C["k1"], T["draw0"] + 1.3)
    tl(f'tl.fromTo("#wGift svg",{{scale:1}},{{scale:1.18,transformOrigin:"50% 50%",duration:.22,yoyo:true,repeat:3,immediateRender:false}},{f(C["k1"]+.1)});')
    d0, d1 = T["draw0"], T["draw1"]; n = len(STROKES); per = (d1 - d0) / n
    for k, (i, *_x) in enumerate(STROKES):
        tl(f'tl.to("#{i}",{{attr:{{"stroke-dashoffset":0}},duration:{per*.9:.3f},ease:"none"}},{f(d0+k*per)});')
    nw = int((d1 - d0) / .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-14}},{{rotation:2,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:{2*(nw//2)-1},ease:"sine.inOut",immediateRender:false}},{f(d0)}); tl.to("#g-trunk",{{rotation:6,svgOrigin:"0 -352",duration:.3}},{f(d1+.05)});')
    tl(f'tl.to("#crayon",{{opacity:0,duration:.2}},{f(d1+.2)});'); sparkle_at(1, d0 + 3 * per)
    ml(-3, d0, 5); cam(d0, 1.08, 640, 1700, 1.2); cam(d1, 1.0, 540, 960, .6)
    # ===== worry: too small (thought bubble)
    g = C["g4"]; sad(g - .1, C["b1"]); gears(14, g - .05, .5); gl(-8, g, 10)
    tl(f'tl.to("#g-head",{{rotation:-6,svgOrigin:"0 -240",duration:.6,ease:"power2.inOut"}},{f(g)}); tl.to("#g-head",{{rotation:0,svgOrigin:"0 -240",duration:.4}},{f(C["gs"])});')
    tl(f'tl.to("#lampglow",{{opacity:.45,duration:.5}},{f(g)}); tl.to("#dim",{{opacity:.16,duration:.5}},{f(g)}); tl.to("#dim",{{opacity:0,duration:.5}},{f(C["b2"])});')
    b0 = T["bub"]
    tl(f'tl.fromTo("#bub",{{opacity:0}},{{opacity:1,duration:.3,ease:"power2.out",immediateRender:false}},{f(b0)});')
    tl(f'tl.to("#bbox",{{scale:.3,svgOrigin:"0 0",duration:.5,ease:"power3.in"}},{f(T["shrink"])}); tl.to("#bbox",{{opacity:0,duration:.12}},{f(T["shrink"]+.45)}); tl.fromTo("#bcard",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(T["shrink"]+.42)});')
    tl(f'tl.to("#bub",{{opacity:0,duration:.25}},{f(C["m3"]+.2)});')
    card("wSmall", T["shrink"] + .3, C["m3"] - .02, punch=False)
    # Mithu too loud: Pretty! Pretty! -> Golu shh -> Bunny's ear twitches, she wakes
    mtalk("m3"); m_wing(C["m3"], 4); card("wPyara", C["m3"] + .05, C["b1"] - .02)
    tl(f'tl.fromTo("#m-all",{{x:0}},{{x:-24,duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(C["m3"])});')
    g = C["gs"]; gl(13, g, -16); trunk(-30, g, .2); trunk(6, END("gs") + .3, .3)
    tl(f'tl.fromTo("#b-earR",{{rotation:0}},{{rotation:14,duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(C["m3"]+.5)});')
    tl(f'tl.set("#b-sleep",{{opacity:0}},{f(wk)}); tl.set("#b-eyes",{{opacity:1}},{f(wk)}); tl.to("#b-head",{{rotation:0,svgOrigin:"0 -150",duration:.4,ease:"back.out(1.6)"}},{f(wk)});')
    barm("L", 150, wk + .1, .35, "power2.out"); barm("R", -150, wk + .18, .35, "power2.out"); barm("L", 0, wk + .9, .3, "power2.inOut"); barm("R", 0, wk + .98, .3, "power2.inOut")
    bl(12, C["b1"], -4); ears(10, C["b1"], .2); ears(0, END("b1"), .3); gl(-13, C["b1"] + .2, -4)
    # ===== Golu gives the card
    g = C["g5"]; garm("L", 60, T["give"] - .05, .3); garm("L", 0, T["give"] + 1.1, .3, "power2.inOut"); gl(-13, g, 6); bl(12, T["give"], 6)
    tl(f'tl.to("#crayon",{{opacity:0}},{f(g)});')
    # Bunny: for me? not small... lovely!
    b = C["b2"]; bhappy(b + .2, END("b2") + .2); b_hop(b + .3, 26); barm("R", -70, b + .1, .25); barm("R", 0, T["putdown"] + .1, .3)
    card("wNot", b + .5, C["b3"] - .3); happy(b + .9, END("b2") + .3); gears(-6, b + .9, .25); gears(0, END("b2"), .3)
    # Bunny's turn: two foot taps -> paw up -> waits -> nod
    for j in (0, .22): tl(f'tl.fromTo("#b-foot",{{y:0}},{{y:-10,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(T["taps"]+j)});')
    b = C["b3"]; barm("R", -112, b, .18); bl(12, b, -4); gl(-13, b + .2, -6)
    g_nod(T["nod"]); g_nod(T["nod"] + .38); barm("R", 0, C["b4"] - .1, .25); happy(C["g6"], END("g6"))
    # star from under the pillow -> hop -> offer -> Golu takes it onto his board
    st = T["star"]; tl(f'tl.set("#bstar",{{opacity:1}},{f(st)});'); barm("L", 80, st, .25); barm("R", -80, st + .05, .25)
    tl(f'tl.to("#rbunny",{{x:110,duration:.3,ease:"power2.out"}},{f(T["offer"])}); tl.fromTo("#rbunny",{{y:0}},{{y:-36,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(T["offer"])});')
    tl(f'tl.to("#rbunny",{{x:0,duration:.4,ease:"power2.inOut"}},{f(T["back"])}); tl.fromTo("#rbunny",{{y:0}},{{y:-28,duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(T["back"])});')
    barm("L", 0, T["take"] + .1, .3); barm("R", 0, T["take"] + .15, .3); bhappy(C["b4"] + .3, END("b4") + .3)
    tl(f'tl.to("#gboard",{{opacity:0,duration:.01}},{f(T["give"])});')
    g = C["g7"]; garm("L", 70, T["take"] - .2, .25); garm("L", 0, T["take"] + .5, .3); happy(g + .2, END("g7") + .2); g_hop(T["take"] + .45, 22); sparkle_at(2, T["take"] + .4)
    gl(-6, g, 10)
    # ===== payoff: lights on, a gift from the heart
    L = T["lights"]; lights_on(L); card("wHeart", C["g8"] + .05, C["g9"] - .02)
    tl(f'tl.fromTo("#wHeart svg",{{scale:1}},{{scale:1.2,transformOrigin:"50% 50%",duration:.22,yoyo:true,repeat:5,immediateRender:false}},{f(C["k2"])});')
    happy(C["g8"], END("k2")); bhappy(C["g8"], END("k2")); gl(0, C["g8"], -4); bl(0, C["g8"], -2); ml(0, L, -5)
    tl(f'tl.to("#lampglow",{{opacity:1,duration:.4}},{f(L)});')
    g = C["g9"]; garm("L", 120, g, .2); garm("R", -120, g + .07, .2); card("wHappy", g + .05, C["g10"] - .05)
    kk = C["k3"]; bunny_cheer(kk, 1.0); g_hop(kk + .1, 18); b_hop(kk + .18, 30); garm("L", 0, END("k3") + .1, .3, "power2.inOut"); garm("R", 0, END("k3") + .17, .3, "power2.inOut")
    mtalk("m4"); m_wing(C["m4"], 4); happy(kk, END("m4"))
    # ===== viewer question + bye
    g = C["g10"]; card("wWho", g, C["g11"] - .02); viewer(g + .3); viewer(T["p3"] + .1); ml(-5, g, 0)
    for j in (.12, .56): tl(f'tl.fromTo("#wWho .card",{{scale:1}},{{scale:1.04,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["p3"]+j)});')
    y = C["g11"]; card("wMerry", y, y + D["g11"] * .5); card("wBye", y + D["g11"] * .5, T["loop"] + .5)
    happy(y + .1, y + 1.0); garm("R", -112, y + .05, .2); tl(f'tl.to("#g-armR",{{rotation:-88,svgOrigin:"128 -226",duration:.14,yoyo:true,repeat:5}},{f(y+.27)});'); garm("R", 0, y + 1.15, .25, "power2.inOut")
    barm("L", 110, y + .1, .2); barm("L", 0, y + 1.0, .3); m_wing(y + .1, 4); bhappy(C["k4"], END("k4"))
    # ===== loop: star hung on the garland, lights off, Bunny back to sleep, cap back to the sill, fresh paper
    lp = T["loop"]; lights_off(lp + .55, .5)
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(lp+.35)}); tl.set("#b-sleep",{{opacity:1}},{f(lp+.35)}); tl.to("#b-head",{{rotation:-10,svgOrigin:"0 -150",duration:.4,ease:"power2.inOut"}},{f(lp+.2)});')
    tl(f'tl.to("#zz",{{opacity:1,duration:.2}},{f(DUR-.45)});')
    tl(f'tl.fromTo("#gboard",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.3,ease:"back.out(1.6)",immediateRender:false}},{f(lp+.3)});')
    tl(f'tl.to("#bstar",{{opacity:0,duration:.2}},{f(DUR-.3)}); tl.to("#card",{{opacity:0,duration:.25}},{f(DUR-.35)});'); sparkle_at(3, DUR - .4)
    co = T["coff"]; tl(f'tl.to("#m-all",{{rotation:-20,svgOrigin:"0 0",duration:.16}},{f(co-.14)}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.3,ease:"back.out(2)"}},{f(co+.2)}); tl.set("#m-hat",{{opacity:0}},{f(co)}); tl.set("#cone",{{opacity:1}},{f(co)}); tl.set("#cone",{{opacity:0}},{f(co+.55)}); tl.set("#sheet",{{opacity:1}},{f(co+.55)});')
    gl(-12, DUR - .45, 6); bl(0, DUR - .45, 0); ml(-5, DUR - .45, 4); trunk(-30, DUR - .5, .3); tl(f'tl.to("#lampglow",{{opacity:.8,duration:.3}},{f(lp)});')
    tl(f'tl.fromTo("#wShh",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.26,ease:"back.out(1.4)",immediateRender:false}},{f(DUR-.3)});')
    t = 3.4
    while t < DUR - 1:
        for s_, dd in (("#gwrap .pup", 0), (".mpup", 1.9)):
            if t + dd < DUR - .6: tl(f'tl.to("{s_}",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+dd)});')
        if wk + .5 < t + 1.3 < lp: tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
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
    rg("gWrap", [(0, "#ff8a9a"), (.55, "#e8304e"), (1, "#a8142e")], "36%", "28%", "80%"), lg("gBoxR", [(0, "#ff6f86"), (1, "#d81b45")])])
def html():
    build()
    hat = f'<g id="m-hat" opacity="0"><g transform="translate(14,-224) rotate(14)">{cone_svg(1.0 / MI[2] * .9)}</g></g>'
    mi = MITHU.replace('<g id="m-beak">', hat + '<g id="m-beak">', 1)
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{DEFS44}<clipPath id="clipWin"><circle cx="842" cy="972" r="158"/></clipPath></defs>
{bedroom()}
{wstar_svg()}
<g id="lights">{lights_svg()}</g>
<g id="sheet" transform="translate({SHEET[0]},{SHEET[1]}) scale(1)"><g filter="url(#f3d)">{sheet_svg()}</g></g>
<g transform="translate({MI[0]},{MI[1]}) scale({MI[2]})"><g filter="url(#f3d)">{mi}</g></g>
<g id="cone" opacity="0" transform="{mat(SHEETV)}"><g filter="url(#f3d)">{cone_svg(.9)}</g></g>
<ellipse cx="{GX}" cy="{QT+8}" rx="170" ry="24" fill="#3a1f30" opacity=".2"/>
<g transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>
{quilt()}
<g id="gboard"><g transform="translate({PAP[0]},{PAP[1]}) rotate(-3)">{board_svg()}<rect x="-120" y="-88" width="240" height="176" rx="8" fill="#fffdf4"/><path d="M-120,-60 H120 M-120,-26 H120 M-120,8 H120 M-120,42 H120" stroke="#e6eef8" stroke-width="2"/></g></g>
<g id="card" transform="{mat(CARD0)}"><g transform="rotate(-3)">{paper_svg()}</g></g>
<g id="crayon" opacity="0"><path id="cr1" d="{crd(0)}" stroke="#ff4d6d" stroke-width="20" stroke-linecap="round" fill="none"/><path id="cr2" d="{crd(0, True)}" stroke="#f3d6a8" stroke-width="20" stroke-linecap="round" fill="none"/><path id="cr3" d="{crd(0, True, True)}" stroke="#c2185b" stroke-width="12" stroke-linecap="round" fill="none"/></g>
<g transform="translate({BU[0]},{BU[1]}) scale({BU[2]})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>
<g id="bstar" opacity="0" transform="{mat(STARP_PILLOW)}"><g filter="url(#f3d)">{bstar_svg()}</g></g>
{bubble_svg()}
<rect id="dim" x="0" y="0" width="1080" height="1920" fill="#0b1240" opacity="0"/>
<rect id="warm" x="0" y="0" width="1080" height="1920" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>
{sparkle("sp0", hatpt()[0], hatpt()[1]-60, 1.1)}{sparkle("sp1", PAP[0]+50, PAP[1]-10, 1.2)}{sparkle("sp2", STARP_BOARD[0], STARP_BOARD[1], 1.3)}{sparkle("sp3", STARP_HANG[0], STARP_HANG[1], 1.0)}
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
#wShh .hi,#wGift .hi,#wPyara .hi{font-size:130px}#wShh .en,#wGift .en,#wPyara .en{font-size:74px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.word svg{height:96px;width:96px;vertical-align:-10px;margin-right:14px}
.zz{position:absolute;left:236px;top:1390px;font-size:64px;font-weight:800;color:#dfe4ff;-webkit-text-stroke:8px #3b3f7a;paint-order:stroke fill}
.zz span{display:inline-block;margin-right:6px}#z2{font-size:52px;transform:translateY(-30px)}#z3{font-size:42px;transform:translateY(-60px)}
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
