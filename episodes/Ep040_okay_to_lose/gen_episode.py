"""Golu & Dost Ep 40 — गोलू की कहानियाँ #11: हारना ठीक है | It's Okay to Lose (lemon-and-spoon race). Soft-3D glossy.
World = one long आंगनवाड़ी courtyard strip (#bg + followers) that scrolls left while the racers jog in screen space; the finish post,
ribbon and dropped lemon are "followers" (same scroll). Golu's dropped lemon is a Python-computed path (30 fps sets, 4 ms early).
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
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
    rg("gLem", [(0, "#fffbc2"), (.5, "#ffdf2b"), (1, "#e0a000")], "36%", "28%", "78%"),
    rg("gSpoon", [(0, "#f3cf9c"), (.6, "#d09a5c"), (1, "#a06a34")], "38%", "28%", "80%"),
    rg("gRib", [(0, "#ff9a9a"), (.5, "#ff4d55"), (1, "#c9202e")], "38%", "28%", "80%"),
    rg("gStarP", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "35%", "70%"),
    rg("gHeartP", [(0, "#ffb3c8"), (.55, "#ff4d6d"), (1, "#d81b45")], "38%", "30%", "75%"),
    rg("gRectP", [(0, "#b8f5c0"), (.55, "#45b866"), (1, "#25864a")], "35%", "30%", "80%"),
    rg("gShowGlow", [(0, "#fffbe6ee"), (.6, "#fff6d066"), (1, "#fff6d000")], "50%", "50%", "50%"),
    lg("gSky", [(0, "#8fd0f7"), (.6, "#cfeaff"), (1, "#f2faff")]),
    lg("gMist", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gSchool", [(0, "#fff4dc"), (1, "#f7deb2")]),
    lg("gRoofS", [(0, "#ef8a62"), (1, "#c45a3c")]),
    lg("gYard", [(0, "#f4dcac"), (1, "#e2b97c")]),
    lg("gTrunkT", [(0, "#a8724a"), (1, "#7a4a2a")], 1, 0),
    lg("gShutter", [(0, "#5fc3ff"), (1, "#2f8cff")]),
    lg("gBoard", [(0, "#3fbf7a"), (1, "#228a52")]),
    lg("gBrick", [(0, "#e2805a"), (1, "#c25a3a")]),
    lg("gGlass", [(0, "#dff4ff"), (1, "#b6e2fb")]),
    lg("gWood", [(0, "#d39a62"), (1, "#a86a3a")]),
])

# ---- layout (screen coords)
GS, KS, PS, BS, MS = .74, .62, .56, .5, .62
GY, KY, PY, BY = 1760, 1640, 1640, 1696
GX0, CX0, PX0, BX0 = 575, 215, 985, 68            # start line (and loop pose)
GX1 = 470; SH = 100; PAN = 1900                    # Golu when the scroll stops; small extra shift; scroll length
GX2 = GX1 - SH; CX1, CX2 = 905, 850; PX2 = 655; BX2 = 92
POST, FPOST = 815, 850                             # finish post x on screen when the scroll stops (back / front)
PTOP = 1180
MB = (268, 1062)                                   # Mithu's branch
def gl(x, y, gx): return (gx + GS * x, GY + GS * y)
BOWL = (398, -214)                                 # lemon centre, Golu-local, arm held
LEM0 = gl(*BOWL, GX1)

def lemon(r=44, leaf=True):
    return (f'<ellipse cx="0" cy="0" rx="{r*1.18:.1f}" ry="{r}" fill="url(#gLem)"/><ellipse cx="{r*1.2:.1f}" cy="0" rx="{r*.2:.1f}" ry="{r*.26:.1f}" fill="#f2bd10"/>'
            f'<ellipse cx="{-r*.42:.1f}" cy="{-r*.42:.1f}" rx="{r*.34:.1f}" ry="{r*.2:.1f}" fill="#ffffff" opacity=".75" transform="rotate(-28 {-r*.42:.1f} {-r*.42:.1f})"/>'
            + (f'<path d="M{-r*1.1:.1f},{-r*.1:.1f} q{-r*.2:.1f},{-r*.7:.1f} {-r*.75:.1f},{-r*.6:.1f} q{r*.1:.1f},{r*.6:.1f} {r*.75:.1f},{r*.6:.1f}Z" fill="#4fbf4a"/>' if leaf else ''))
def spoon(L=120, k=1.0):
    """handle starts in the hand at 0,0 and runs to +x; bowl centre at L"""
    return (f'<rect x="{-34*k:.0f}" y="{-8*k:.0f}" width="{L-10*k+34*k:.0f}" height="{16*k:.0f}" rx="{8*k:.0f}" fill="url(#gSpoon)"/>'
            f'<ellipse cx="{L}" cy="2" rx="{50*k:.0f}" ry="{22*k:.0f}" fill="url(#gSpoon)"/><ellipse cx="{L}" cy="{-4*k:.0f}" rx="{38*k:.0f}" ry="{12*k:.0f}" fill="#8a5a2c" opacity=".35"/>')
def _close(s, start):
    depth = 0; k = start
    while True:
        a = s.find('<g', k); b = s.find('</g>', k)
        if a != -1 and a < b: depth += 1; k = a + 2
        else:
            depth -= 1; k = b + 4
            if depth == 0: return b
def put_in(s, gid, add, after=False):
    i = s.index(f'<g id="{gid}"'); c = _close(s, i); c = c + 4 if after else c
    return s[:c] + add + s[c:]
# Golu: spoon lives in the right arm (horizontal at arm rotation -50); lemon sits above it, next to the arm inside g-body
i_ = GOLU.index('<g id="g-armR"'); j_ = GOLU.index('>', i_) + 1
GOLU = GOLU[:j_] + f'<g id="g-spoon"><g transform="translate(158,-118) rotate(50)">{spoon(168)}</g></g>' + GOLU[j_:]
GOLU = put_in(GOLU, "g-armR", f'<g id="g-lem"><g transform="translate({BOWL[0]},{BOWL[1]+36})"><g id="g-lemr"><g transform="translate(0,-36)">{lemon(42)}</g></g></g></g>', after=True)
kb = put_in(kb, "kB-armR", f'<g transform="translate(122,-140) rotate(55)">{spoon(72,.7)}</g>')
kb = put_in(kb, "kB-armR", f'<g id="c-lem"><g transform="translate(242,-228)"><g id="c-lemr"><g transform="translate(0,-26)">{lemon(31)}</g></g></g></g>', after=True)
BUNNY = put_in(BUNNY, "b-armR", f'<g id="b-spoon"><g transform="translate(82,-76) rotate(60)">{spoon(62,.66)}</g></g>')
BUNNY = put_in(BUNNY, "b-armR", f'<g id="b-lem"><g transform="translate(195,-131)"><g id="b-lemr"><g transform="translate(0,-26)">{lemon(30)}</g></g></g></g>', after=True)
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">'); SM = BUNNY[BUNNY.index('<path id="b-sad"'):BUNNY.index('<rect x="-9" y="-196"')]
BUNNY = BUNNY.replace(SM, f'<g id="b-rest">{SM}</g>')
FLAG = ('<g transform="translate(-126,-138) rotate(180)"><rect x="-5" y="-10" width="10" height="150" rx="5" fill="#a86a3a"/></g>'
        '<path d="M-126,-276 q-34,-18 -62,0 q-28,16 -58,0 v62 q30,16 58,0 q28,-18 62,0Z" fill="#2fbf5a"/><path d="M-130,-262 q-30,-14 -56,2" stroke="#a8f0b8" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>')
ka = put_in(ka, "kA-armL", f'<g id="p-flag"><g transform="rotate(-118 -126 -138)">{FLAG}</g></g>')
def bow(k=1.0):
    return (f'<g transform="scale({k})"><path d="M-8,8 C-26,40 -40,52 -62,60 L-44,78 C-20,66 -4,44 6,14Z M8,8 C26,40 40,52 62,60 L44,78 C20,66 4,44 -6,14Z" fill="#d82a38"/>'
            '<ellipse cx="-40" cy="-6" rx="42" ry="26" fill="url(#gRib)" transform="rotate(14 -40 -6)"/><ellipse cx="40" cy="-6" rx="42" ry="26" fill="url(#gRib)" transform="rotate(-14 40 -6)"/>'
            '<ellipse cx="-46" cy="-6" rx="20" ry="10" fill="#a81422" opacity=".5" transform="rotate(14 -46 -6)"/><ellipse cx="46" cy="-6" rx="20" ry="10" fill="#a81422" opacity=".5" transform="rotate(-14 46 -6)"/>'
            '<circle r="17" fill="url(#gRib)"/><circle cx="-5" cy="-6" r="5" fill="#ffd0d0"/></g>')
MITHU = MITHU.replace('<g id="m-beak">', f'<g id="m-hat" opacity="0"><g transform="translate(14,-270)">{bow(1.15)}</g></g><g id="m-beak">', 1)
MITHU = MITHU.replace('<g id="m-wing">', '<g id="m-wing2" opacity="0"><ellipse cx="-70" cy="-120" rx="34" ry="62" fill="url(#gMWing)" transform="rotate(-62 -70 -120)"/></g><g id="m-wing">', 1)

WORDS = [("wHook", "गिरना मत!", "Don't fall!", "#e65100"), ("wGo", "एक, दो, तीन… चलो!", "One, two, three… go!", "#16853a"),
    ("wLead", "सबसे आगे!", "In front!", "#6a1fc2"), ("wPlop", "धप!", "Plop!", "#e0282e"), ("wWin", "चिंटू जीता!", "Chintu wins!", "#16853a"),
    ("wSad", "निराश", "Disappointed", "#3f51b5"), ("wOk", "निराश होना ठीक है", "It's okay to feel disappointed", "#3f51b5"),
    ("wBr", "लंबी साँस लो", "Take a deep breath", "#00788a"), ("wYou", "तुम्हारे साथ भी हुआ❓", "Has this happened to you?", "#e65100"),
    ("wWell", "शाबाश, चिंटू!", "Well done, Chintu!", "#c2185b"), ("wToo", "तुमने भी बढ़िया खेला!", "You played well too!", "#16853a"),
    ("wHat", "मेरी टोपी!", "My hat!", "#e0282e"), ("wLose", "हारना ठीक है!", "It's okay to lose!", "#6a1fc2"),
    ("wFun", "खेलने में मज़ा है!", "Playing is fun!", "#d84a00"), ("wAgain", "एक बार और?", "One more time?", "#1e64d0")]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #11 · Golu\'s Stories</div>'
    for i, hi, en, hc in WORDS:
        hi = hi.replace("❓", '<span class="q">?</span>')
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    return w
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
    for k, dd in (("A", 0), ("B", .08)):
        tl(f'tl.to("#k{k}-armL",{{rotation:118,svgOrigin:"-62 -230",duration:.18,ease:"back.out(2)"}},{f(t+dd)}); tl.to("#k{k}-armR",{{rotation:-118,svgOrigin:"62 -230",duration:.18,ease:"back.out(2)"}},{f(t+dd+.04)});')
        tl(f'tl.to("#k{k}-armL",{{rotation:0,svgOrigin:"-62 -230",duration:.3,ease:"power2.inOut"}},{f(t+dd+hold)}); tl.to("#k{k}-armR",{{rotation:0,svgOrigin:"62 -230",duration:.3,ease:"power2.inOut"}},{f(t+dd+hold+.05)});')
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

def fr(sel, t0, t1, fn):
    """computed attr-transform at 30 fps, set 4 ms early"""
    for i in range(int(math.ceil(t0 * 30)), int(t1 * 30) + 1):
        tl(f'tl.set("{sel}",{{attr:{{transform:"{fn(i/30)}"}}}},{max(0, i/30-.004):.3f});')
def scroll(sel, x0):
    """the world scroll: ease in .5 s, constant, ease out .45 s. Followers (post, Pari) use the same call."""
    t0, t1 = T["go"] + .1, T["stop"] + .05; a, b = .5, .45; v = PAN / ((t1 - t0) - a * .5 - b * .5)
    d1, d3 = v * a / 2, v * b / 2
    tl(f'tl.fromTo("{sel}",{{x:{x0}}},{{x:{x0-d1:.1f},duration:{a},ease:"power1.in",immediateRender:false}},{f(t0)});')
    tl(f'tl.to("{sel}",{{x:{x0-PAN+d3:.1f},duration:{t1-t0-a-b:.3f},ease:"none"}},{f(t0+a)});')
    tl(f'tl.to("{sel}",{{x:{x0-PAN:.1f},duration:{b},ease:"power1.out"}},{f(t1-b)});')
def mv(sel, x, t, d, ease="power2.inOut"): tl(f'tl.to("{sel}",{{x:{x:.1f},duration:{d:.3f},ease:"{ease}"}},{f(t)});')
def jog(hop, waddle, t0, t1, h, r, step=.25, off=0.0):
    """happy toy jog: hop every step, waddle every two steps"""
    n = int((t1 - t0) / step)
    for k in range(n):
        t = t0 + off + k * step
        tl(f'tl.to("{hop}",{{y:{-h},duration:{step*.45:.3f},ease:"power2.out"}},{f(t)}); tl.to("{hop}",{{y:0,duration:{step*.45:.3f},ease:"power2.in"}},{f(t+step*.47)});')
        tl(f'tl.to("{waddle}",{{rotation:{r if k%2 else -r},svgOrigin:"0 0",duration:{step*.9:.3f},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("{waddle}",{{rotation:0,svgOrigin:"0 0",duration:.2}},{f(t0+off+n*step)});')
def wob(sel, t0, t1, deg, per=.5, off=0):
    k = 0; t = t0 + off
    while t < t1 - per * .5:
        tl(f'tl.to("{sel}",{{rotation:{deg if k%2 else -deg},svgOrigin:"0 0",duration:{per*.48:.3f},ease:"sine.inOut"}},{f(t)});'); t += per * .5; k += 1
    tl(f'tl.to("{sel}",{{rotation:0,svgOrigin:"0 0",duration:.15}},{f(t)});')
def ears(l, r, t, d=.35): tl(f'tl.to("#g-ear",{{rotation:{l},duration:{d},ease:"back.out(1.5)"}},{f(t)}); tl.to("#g-ear2",{{rotation:{r},duration:{d},ease:"back.out(1.5)"}},{f(t+.06)});')
def gface(mode, t):
    s, w = (0, 1) if mode == "sad" else (1, 0)
    tl(f'tl.to("#g-smile",{{opacity:{s},duration:.12}},{f(t)}); tl.to("#g-frown",{{opacity:{w},duration:.12}},{f(t)}); tl.to("#g-brow",{{opacity:{s},duration:.12}},{f(t)}); tl.to("#g-worry",{{opacity:{w},duration:.12}},{f(t)});')
def barmto(side, r, t, d=.25): barm(side, r, t, d)
def karm(k, side, r, t, d=.2):
    o = "-62 -230" if side == "L" else "62 -230"
    tl(f'tl.to("#k{k}-arm{side}",{{rotation:{r},svgOrigin:"{o}",duration:{d},ease:"back.out(1.8)"}},{f(t)});')
def ghop(t, h=34):
    tl(f'tl.to("#gsq",{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.1}},{f(t-.1)}); tl.to("#gsq",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.14}},{f(t)});')
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.18,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def khop(k, t, h=30): tl(f'tl.fromTo("#hop{k}",{{y:0}},{{y:{-h},duration:.17,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def flap(t0, t1):
    n = int((t1 - t0) / .12); n -= n % 2
    tl(f'tl.set("#m-wing2",{{opacity:1}},{f(t0)}); tl.fromTo("#m-wing2",{{rotation:34}},{{rotation:-28,svgOrigin:"-30 -120",duration:.12,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.set("#m-wing2",{{opacity:0}},{f(t1)});')
def mmove(x, y, t, d, ease="sine.inOut"): tl(f'tl.to("#pmithu",{{x:{x},y:{y},duration:{d:.3f},ease:"{ease}"}},{f(t)});')

CL = (1.5, 690, 1700)   # close-up of frame 1
def camto(t, s, x, y, d, ease="power2.inOut"):
    x = min(0, max(1080 * (1 - s), x)); y = min(0, max(1920 * (1 - s), y))
    tl(f'tl.to("#cam",{{scale:{s},x:{x:.1f},y:{y:.1f},duration:{d},ease:"{ease}"}},{f(t)});')

def build():
    nb = int(DUR / BEAT); go, stop, hop, plop = T["go"], T["stop"], T["hop"], T["plop"]
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk,.conf,#tint,#flyR,#flyB,#flyL",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-20}); gsap.set("#g-smile,#g-brow",{opacity:0}); gsap.set("#g-frown,#g-worry",{opacity:1}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#g-armR",{svgOrigin:"128 -226",rotation:-50});')
    tl('gsap.set("#kB-armR",{svgOrigin:"62 -230",rotation:-55}); gsap.set("#b-armR",{svgOrigin:"60 -148",rotation:-60}); gsap.set("#kA-armL",{svgOrigin:"-62 -230",rotation:118});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px",scale:1.5,x:-510,y:-960});')
    tl(f'gsap.set("#pgolu",{{x:{GX0}}}); gsap.set("#pchi",{{x:{CX0}}}); gsap.set("#ppari",{{x:{PX0}}}); gsap.set("#pbun",{{x:{BX0}}}); gsap.set("#pmithu",{{x:{MB[0]},y:{MB[1]}}}); gsap.set("#fin",{{x:{PAN}}}); gsap.set("#finb",{{x:{PAN}}}); gsap.set("#bg",{{x:0}});')
    # idle life
    tl(f'tl.to("#g-body",{{scaleY:.965,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#kA",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1); tl.to("#kB",{{y:-6,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:60,duration:{DUR},ease:"none"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-50,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.to(".canopy",{{rotation:1,svgOrigin:"120 900",duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    # ===== 1 HOOK: frame 1 = lemon already tipping on the spoon, Golu leaning with it
    tl('tl.set("#g-lemr",{rotation:-16,svgOrigin:"0 0"},0); tl.set("#lean",{rotation:3,svgOrigin:"0 0"},0); tl.set("#gwrap .pup",{x:20,y:10},0); tl.set("#wHook",{opacity:1,scale:1},0);')
    seq = [(0.02, 22, -5), (.42, -20, 5), (.82, 24, -6), (1.22, -15, 4), (1.6, 12, -3), (1.95, -6, 2), (2.25, 0, 0)]
    for t, lr, br in seq:
        tl(f'tl.to("#g-lemr",{{rotation:{lr},svgOrigin:"0 0",duration:.36,ease:"sine.inOut"}},{f(t)}); tl.to("#lean",{{rotation:{br},svgOrigin:"0 0",duration:.38,ease:"sine.inOut"}},{f(t+.05)});')
        look(20 + lr * .25, t + .05, 12 - abs(lr) * .2)
    tl('tl.to("#g-ear",{rotation:-10,duration:.2,yoyo:true,repeat:3},.1); tl.to("#g-ear2",{rotation:10,duration:.2,yoyo:true,repeat:3},.2);')
    gface("ok", 2.2); happy(2.45, 3.1)
    word_out("wHook", T["wide"] + .9)
    # ===== 2 START LINE
    camto(T["wide"], 1.0, 0, 0, .7); mtalk("h2"); mlook(4, CUE["h2"], 4)
    look(4, 3.2, -2); blook(8, 3.2); klook(6, 3.2)
    wob("#c-lemr", 3.0, go, 7, 1.0); wob("#b-lemr", 3.0, go, 10, .6, .1); wob("#g-lemr", 3.4, go, 7, .9)
    card("wGo", CUE["c1"], go + .5, False); ktalk("c1")
    for k in range(3):      # everybody bobs on the count
        t = CUE["c1"] + .05 + k * .42
        g_nod(t); khop("B", t + .03, 14); b_hop(t + .02, 22, .12)
    karm("A", "L", 150, go - .25, .18); karm("A", "L", 40, go - .05, .14); khop("A", go, 26)
    karm("A", "R", -98, go + .1); karm("A", "R", 0, go + .9, .3)
    # ===== 3 RACE
    scroll("#bg", 0); scroll("#ppari", PX0); scroll("#fin", PAN); scroll("#finb", PAN)
    jog("#gsq", "#lean", go + .1, stop, 22, 3.5); jog("#hopB", "#wadB", go + .12, stop, 16, 2.5, .25, .08); wob("#g-lemr", go + .1, stop - .1, 13, .5); wob("#c-lemr", go + .1, stop, 6, .5, .1)
    for k in range(int((stop - go) / .25)):
        t = go + .15 + k * .25
        tl(f'tl.fromTo("#du{k%4}",{{attr:{{transform:"translate({GX0-70-(k%2)*30},{GY}) scale(.4)"}},opacity:.7}},{{attr:{{transform:"translate({GX0-190-(k%2)*30},{GY-26}) scale(1.2)"}},opacity:0,duration:.45,ease:"power1.out",immediateRender:false}},{f(t)});')
    look(14, go + .2, 4); happy(T["lead"] + .1, END("g1") + .1)
    # Bunny: zoom past, lemon flies back, giggle, runs back left
    z, bf = T["zoom"], T["bfly"]
    jog("#hopN", "#wadN", go + .15, z, 14, 3, .2)
    mv("#pbun", 955, z, .5, "power3.out"); jog("#hopN", "#wadN", z, bf + .2, 22, 5, .16)
    tl(f'tl.to("#b-all",{{skewX:-7,duration:.15}},{f(z)}); tl.to("#b-all",{{skewX:0,duration:.2}},{f(z+.5)});')
    tl(f'tl.fromTo("#streak",{{opacity:0,x:-200}},{{opacity:.8,x:200,duration:.2,immediateRender:false}},{f(z)}); tl.to("#streak",{{opacity:0,duration:.25}},{f(z+.3)});')
    p0 = (955 + .5 * 195, BY - .5 * 157)
    tl(f'tl.set("#b-lem",{{opacity:0}},{f(bf)}); tl.set("#flyB",{{opacity:1}},{f(bf)}); tl.set("#flyB",{{opacity:0}},{f(bf+1.1)});')
    def bl(t):
        u = max(0, t - bf); return f"translate({p0[0]-1080*u:.1f},{p0[1]-1450*u+1080*u*u:.1f}) rotate({-520*u:.0f}) scale(.52)"
    fr("#flyB", bf, bf + 1.1, bl)
    look(10, bf, -20); look(-10, bf + .4, -24); klook(6, bf + .2, -10); klook(6, bf + 1.2)
    barm("L", 120, bf + .05, .15); blook(-12, bf + .1, -14); bhappy(bf + .55, bf + 1.25); barm("L", 0, bf + .8, .2)
    mv("#pbun", -170, bf + .65, 1.05, "power1.in"); jog("#hopN", "#wadN", bf + .65, bf + 1.6, 18, 5, .16)
    card("wLead", T["lead"], END("g1") + .15, False); trunk(-48, T["lead"], .2); trunk(-20, END("g1"), .25)
    # Mithu flies along and lands on the finish post
    flap(go + .15, stop + .35); mmove(330, 980, go + .15, .9); mmove(400, 1010, go + 1.1, 1.2); mmove(470, 960, go + 2.3, 1.3); mmove(POST, PTOP, stop - .7, 1.0, "power2.inOut"); mlook(-4, go + .5, 5)
    # ===== 4 PLOP: scroll stops, happy hop, the lemon pops off
    mv("#pgolu", GX1, stop - 1.3, 1.35)
    tr = hop + .16
    ghop(hop, 46); trunk(-44, hop, .15); happy(hop - .1, tr + .12)
    tl(f'tl.set("#g-lem",{{opacity:0}},{f(tr)}); tl.set("#flyL",{{opacity:1}},{f(tr)});')
    A, Bp, C1, R1 = (LEM0[0], LEM0[1] - 30), (655, 1797), (612, 1797), (565, 1800)   # spoon, 1st ground hit, 2nd, rest
    t1 = plop; d1 = t1 - tr; d2 = .34; d3 = .2; d4 = .6
    def par(t, ta, d, P, Q, h):
        u = min(1, max(0, (t - ta) / d)); return P[0] + (Q[0] - P[0]) * u, P[1] + (Q[1] - P[1]) * u - 4 * h * u * (1 - u)
    def lem(t):
        if t < t1: x, y = par(t, tr, d1, A, Bp, 300); r = 540 * (t - tr) / d1
        elif t < t1 + d2: x, y = par(t, t1, d2, Bp, C1, 70); r = 540 - 160 * (t - t1) / d2
        elif t < t1 + d2 + d3: x, y = par(t, t1 + d2, d3, C1, (590, 1798), 22); r = 380 - 60 * (t - t1 - d2) / d3
        else:
            u = min(1, (t - t1 - d2 - d3) / d4); u = 1 - (1 - u) ** 2; x, y = 590 + (R1[0] - 590) * u, 1798 + 2 * u; r = 320 - 320 * u
        sq = 1 - .22 * math.exp(-((t - t1) / .035) ** 2)
        return f"translate({x:.1f},{y:.1f}) rotate({r:.0f}) scale({.74/ math.sqrt(sq):.3f},{.74*sq:.3f})"
    fr("#flyL", tr, t1 + d2 + d3 + d4 + .05, lem)
    look(16, tr + .12, -34); look(14, tr + .45, -10); look(14, plop - .1, 24); look(10, plop + .7, 26)
    trunk(-12, tr + .2, .3); ears(-16, 16, tr + .1, .2); ears(0, 0, plop + .1)
    tl(f'tl.to("#g-smile",{{opacity:0,duration:.08}},{f(tr+.1)}); tl.to("#g-frown",{{opacity:1,duration:.08}},{f(tr+.1)}); tl.to("#g-brow",{{y:-14,duration:.12}},{f(tr+.1)}); tl.to("#g-brow",{{y:0,duration:.3}},{f(plop+.2)});')
    card("wPlop", plop + .02, plop + 1.0, False)
    klook(10, tr + .2, -6)
    # ===== 5 CHINTU walks through the ribbon
    cr = T["cross"]
    jog("#hopB", "#wadB", stop + .1, stop + .6, 10, 2, .25)
    mv("#pchi", 150, stop, .6); mv("#pchi", CX1, cr - 1.25, 1.75, "sine.inOut"); jog("#hopB", "#wadB", cr - 1.2, cr + .45, 14, 3, .25); wob("#c-lemr", cr - 1.2, cr + .5, 8, .5)
    rx = [f"M{POST},1330 Q{(POST+FPOST)/2+o},1500 {FPOST},1612" for o in (0, 60)]
    tl(f'tl.to("#ribp",{{attr:{{d:"{rx[1]}"}},duration:.18,ease:"power1.in"}},{f(cr-.08)}); tl.to("#ribp",{{attr:{{d:"M{POST},1330 Q{POST+70},1420 {POST+20},1560"}},duration:.35,ease:"back.out(2)"}},{f(cr+.1)});')
    sparkle_at(1, cr + .15)
    look(26, cr - .4, 2); mtalk("m2"); mlook(4, cr, 5); card("wWin", CUE["m2"], END("m2") + .2, False)
    karm("B", "L", 118, cr + .35); karm("B", "L", 0, cr + 1.3, .3); khop("B", cr + .6)
    # ===== 6 FEELING
    sd = T["sad"]
    for s, x in (("#bg", -PAN - SH), ("#fin", -SH), ("#finb", -SH), ("#pgolu", GX2), ("#pchi", CX2), ("#pmithu", POST - SH), ("#lshift", -SH)): mv(s, x, sd - .25, .8)
    camto(sd - .25, 1.4, 0, -768, .9); tl(f'tl.to("#tint",{{opacity:.17,duration:.6}},{f(sd-.2)});')
    gface("sad", sd - .3); ears(-22, 22, sd - .2, .5); look(6, sd - .1, 22); trunk(6, sd - .1, .5, "power2.inOut"); garm("R", -8, sd - .25, .5, "power2.inOut")
    tl(f'tl.to("#gsq",{{scaleY:.95,scaleX:1.02,svgOrigin:"0 0",duration:.5,ease:"power2.inOut"}},{f(sd-.1)});')
    tl(f'tl.set("#pbun",{{x:-140}},{f(sd-.2)}); tl.set("#b-armR",{{rotation:0}},{f(sd-.2)}); tl.set("#b-spoon",{{opacity:0}},{f(sd-.2)});')
    mv("#pbun", BX2, T["bin"], .9, "power2.out"); jog("#hopN", "#wadN", T["bin"], T["bin"] + .85, 10, 3, .22); blook(10, T["bin"], -4)
    tl(f'tl.to("#b-earL",{{rotation:-14,duration:.4}},{f(CUE["b2"])}); tl.to("#b-earR",{{rotation:12,duration:.4}},{f(CUE["b2"]+.05)}); tl.to("#b-earL,#b-earR",{{rotation:0,duration:.4}},{f(T["breathe"]+.9)});')
    tl(f'tl.to("#hopN",{{rotation:5,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(CUE["b2"]-.1)}); tl.to("#hopN",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(END("b3"))});')
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(T["bin"])}); tl.set("#b-sad",{{opacity:1}},{f(T["bin"])}); tl.set("#b-smile",{{opacity:1}},{f(T["breathe"]+1.0)}); tl.set("#b-sad",{{opacity:0}},{f(T["breathe"]+1.0)});')
    look(-24, CUE["b2"] + .2, 8); card("wSad", CUE["b2"] + .35, END("m1") + .1, False)
    look(0, CUE["g4"], 16); g_nod(CUE["g4"] + .15); look(-20, END("g4"), 8)
    tl(f'tl.to("#m-head",{{rotation:14,svgOrigin:"18 -140",duration:.35,ease:"sine.inOut"}},{f(CUE["m1"])}); tl.to("#m-head",{{rotation:0,svgOrigin:"18 -140",duration:.35}},{f(END("m1")+.1)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.14,yoyo:true,repeat:{2*int(D["m1"]/.28)-1}}},{f(CUE["m1"])});')
    card("wOk", CUE["b3"], CUE["b4"] - .02, False); barm("R", -108, CUE["b3"], .25); barm("R", -20, END("b3") + .1, .3)
    card("wBr", CUE["b4"], T["breathe"] + 1.55, False)
    br = T["breathe"]; blook(0, br); look(0, br, -4)
    for s, k in (("#gsq", 1.055), ("#wadN", 1.06)):
        tl(f'tl.to("{s}",{{scaleY:{k},scaleX:1.03,svgOrigin:"0 0",duration:.75,ease:"sine.inOut"}},{f(br)}); tl.to("{s}",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.75,ease:"sine.inOut"}},{f(br+.8)});')
    tl(f'tl.to("#g-ear",{{rotation:-4,duration:.8}},{f(br)}); tl.to("#g-ear2",{{rotation:4,duration:.8}},{f(br)}); tl.to("#tint",{{opacity:0,duration:.9}},{f(br+.6)});')
    tl(f'tl.fromTo("#puff",{{attr:{{transform:"translate(480,1600) scale(.3)"}},opacity:0}},{{attr:{{transform:"translate(540,1570) scale(1.1)"}},opacity:.8,duration:.45,immediateRender:false}},{f(br+.85)}); tl.to("#puff",{{opacity:0,duration:.35}},{f(br+1.3)});')
    tl(f'tl.to("#g-worry",{{opacity:0,duration:.3}},{f(br+.9)}); tl.to("#g-brow",{{opacity:1,duration:.3}},{f(br+.9)}); tl.to("#g-frown",{{opacity:0,duration:.2}},{f(br+1.1)}); tl.to("#g-smile",{{opacity:1,duration:.2}},{f(br+1.1)});')
    # ===== 7 VIEWER
    ak = T["ask"]
    look(0, ak - .1, 4); trunk(-20, ak, .3); card("wYou", ak, T["cheer"] - .05, False); blook(6, ak, 0)
    tl(f'tl.fromTo("#wYou .q",{{scale:1}},{{scale:1.3,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(T["p0"]+.1)});')
    tl(f'tl.to("#lean",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"sine.inOut"}},{f(T["p0"])}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["cheer"]-.2)});')
    # ===== 8 CHEER: Golu's own choice
    ch = T["cheer"]
    tl(f'tl.set("#ppari",{{x:-150}},{f(ak)}); tl.set("#p-flag",{{opacity:0}},{f(ak)}); tl.set("#kA-armL",{{rotation:0}},{f(ak)});')
    camto(ch - .35, 1.0, 0, 0, .7); mv("#ppari", PX2, ch - .5, 1.1, "power2.out"); jog("#hopA", "#wadA", ch - .5, ch + .5, 12, 3, .22)
    look(28, ch - .1, -4); tl(f'tl.to("#gsq",{{scaleY:.95,svgOrigin:"0 0",duration:.15}},{f(ch-.2)}); tl.to("#gsq",{{scaleY:1,svgOrigin:"0 0",duration:.2,ease:"back.out(2)"}},{f(ch-.05)});')
    garm("L", 112, ch + .05); tl(f'tl.to("#g-armL",{{rotation:88,svgOrigin:"-128 -226",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(ch+.35)});'); garm("L", 0, ch + 1.6, .3, "power2.inOut")
    garm("R", -50, ch + .05); tl(f'tl.to("#g-armR",{{rotation:-66,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(ch+.35)});'); garm("R", -8, ch + 1.7, .35, "power2.inOut")
    trunk(-46, ch, .25); trunk(-20, ch + 1.5, .3); happy(ch + .5, END("g5")); ghop(ch + .9, 24)
    card("wWell", ch, END("m3") + .02, False); mtalk("m3"); klook(-10, ch)
    khop("B", ch + .6, 34); karm("B", "L", 118, ch + .55); karm("B", "L", 0, ch + 1.6, .3); barm("L", 120, CUE["m3"], .2); barm("R", -108, CUE["m3"] + .06, .2); barm("L", 0, END("m3"), .3); barm("R", 0, END("m3") + .05, .3); bhappy(CUE["m3"], END("m3")); blook(14, ch)
    ktalk("k1"); card("wToo", CUE["k1"], END("k1") + .22, False); karm("B", "L", 80, CUE["k1"]); karm("B", "L", 0, END("k1"), .3); karm("A", "L", 70, CUE["k1"] + .08); karm("A", "L", 0, END("k1") + .05, .3); look(26, CUE["k1"], 0); happy(CUE["k1"] + .5, END("k1") + .3)
    # ribbon -> Mithu's 33rd hat
    r0, ht = T["rib"], T["hat"]; px = POST - SH
    tl(f'tl.to("#ribp",{{opacity:0,duration:.1}},{f(r0)}); tl.set("#flyR",{{opacity:1}},{f(r0)}); tl.set("#flyR",{{opacity:0}},{f(ht)}); tl.set("#m-hat",{{opacity:1}},{f(ht)});')
    Q, HT = (px + 12, 1322), (px + 14 * MS, PTOP - 270 * MS)
    def rb(a, b, P, Z, sx):
        def g(t):
            u = min(1, max(0, (t - a) / (b - a))); x = P[0] + (Z[0] - P[0]) * u + sx * math.sin(math.pi * u); y = P[1] + (Z[1] - P[1]) * u - 190 * math.sin(math.pi * u) * u
            return f"translate({x:.1f},{y:.1f}) rotate({28*math.sin(u*9):.0f}) scale({1.15*MS:.2f})"
        return g
    fr("#flyR", r0, ht, rb(r0, ht, Q, HT, -80))
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht)});'); sparkle_at(2, ht)
    look(20, r0 + .1, -30); blook(14, r0 + .1, -20); klook(0, r0 + .1, -12); mtalk("m4"); card("wHat", ht + .02, END("m4") + .1, False); happy(CUE["m4"] + .4, END("m4")); klook(0, END("m4"))
    # ===== 9 LESSON
    ls = T["lesson"]; look(0, ls - .1, 2); blook(4, ls)
    card("wLose", ls, END("k3") + .04, False); garm("L", 60, ls, .3); garm("L", 0, END("g6") + .1, .3, "power2.inOut")
    ktalk("k2"); t = CUE["k2"]
    khop("A", t); khop("B", t + .08); b_hop(t + .04, 40); ghop(t + .12, 26); karm("A", "L", 98, t); karm("A", "R", -98, t + .05); karm("B", "L", 118, t + .08); karm("A", "L", 0, END("k2"), .3); karm("A", "R", 0, END("k2") + .05, .3); karm("B", "L", 0, END("k2") + .08, .3); happy(t, END("k2")); bhappy(t, END("k2"))
    tl(f'tl.fromTo("#wLose .en",{{scale:1}},{{scale:1.08,duration:.2,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["k3"]+.1)});'); mtalk("k3")
    fn = T["fun"]; card("wFun", fn, T["again"] - .06, False)
    for i in range(26):
        x = 60 + (i * 137) % 960; dl = (i * 53 % 40) / 100
        tl(f'tl.set("#cf{i}",{{opacity:1}},{f(fn+dl)}); tl.fromTo("#cf{i}",{{y:0,rotation:0}},{{y:{1250+i*9%160},rotation:{300+i*40%500},duration:{1.7+(i%5)*.15:.2f},ease:"none",immediateRender:false}},{f(fn+dl)}); tl.to("#cf{i}",{{opacity:0,duration:.25}},{f(fn+dl+1.5)});')
    for k in range(2):
        t = fn + .1 + k * .5; khop("A", t + .02); khop("B", t + .1); b_hop(t + .06, 44); ghop(t, 30)
    happy(fn + .05, END("g7") + .15); bhappy(fn + .05, END("g7") + .1); garm("L", 112, fn, .2); garm("L", 0, END("g7"), .3, "power2.inOut")
    # ===== 10 AGAIN: lemon back on the spoon, ribbon back to the post, whip-pan to the start
    ag, wp = T["again"], T["whip"]
    garm("R", -50, ag - .1, .3); look(24, ag, 10)
    L1 = gl(BOWL[0], BOWL[1], GX2); ta, tb = ag + .2, ag + .7
    def lback(t):
        u = min(1, max(0, (t - ta) / (tb - ta))); x = R1[0] + (L1[0] + SH - R1[0]) * u; y = 1800 + (L1[1] - 1800) * u - 4 * 170 * u * (1 - u)
        return f"translate({x:.1f},{y:.1f}) rotate({360*u:.0f}) scale(.74)"
    fr("#flyL", ta, tb, lback); tl(f'tl.set("#flyL",{{opacity:0}},{f(tb)}); tl.set("#g-lem",{{opacity:1}},{f(tb)});'); wob("#g-lemr", tb, wp, 14, .4); ghop(tb, 12)
    card("wAgain", ag, wp - .02, False); ktalk("k4"); happy(CUE["k4"] + .2, wp - .1)
    karm("A", "R", -98, CUE["k4"]); karm("A", "R", 0, wp, .2); khop("A", CUE["k4"] + .05); khop("B", CUE["k4"] + .15); b_hop(CUE["k4"] + .1, 36)
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(wp-.45)}); tl.set("#flyR",{{opacity:1}},{f(wp-.45)}); tl.set("#flyR",{{opacity:0}},{f(wp)}); tl.set("#ribp",{{opacity:1,attr:{{d:"{rx[0]}"}}}},{f(wp)});')
    tl(f'tl.to("#m-all",{{rotation:20,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(wp-.6)});')
    fr("#flyR", wp - .45, wp, rb(wp - .45, wp, HT, Q, 80))
    e = "power3.inOut"; dw = .5
    mv("#bg", 0, wp, dw, e); mv("#fin", PAN, wp, dw, e); mv("#finb", PAN, wp, dw, e); mv("#pgolu", GX0, wp, dw, e); mv("#pchi", CX0, wp, dw, e); mv("#pbun", BX0, wp, dw, e); mv("#ppari", PX0, wp, dw, e); tl(f'tl.to("#pmithu",{{x:{MB[0]},y:{MB[1]},duration:{dw},ease:"{e}"}},{f(wp)});')
    tl(f'tl.set("#lshift",{{x:0}},{f(wp)}); tl.set("#b-spoon,#b-lem",{{opacity:1}},{f(wp+.2)}); tl.set("#p-flag",{{opacity:1}},{f(wp+.2)}); tl.to("#b-armR",{{rotation:-60,svgOrigin:"60 -148",duration:.2}},{f(wp+.1)}); tl.to("#kA-armL",{{rotation:118,svgOrigin:"-62 -230",duration:.2}},{f(wp+.2)});')
    tl(f'tl.fromTo("#whip",{{opacity:0,x:-900}},{{opacity:.75,x:200,duration:.25,ease:"none",immediateRender:false}},{f(wp+.05)}); tl.to("#whip",{{opacity:0,x:900,duration:.2,ease:"none"}},{f(wp+.3)});')
    camto(DUR - .58, 1.5, -510, -960, .55); word_in("wHook", DUR - .4, False); gface("sad", DUR - .3)
    tl(f'tl.to("#g-lemr",{{rotation:-16,svgOrigin:"0 0",duration:.4,ease:"sine.inOut"}},{f(DUR-.42)}); tl.to("#lean",{{rotation:3,svgOrigin:"0 0",duration:.4,ease:"sine.inOut"}},{f(DUR-.42)}); tl.to("#gwrap .pup",{{x:20,y:10,duration:.2}},{f(DUR-.35)});')
    t = 3.5
    while t < DUR - 1:
        for s, o in (("#gwrap .pup", 0), (".mpup", 1.9), (".bpup", 1.3), ("#kidA .kpup", .7), ("#kidB .kpup", 2.4)):
            tl(f'tl.to("{s}",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+o)});')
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


# ---------------- set: long courtyard strip ----------------
W = 3300
def strip():
    def win(x):
        wx, wy, ww, wh = x - 75, 985, 150, 230
        return (f'<rect x="{wx-12}" y="{wy-12}" width="{ww+24}" height="{wh+24}" rx="14" fill="#a8693a"/><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="8" fill="url(#gGlass)"/>'
                f'<path d="M{wx+22},{wy+40} l46,-26 M{wx+30},{wy+82} l56,-32" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".7"/>'
                f'<rect x="{wx-62}" y="{wy-12}" width="44" height="{wh+24}" rx="10" fill="url(#gShutter)"/><rect x="{wx+ww+18}" y="{wy-12}" width="44" height="{wh+24}" rx="10" fill="url(#gShutter)"/>'
                f'<rect x="{wx-22}" y="{wy+wh+10}" width="{ww+44}" height="18" rx="8" fill="#c98a4e"/>')
    def board(x): return (f'<g transform="translate({x},1010)"><rect x="-190" y="-52" width="380" height="104" rx="20" fill="#a8693a"/><rect x="-178" y="-41" width="356" height="82" rx="14" fill="url(#gBoard)"/>'
             '<text x="0" y="17" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="50" fill="#ffffff">आंगनवाड़ी</text></g>')
    def tree(x): return (f'<g transform="translate({x},0)"><path d="M40,1560 Q70,1300 60,1000 L150,1000 Q130,1300 170,1560Z" fill="url(#gTrunkT)"/><path d="M130,1110 Q220,1080 330,1072" stroke="#8a5a30" stroke-width="30" fill="none" stroke-linecap="round"/><g class="canopy">'
             + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="url(#gCanopy)"/>' for a, b, r in ((60, 860, 150), (210, 800, 140), (330, 880, 110), (120, 960, 130), (250, 960, 110), (-20, 960, 120)))
             + "".join(f'<ellipse cx="{a}" cy="{b}" rx="34" ry="16" fill="#e6ffb0" opacity=".35" transform="rotate(-20 {a} {b})"/>' for a, b in ((40, 790), (200, 740), (310, 840))) + '</g></g>')
    def paint(x):
        w = ""
        for k, (dx, dy, c) in enumerate(((-110, 30, "#ff8fb8"), (0, -10, "#ffc94a"), (110, 30, "#7fb8ff"))):
            w += f'<path d="M{x+dx},{1150+dy} q6,50 0,110" stroke="#7cc47a" stroke-width="9" fill="none" stroke-linecap="round"/>' + "".join(f'<circle cx="{x+dx+24*math.cos(a*math.pi*2/5):.0f}" cy="{1150+dy+24*math.sin(a*math.pi*2/5):.0f}" r="18" fill="{c}"/>' for a in range(5)) + f'<circle cx="{x+dx}" cy="{1150+dy}" r="14" fill="#fff8e0"/>'
        return f'<g opacity=".7">{w}</g>'
    cols = ["#ff7a00", "#2f8cff", "#ff5fa2", "#22b84a", "#ffc51c", "#8e24aa"]
    bunt = ""
    for s in range(-1, 6):                       # bunting swags over the wall
        x0 = 130 + s * 600
        bunt += f'<path d="M{x0},770 Q{x0+300},900 {x0+600},770" stroke="#f3ead6" stroke-width="6" fill="none"/>'
        for k in range(1, 10):
            u = k / 10; x = x0 + 600 * u; y = 770 + 4 * 65 * u * (1 - u)
            bunt += f'<path d="M{x-25:.0f},{y:.0f} L{x+25:.0f},{y:.0f} L{x:.0f},{y+54:.0f}Z" fill="{cols[(k+s)%6]}"/><path d="M{x-25:.0f},{y:.0f} L{x+25:.0f},{y:.0f} l-5,10 h-40Z" fill="#fff" opacity=".35"/>'
        bunt += f'<rect x="{x0-8}" y="750" width="16" height="110" rx="8" fill="#b57c48"/>'
    pots = "".join(f'<g transform="translate({x},1520)"><path d="M-34,0 L34,0 L26,58 L-26,58Z" fill="#d0703a"/><rect x="-38" y="-8" width="76" height="14" rx="6" fill="#e2805a"/><circle cx="-14" cy="-26" r="22" fill="url(#gCanopy)"/><circle cx="14" cy="-30" r="24" fill="url(#gCanopy)"/><circle cx="0" cy="-44" r="11" fill="{c}"/></g>'
                   for x, c in ((470, "#ff5a5f"), (1180, "#ffc51c"), (1640, "#ff5fa2"), (1960, "#ff7a00"), (3230, "#ffc51c")))
    s = (f'<rect x="-200" y="880" width="{W+200}" height="580" fill="url(#gSchool)"/><rect x="-200" y="848" width="{W+200}" height="48" fill="url(#gRoofS)"/><rect x="-200" y="886" width="{W+200}" height="10" fill="#a8443a" opacity=".5"/>'
         + paint(600) + win(930) + board(1330) + win(1900) + paint(2250) + win(2560) + win(2960)
         + f'<rect x="-200" y="1410" width="{W+200}" height="52" fill="url(#gBrick)"/>' + "".join(f'<path d="M{x},1410 v52" stroke="#a8443a" stroke-width="3" opacity=".5"/>' for x in range(-190, W, 60)) + f'<path d="M-200,1436 H{W}" stroke="#a8443a" stroke-width="3" opacity=".5"/>'
         + bunt + f'<rect x="-200" y="1460" width="{W+200}" height="560" fill="url(#gYard)"/>'
         + f'<path d="M-200,1590 H{W}" stroke="#ffffff" stroke-width="10" stroke-dasharray="70 46" opacity=".8"/><path d="M-200,1842 H{W}" stroke="#ffffff" stroke-width="14" stroke-dasharray="90 56" opacity=".85"/>'
         + "".join(f'<ellipse cx="{(i*157)%W}" cy="{1500+(i*71)%400}" rx="{6+(i%3)*3}" ry="3" fill="#c99a5e" opacity=".45"/>' for i in range(90))
         + pots + tree(0) + tree(1520))
    s += '<path d="M690,1592 L760,1592 L860,1842 L778,1842Z" fill="#ffffff" opacity=".92"/>' + "".join(f'<path d="M{690+i*25*1.0+0:.0f},{1592+i*62.5:.0f} l36,0 l12,31 l-36,0Z" fill="#ff5a5f" opacity=".85"/>' for i in range(4))
    return s
def finish_back():
    x = POST
    return (f'<ellipse cx="{x}" cy="1564" rx="40" ry="9" fill="#5a3a2a" opacity=".22"/><rect x="{x-12}" y="{PTOP}" width="24" height="384" rx="10" fill="#fff8f0"/>'
            + "".join(f'<rect x="{x-12}" y="{PTOP+20+k*72}" width="24" height="36" fill="#ff5a5f"/>' for k in range(5)) + f'<circle cx="{x}" cy="{PTOP}" r="20" fill="url(#gBell)"/>'
            f'<path d="M{x+12},{PTOP+34} h216 l-34,56 l34,56 h-216Z" fill="#187a3c"/><text x="{x+100}" y="{PTOP+88}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="46" fill="#fff">फिनिश</text><text x="{x+100}" y="{PTOP+132}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="38" fill="#fff">Finish</text>')
def finish_front():
    x = FPOST
    return (f'<path id="ribp" d="M{POST},1330 Q{(POST+x)/2},1500 {x},1612" stroke="#ff3b47" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{x}" cy="1822" rx="34" ry="8" fill="#5a3a2a" opacity=".22"/><rect x="{x-11}" y="1600" width="22" height="222" rx="10" fill="#fff8f0"/>' + "".join(f'<rect x="{x-11}" y="{1620+k*64}" width="22" height="32" fill="#ff5a5f"/>' for k in range(3)) + f'<circle cx="{x}" cy="1598" r="16" fill="url(#gBell)"/>')
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'

def html():
    build()
    rays = "".join(f'<path d="M0,-100 L11,-128 L-11,-128Z" fill="#fff0c8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sh = lambda rx, y=4: f'<ellipse cx="0" cy="{y}" rx="{rx}" ry="{rx*.15:.0f}" fill="#5a3a2a" opacity=".22"/>'
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g></g>'
    golu = f'<g id="pgolu"><g transform="translate(0,{GY}) scale({GS})">{sh(200,8)}<g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g></g>'
    def kid(p, k, y, s, art): return f'<g id="{p}"><g transform="translate(0,{y}) scale({s})">{sh(120,6)}<g id="hop{k}"><g id="wad{k}">{art}</g></g></g></g>'
    bunny = f'<g id="pbun"><g transform="translate(0,{BY}) scale({BS})">{sh(110,6)}<g id="rbunny"><g id="hopN"><g id="wadN"><g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>'
    cols = ["#ff5a5f", "#ffc51c", "#2f8cff", "#22b84a", "#ff7a00", "#8e24aa"]
    conf = "".join(f'<g transform="translate({60+(i*137)%960},560)"><rect id="cf{i}" class="conf" x="-17" y="-11" width="{34 if i%3 else 22}" height="22" rx="{3 if i%3 else 7}" fill="{cols[i%6]}"/></g>' for i in range(26))
    svg = f"""<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}</defs>
<rect y="-100" width="1080" height="2120" fill="url(#gSky)"/>
<g transform="translate(930,700) scale(.5)"><circle r="230" fill="url(#gHalo)"/><g>{rays}</g><circle r="86" fill="url(#gSunG)"/><ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/></g>
<g id="cl0">{cloud("cl0i", 560, 700, .7)}</g><g id="cl1">{cloud("cl1i", 250, 650, .5)}</g>
<g id="bg">{strip()}</g>
<g id="finb">{finish_back()}</g>
{mithu}
{kid("ppari", "A", PY, PS, ka)}
{kid("pchi", "B", KY, KS, kb)}
<g id="streak" opacity="0">{"".join(f'<path d="M{120+i*30},{1500+i*50} h{520-i*60}" stroke="#fff" stroke-width="{12-i*2}" stroke-linecap="round"/>' for i in range(4))}</g>
{bunny}
{"".join(f'<g id="du{k}" opacity="0"><circle r="26" fill="#fff3d8"/><circle cx="26" cy="8" r="18" fill="#fff3d8"/></g>' for k in range(4))}
{golu}
<g id="fin">{finish_front()}</g>
<g id="lshift"><g id="flyL" transform="translate(0,0)">{lemon()}</g></g>
<g id="flyB" transform="translate(0,0)">{lemon(44)}</g><g id="flyR" transform="translate(0,0)">{bow()}</g>
<g id="puff" opacity="0"><circle r="30" fill="#fff" opacity=".9"/><circle cx="32" cy="-12" r="22" fill="#fff" opacity=".8"/><circle cx="56" cy="-26" r="14" fill="#fff" opacity=".7"/></g>
<rect id="tint" y="-100" width="1080" height="2120" fill="#3f51b5"/>
{sparkle("sp1", 900, 1480, .9)}{sparkle("sp2", POST-SH, PTOP-190, .8)}{conf}
<g id="whip" opacity="0">{"".join(f'<rect x="{(i*211)%700-100}" y="{780+i*95}" width="{760-(i%3)*160}" height="{10+(i%3)*8}" rx="10" fill="#fff" opacity=".7"/>' for i in range(11))}</g>
</svg>"""
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#d8efff}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:30px;width:840px;top:410px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:64px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word .q{display:inline-block;color:#6a1fc2}
.ico{width:96px;height:96px;vertical-align:-12px;margin-right:18px}
.ico.wide{width:130px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#recap{position:absolute;top:410px;left:40px;width:860px;display:flex;justify-content:space-between}
.pill{width:272px;background:rgba(255,246,232,.95);border-radius:40px;text-align:center;padding:10px 8px 12px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.pill .pic .ico{width:84px;height:84px;margin:0}
.pill .pic .ico.wide{width:116px}
.pill .phi{font-size:66px;font-weight:800;line-height:1.15;-webkit-text-stroke:10px #fff;paint-order:stroke fill}
.pill .pen{font-size:44px;font-weight:800;color:#1565c0;line-height:1.05;-webkit-text-stroke:8px #fff;paint-order:stroke fill}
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
