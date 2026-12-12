"""Golu & Dost Ep 32 — गोलू के आकार #2: तारा, दिल, आयत | Golu's Shapes #2: Star, Heart, Rectangle (soft-3D glossy).
Set: the आंगनवाड़ी school COURTYARD (Ep24) on a misty winter morning, "shape day": a paper garland बंदनवार with a yellow STAR,
a green RECTANGLE and a pink HEART. Hook: the star slips and lands on Golu's trunk ("तारा मेरी नाक पर!"). Star (5 points counted),
heart (breeze → Mithu's hat #25, viewer answers), rectangle (Bunny waits "मेरी बारी?"; long/short sides; like a window), recap, bye, loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json, golu_rig_ep20.py, mithu_src.txt, bunny_v2.svg.txt next to this file
and <proj>/assets/lips.json)"""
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
    rg("gStarP", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "35%", "70%"),
    rg("gHeartP", [(0, "#ffb3c8"), (.55, "#ff4d6d"), (1, "#d81b45")], "38%", "30%", "75%"),
    rg("gRectP", [(0, "#b8f5c0"), (.55, "#45b866"), (1, "#25864a")], "35%", "30%", "80%"),
    rg("gShowGlow", [(0, "#fffbe6ee"), (.6, "#fff6d066"), (1, "#fff6d000")], "50%", "50%", "50%"),
    lg("gSky", [(0, "#a9d8f5"), (.7, "#d8efff"), (1, "#eef8ff")]),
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

# ---- layout (screen coords; no world zoom)
GX, GY, GS = 420, 1722, .76
KS = .6
PARI, CHINTU = (130, 1716), (912, 1718)
BUN = (735, 1648); BS = .55                      # Bunny on a low wooden stool
MI = (268, 1062); MS = .7                        # Mithu on the neem branch, facing right
HAT_W = (MI[0] + 14 * MS, MI[1] - 258 * MS)      # Mithu's crown (heart hat)
SHOW = (540, 910)                                # big-shape showcase centre
SSC = 1.8                                        # showcase scale for flying shapes
RSHOW, RSC = (625, 910), 1.6                     # rectangle showcase (clear of Mithu)
def gp(x, y): return (GX + GS * x, GY + GS * y)
def garl_y(x):                                   # garland string: quadratic from (150,1090) via (600,1250) to (1100,1090)
    # param t from x (x(t) = (1-t)^2*150 + 2(1-t)t*600 + t^2*1100 -> solve numerically)
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2; xm = (1-m)**2*150 + 2*(1-m)*m*600 + m*m*1100
        lo, hi = (m, hi) if xm < x else (lo, m)
    m = (lo + hi) / 2
    return (1-m)**2*1000 + 2*(1-m)*m*1120 + m*m*1000
HANG = {"star": 392, "rect": 615, "heart": 812}
HP = {k: (x, garl_y(x) + 70) for k, x in HANG.items()}   # hanging centre of each shape (thread 70 long... centre below string)
# trunk tip (trunk-local 40,-238) at the rest rotation -30 about (0,-352)
def tip_screen(rot=-30, lx=132, ly=-300):
    a = math.radians(rot); vx, vy = lx, ly + 352
    return gp(vx * math.cos(a) - vy * math.sin(a), -352 + vx * math.sin(a) + vy * math.cos(a))
TIP = tip_screen(22)
WIN = (800, 965, 150, 250)                       # right window glass x-centre, top, w, h

# ---- paper shapes (local, centred at 0,0)
def star_path(R=100, r=44, n=5):
    pts = []
    for i in range(2 * n):
        a = math.radians(-90 + i * 180 / n); rr = R if i % 2 == 0 else r
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
STAR_TIPS = [(100 * math.cos(math.radians(-90 + i * 72)), 100 * math.sin(math.radians(-90 + i * 72))) for i in range(5)]
HEART_D = "M0,86 C-40,56 -104,14 -104,-30 C-104,-70 -72,-92 -44,-92 C-22,-92 -6,-80 0,-62 C6,-80 22,-92 44,-92 C72,-92 104,-70 104,-30 C104,14 40,56 0,86Z"
def star_art(loop=True):
    return ((f'<path d="M0,-100 v-58" stroke="#f6efe0" stroke-width="4"/><circle cy="-160" r="7" fill="none" stroke="#f6efe0" stroke-width="4"/>' if loop else '') +
            f'<path d="{star_path()}" fill="url(#gStarP)" stroke="#fff6d8" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="{star_path(70, 30)}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" opacity=".35"/>'
            '<ellipse cx="-26" cy="-34" rx="20" ry="9" fill="#ffffff" opacity=".6" transform="rotate(-30 -26 -34)"/>')
def heart_art(loop=True):
    return ((f'<path d="M0,-62 v-90" stroke="#f6efe0" stroke-width="4"/><circle cy="-154" r="7" fill="none" stroke="#f6efe0" stroke-width="4"/>' if loop else '') +
            f'<path d="{HEART_D}" fill="url(#gHeartP)" stroke="#ffe3ec" stroke-width="8" stroke-linejoin="round"/>'
            '<ellipse cx="-50" cy="-52" rx="24" ry="12" fill="#ffffff" opacity=".55" transform="rotate(-30 -50 -52)"/>')
RW, RH = 220, 110
def rect_art(loop=True, sides=False):
    s = ((f'<path d="M0,{-RH/2} v-100" stroke="#f6efe0" stroke-width="4"/><circle cy="{-RH/2-102}" r="7" fill="none" stroke="#f6efe0" stroke-width="4"/>' if loop else '') +
         f'<rect x="{-RW/2}" y="{-RH/2}" width="{RW}" height="{RH}" rx="5" fill="url(#gRectP)" stroke="#e8ffe8" stroke-width="8"/>'
         f'<rect x="{-RW/2+16}" y="{-RH/2+14}" width="70" height="14" rx="7" fill="#ffffff" opacity=".45"/>')
    if sides:
        s += (f'<g id="rLong" opacity="0"><rect x="{-RW/2-6}" y="{-RH/2-12}" width="{RW+12}" height="14" rx="7" fill="#ff7a00"/><rect x="{-RW/2-6}" y="{RH/2-2}" width="{RW+12}" height="14" rx="7" fill="#ff7a00"/>'
              f'<text x="0" y="{-RH/2-24}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#e65100" stroke="#fff" stroke-width="7" paint-order="stroke">लम्बी · long</text></g>'
              f'<g id="rShort" opacity="0"><rect x="{-RW/2-12}" y="{-RH/2-6}" width="14" height="{RH+12}" rx="7" fill="#1e64d0"/><rect x="{RW/2-2}" y="{-RH/2-6}" width="14" height="{RH+12}" rx="7" fill="#1e64d0"/>'
              f'<text x="0" y="{-RH/2-24}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#1e64d0" stroke="#fff" stroke-width="7" paint-order="stroke">छोटी · short</text></g>')
    return s
ICON = {"star": f'<svg viewBox="-112 -112 224 224" class="ico"><path d="{star_path()}" fill="url(#iS)" stroke="#e09000" stroke-width="6" stroke-linejoin="round"/><defs><linearGradient id="iS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#ffb300"/></linearGradient></defs></svg>',
        "heart": f'<svg viewBox="-112 -100 224 200" class="ico"><path d="{HEART_D}" fill="#ff4d6d" stroke="#c2185b" stroke-width="6"/></svg>',
        "rect": '<svg viewBox="-120 -66 240 132" class="ico wide"><rect x="-110" y="-55" width="220" height="110" rx="6" fill="#45b866" stroke="#25864a" stroke-width="8"/></svg>'}

WORDS = [
    ("wHook", "ये कौन सा आकार?", "Which shape?", "#6a1fc2", ""),
    ("wPts", "पाँच नोकें", "Five points", "#e65100", ""),
    ("wStar", "तारा", "Star", "#d88a00", "star"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", ""),
    ("wYou", "तुम बताओ! ❓", "You tell!", "#e65100", ""),
    ("wHeart", "दिल", "Heart", "#d81b45", "heart"),
    ("wThis", "और ये?", "And this one?", "#6a1fc2", ""),
    ("wTurn", "मेरी बारी?", "My turn?", "#c2185b", ""),
    ("wRect", "आयत", "Rectangle", "#25864a", "rect"),
    ("wWin", "जैसे खिड़की", "Like a window", "#1e64d0", ""),
    ("wWell", "शाबाश, बनी!", "Well done, Bunny!", "#c2185b", ""),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", ""),
]
RECAP = [("rc1", "तारा", "Star", "#d88a00", "star"), ("rc2", "दिल", "Heart", "#d81b45", "heart"), ("rc3", "आयत", "Rectangle", "#25864a", "rect")]
def overlays():
    w = '<div class="badge">गोलू के आकार #2 · Golu\'s Shapes</div>'
    for i, hi, en, hc, ic in WORDS:
        hi = hi.replace("❓", '<span class="q">?</span>')
        icon = ICON[ic] if ic else ""
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{icon}{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div id="recap">' + "".join(f'<div class="pill" id="{i}"><div class="pic">{ICON[ic]}</div><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c, ic in RECAP) + '</div>'
    return w

# Mithu's 25th hat: the paper HEART
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-262) rotate(-8)"><g id="m-hatb" transform="scale(.62)">{heart_art(False)}</g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
# Golu: small paper star on the OUTSIDE of the trunk tip
TIPSTAR = f'<g id="g-tipstar" opacity="0"><g transform="translate(132,-300) rotate(12) scale(.66)">{star_art(False)}</g></g>'
assert '<g id="g-trunk"' in GOLU
_i = GOLU.index('<g id="g-trunk"'); _j = GOLU.index('>', _i) + 1
# append the tip star at the END of the trunk group (drawn on top of the trunk): find the trunk group's closing tag
def _close(s, start):
    depth = 0; k = start
    while True:
        a = s.find('<g', k); b = s.find('</g>', k)
        if a != -1 and a < b: depth += 1; k = a + 2
        else:
            depth -= 1; k = b + 4
            if depth == 0: return b
_c = _close(GOLU, _i)
GOLU = GOLU[:_c] + TIPSTAR + GOLU[_c:]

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
def pop_in(sel, t, s=1.0, d=.32):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale({s})"}},duration:{d},ease:"back.out(1.8)",immediateRender:false}},{f(t)});')
def pop_out(sel, t, s=1.0, d=.22):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"scale({s})"}}}},{{attr:{{transform:"scale(0)"}},duration:{d},ease:"power2.in",immediateRender:false}},{f(t)});')
def you_tell(t0, t1):
    card("wYou", t0, t1)
    tl(f'tl.fromTo("#wYou .q",{{scale:1}},{{scale:1.3,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(t0+.3)});')
def look_up(t, instant=False):     # hook pose: Golu looks up at the garland star
    if instant:
        tl(f'tl.set("#gwrap .pup",{{x:12,y:-20}},{f(t)});'); return
    look(12, t, -20)

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#flyStar,#flyHeart,#flyRect",{opacity:0}); gsap.set("#winglow,#wLong,#wShort,#breeze",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#kA",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#kB",{{y:-6,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.to("#canopy",{{rotation:1.2,svgOrigin:"120 900",duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#bell",{{rotation:6,svgOrigin:"0 0",duration:1,yoyo:true,repeat:{int(DUR)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#mist",{{x:0}},{{x:-160,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:60,duration:{DUR},ease:"none"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-50,duration:{DUR},ease:"none"}},0);')
    for k in ("star", "heart", "rect"):
        tl(f'tl.to("#hsw_{k}",{{rotation:{4 if k != "rect" else 3},svgOrigin:"0 -150",duration:1.1,yoyo:true,repeat:{int(DUR/1.1)},ease:"sine.inOut"}},{.3 if k == "heart" else 0});')
    for k in range(int(DUR / 3)):
        t = 2.9 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK — frame 1: star mid-fall above Golu's trunk, Golu looks up, card on screen
    look_up(0, instant=True); tl('tl.set(".mpup",{x:16,y:10},0); tl.set(".bpup",{x:-16,y:-8},0); tl.set(".kpup",{x:6,y:-8},0);')
    tl('tl.set("#hs_star",{opacity:0},0);')
    lnd = T["land"]
    fall0 = (HP["star"][0] + 6, HP["star"][1] + 120)
    tl(f'tl.set("#flyStar",{{opacity:1}},0);')
    tl(f'tl.fromTo("#flyStar",{{attr:{{transform:"{tfr(*fall0, 18, 1.0)}"}}}},{{attr:{{transform:"{tfr(*TIP, 34, .66*GS)}"}},duration:{lnd},ease:"power2.in",immediateRender:false}},0);')
    tl(f'tl.set("#flyStar",{{opacity:0}},{f(lnd)}); tl.set("#g-tipstar",{{opacity:1}},{f(lnd)});')
    tl('tl.set("#wHook",{opacity:1,scale:.92},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    g_hop(lnd + .02, 30); trunk(22, lnd - .1, .14, "power2.out")
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-18,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(lnd)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:18,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(lnd+.05)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(lnd)});')
    sparkle_at(0, lnd); look(26, lnd + .1, -34)          # cross-eyed-ish look at his own trunk tip
    happy(CUE["h1"] + D["h1"] * .55, END("h1") + .15)
    word_out("wHook", END("h1") + .1)
    tl(f'tl.fromTo("#kA-head",{{rotation:-5}},{{rotation:5,svgOrigin:"0 -250",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(lnd+.4)}); tl.fromTo("#kB-head",{{rotation:5}},{{rotation:-5,svgOrigin:"0 -250",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(lnd+.5)});')
    mtalk("h2"); m_wing(CUE["h2"], 4); mlook(16, CUE["h2"], 18); bhappy(CUE["h2"], END("h2"))
    # ===== STAR: up to the showcase, 5 points counted
    su = T["starup"]
    tl(f'tl.set("#g-tipstar",{{opacity:0}},{f(su)});')
    trunk(-62, su - .1, .2); trunk(-30, su + .4, .3, "power2.inOut")
    fly("#flyStar", su, TIP, SHOW, 34, 0, .66 * GS, SSC, .55, mid=(500, 1080), hide=False)
    pop_in("#showglow", su + .3, 1.0, .4)
    look(14, su + .2, -44); blook(-24, su + .2, -40); mlook(26, su + .2, -10); klook(10, su + .2, -14)
    cam(su + .2, 1.05, 540, 1200, .6)
    card("wPts", CUE["s1"], END("s1") + .25)
    for j, tp in enumerate(T["pts"]):
        pop_in(f"#pt{j}", tp, 1.0, .25)
    card("wStar", CUE["s1b"], END("s3") + .1)
    happy(CUE["s1b"], END("s1b") + .2); g_hop(CUE["s1b"], 18)
    for j in range(5): pop_out(f"#pt{j}", CUE["s1b"] + .02 * j, 1.0, .18)
    sparkle_at(1, CUE["s1b"] + .05)
    mtalk("s2"); m_wing(CUE["s2"], 3)
    ktalk("s3"); kids_cheer(CUE["s3"], 1.0); bhappy(CUE["s3"], END("s3"))
    tl(f'tl.fromTo("#wStar .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["s3"]+.4)});')
    cam(T["starback"] - .1, 1.0, 540, 1200, .5)
    pop_out("#showglow", T["starback"], 1.0, .25)
    sb = T["starback"]
    fly("#flyStar", sb, SHOW, HP["star"], 0, 0, SSC, 1.0, .5, mid=(520, 980), hide=True, show=False)
    tl(f'tl.set("#hs_star",{{opacity:1}},{f(sb+.5)});')
    look(10, sb, -30)
    # ===== BREEZE: heart flips off the garland and lands on Mithu (hat #25)
    br = T["breeze"]; ht = T["hat"]
    tl(f'tl.fromTo("#breeze",{{opacity:0,x:120}},{{opacity:.9,x:-60,duration:.5,ease:"power1.out",immediateRender:false}},{f(br-.2)}); tl.to("#breeze",{{opacity:0,duration:.3}},{f(br+.3)});')
    tl(f'tl.fromTo("#hsw_heart",{{rotation:0}},{{rotation:18,svgOrigin:"0 -150",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(br-.15)});')
    tl(f'tl.set("#hs_heart",{{opacity:0}},{f(br)});')
    fly("#flyHeart", br, HP["heart"], HAT_W, 0, -8, 1.0, .62 * MS, ht - br, mid=(560, 900))
    tl(f'tl.fromTo("#flyHeart > g",{{rotation:-25}},{{rotation:25,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(br)});')
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(ht)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht)});')
    look(-30, br + .1, -36); blook(-30, br + .1, -30); klook(-8, br + .1, -14); mlook(6, br, -16)
    sparkle_at(2, ht)
    card("wHat", ht + .05, END("m1") + .1)
    mtalk("m1"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"] + .3, END("m1")); bhappy(CUE["m1"] + .3, END("m1"))
    # ===== HEART: big heart in the showcase, viewer answers
    hs = T["hshow"]
    pop_in("#showglow", hs, 1.0, .35); pop_in("#sh_heart", hs + .05, SSC * .9, .35)
    look(-26, hs, -30); trunk(-58, hs + .1, .3); trunk(-30, END("d1") - .1, .3, "power2.inOut")      # points up-left toward Mithu
    look(0, CUE["d1b"], 6); blook(-10, CUE["d1b"], -16)
    you_tell(T["p1"] - .55, T["rev1"] + .05)
    rv = T["rev1"]
    card("wHeart", rv, END("d4") + .15)
    ktalk("d2"); kids_cheer(rv, .9); sparkle_at(1, rv + .1); happy(rv, END("d2")); g_hop(rv + .05, 18); bhappy(rv, END("d2"))
    tl(f'tl.fromTo("#wHeart .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(rv+.6)});')
    mtalk("d3"); m_wing(CUE["d3"], 3)
    garm("L", -40, CUE["d4"], .25); garm("L", 0, END("d4") + .1, .3, "power2.inOut")          # mitten on the chest
    for bt in T["beat"]:
        tl(f'tl.fromTo("#sh_heart",{{attr:{{transform:"scale({SSC*.9})"}}}},{{attr:{{transform:"scale({SSC*1.02:.2f})"}},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(bt)});')
        tl(f'tl.fromTo("#m-hatb",{{attr:{{transform:"scale(.62)"}}}},{{attr:{{transform:"scale(.74)"}},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(bt+.05)});')
    happy(CUE["d4"] + .2, END("d4"))
    # ===== RECTANGLE: from the garland to the showcase; Bunny waits for her turn
    rc_ = T["rect"]
    pop_out("#sh_heart", rc_ - .15, SSC * .9, .2)
    tl(f'tl.set("#hs_rect",{{opacity:0}},{f(rc_)});')
    fly("#flyRect", rc_, HP["rect"], RSHOW, 0, 0, 1.0, RSC, .55, mid=(640, 1000), hide=False)
    look(16, rc_ + .1, -40); blook(-26, rc_ + .1, -36); mlook(26, rc_ + .1, -6); klook(8, rc_ + .1, -14)
    card("wThis", CUE["r1"], END("r1") + .2)
    card("wTurn", CUE["b1"], T["rev2"] + .02)
    barm("R", -120, CUE["b1"] - .1, .2); blook(-26, CUE["b1"], -4); look(26, CUE["b1"], 4)
    g_nod(T["p2"] + .1); g_nod(T["p2"] + .5)
    rv = T["rev2"]
    barm("R", 0, END("b2") + .2, .25)
    card("wRect", rv, END("m2") + .2)
    b_hop(rv, 36); bhappy(rv, END("b2") + .4); sparkle_at(1, rv + .05)
    ktalk("k3"); kids_cheer(CUE["k3"], .8)
    tl(f'tl.fromTo("#rLong",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(T["long"])}); tl.to("#rLong",{{opacity:0,duration:.2}},{f(T["short"]-.05)});')
    tl(f'tl.fromTo("#rShort",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(T["short"])}); tl.to("#rShort",{{opacity:0,duration:.2}},{f(T["win"]-.05)});')
    mtalk("m2"); m_wing(CUE["m2"], 3)
    # window = rectangle
    wn = T["win"]
    tl(f'tl.fromTo("#winglow",{{opacity:0}},{{opacity:1,duration:.2,immediateRender:false}},{f(wn)}); tl.to("#winglow",{{opacity:0,duration:.3}},{f(END("f1")+.2)});')
    tl(f'tl.fromTo("#wLong",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(wn+.3)}); tl.to("#wLong",{{opacity:0,duration:.15}},{f(wn+1.0)});')
    tl(f'tl.fromTo("#wShort",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(wn+1.0)}); tl.to("#wShort",{{opacity:0,duration:.2}},{f(END("f1")+.2)});')
    card("wWin", wn + .1, END("f1") + .15)
    look(30, wn, -26); trunk(-10, wn + .05, .3); trunk(-30, END("f1"), .3, "power2.inOut"); blook(18, wn, -26); klook(12, wn, -12)
    sparkle_at(4, wn + .3)
    rb = T["rectback"]
    fly("#flyRect", rb, RSHOW, HP["rect"], 0, 0, RSC, 1.0, .5, mid=(640, 1000), hide=True, show=False)
    tl(f'tl.set("#hs_rect",{{opacity:1}},{f(rb+.5)});')
    pop_out("#showglow", rb, 1.0, .25)
    card("wWell", CUE["g2"], END("g2") + .15)
    look(30, CUE["g2"], 6); blook(-30, CUE["g2"], 0); happy(CUE["g2"], END("g2")); garm("R", -110, CUE["g2"], .25); garm("R", 0, END("g2") + .1, .3, "power2.inOut")
    bunny_cheer(CUE["g2"] + .1, .7); b_hop(CUE["g2"] + .15, 30); bhappy(CUE["g2"], END("g2") + .2)
    # ===== RECAP
    rc = T["recap"]; dh = D["rc"] / 3; de = D["rk"] / 3
    look(0, rc, -10); blook(0, rc, -14); klook(0, rc, -10); mlook(14, rc, 0)
    for j, (i, *_x) in enumerate(RECAP):
        t = rc + .05 + j * dh
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.14,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["rk"] + .05 + j*de)});')
        tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.2}},{f(END("rk")+.25)});')
    for j, k in enumerate(("star", "heart", "rect")):
        tl(f'tl.fromTo("#hsw_{k}",{{y:0}},{{y:-22,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(rc+.05+j*dh)});')
    g_nod(rc + .1); ktalk("rk"); kids_cheer(CUE["rk"], 1.4); happy(CUE["rk"], END("rk")); bhappy(CUE["rk"], END("rk"))
    # ===== BYE + Mithu bows → heart back to the garland; loop
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .1)
    happy(by + .05, END("e1") + .2)
    tl(f'tl.to("#g-trunk",{{rotation:-62,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    barm("R", -120, by + .1, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    for k, dd in (("A", .1), ("B", .2)):
        tl(f'tl.to("#k{k}-armR",{{rotation:-118,svgOrigin:"62 -230",duration:.2,ease:"back.out(2)"}},{f(by+dd)}); tl.to("#k{k}-armR",{{rotation:-95,svgOrigin:"62 -230",duration:.15,yoyo:true,repeat:3}},{f(by+dd+.2)}); tl.to("#k{k}-armR",{{rotation:0,svgOrigin:"62 -230",duration:.25}},{f(by+dd+.9)});')
    mtalk("e2"); bb = T["bowback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bb)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bb+.25)});')
    fly("#flyHeart", bb + .25, HAT_W, HP["heart"], -8, 0, .62 * MS, 1.0, .7, mid=(560, 900))
    tl(f'tl.set("#hs_heart",{{opacity:1}},{f(bb+.95)});')
    look(-20, bb + .3, -30)
    lp = T["loop"]
    look_up(lp); blook(-16, lp, -8); mlook(16, lp, 10); klook(6, lp, -8)
    # star slips from the garland → frame 1
    tl(f'tl.fromTo("#hsw_star",{{rotation:0}},{{rotation:16,svgOrigin:"0 -150",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(DUR-.75)});')
    tl(f'tl.set("#hs_star",{{opacity:0}},{f(DUR-.45)});')
    tl(f'tl.set("#flyStar",{{opacity:1}},{f(DUR-.45)}); tl.fromTo("#flyStar",{{attr:{{transform:"{tfr(*HP["star"], 0, 1.0)}"}}}},{{attr:{{transform:"{tfr(*fall0, 18, 1.0)}"}},duration:.45,ease:"power2.in",immediateRender:false}},{f(DUR-.45)});')
    word_in("wHook", DUR - .4, False)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        tl(f'tl.to("#kidA .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.7)});')
        tl(f'tl.to("#kidB .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+2.4)});')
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

# ---------------- set: आंगनवाड़ी courtyard, misty winter morning ----------------
def school():
    def win(x):
        wx, wy, ww, wh = x - WIN[2] / 2, WIN[1], WIN[2], WIN[3]
        return (f'<g><rect x="{wx-12}" y="{wy-12}" width="{ww+24}" height="{wh+24}" rx="14" fill="#a8693a"/><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="8" fill="url(#gGlass)"/>'
                f'<path d="M{wx+22},{wy+40} l46,-26 M{wx+30},{wy+82} l56,-32" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".7"/>'
                f'<rect x="{wx-62}" y="{wy-12}" width="44" height="{wh+24}" rx="10" fill="url(#gShutter)"/><rect x="{wx+ww+18}" y="{wy-12}" width="44" height="{wh+24}" rx="10" fill="url(#gShutter)"/>'
                f'<rect x="{wx-22}" y="{wy+wh+10}" width="{ww+44}" height="18" rx="8" fill="#c98a4e"/></g>')
    board = ('<g transform="translate(540,935)"><rect x="-190" y="-44" width="380" height="88" rx="20" fill="#a8693a"/><rect x="-178" y="-34" width="356" height="68" rx="14" fill="url(#gBoard)"/>'
             '<text x="0" y="16" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="46" fill="#ffffff">आंगनवाड़ी</text></g>')
    bell = ('<g transform="translate(985,1000)"><rect x="-6" y="-60" width="12" height="40" fill="#8a5a30"/><g id="bell">'
            '<path d="M-38,40 Q-40,-20 0,-24 Q40,-20 38,40 Z" fill="url(#gBell)"/><rect x="-44" y="36" width="88" height="12" rx="6" fill="#e59a10"/>'
            '<circle cy="54" r="9" fill="#c98a10"/><ellipse cx="-14" cy="-2" rx="8" ry="16" fill="#fff6c8" opacity=".6"/></g></g>')
    return (f'<g id="school"><ellipse cx="600" cy="1462" rx="560" ry="30" fill="#7a4a2a" opacity=".15"/>'
            f'<rect x="150" y="880" width="960" height="580" fill="url(#gSchool)"/>'
            f'<rect x="130" y="848" width="1000" height="48" rx="10" fill="url(#gRoofS)"/><rect x="130" y="886" width="1000" height="10" fill="#a8443a" opacity=".5"/>'
            f'{board}{win(290)}{win(WIN[0])}{bell}'
            f'<rect x="150" y="1410" width="960" height="52" fill="url(#gBrick)"/>'
            + "".join(f'<path d="M{x},1410 v52" stroke="#a8443a" stroke-width="3" opacity=".5"/>' for x in range(190, 1100, 60)) +
            '<path d="M150,1436 H1110" stroke="#a8443a" stroke-width="3" opacity=".5"/></g>')
def window_fx():
    wx, wy, ww, wh = WIN[0] - WIN[2] / 2, WIN[1], WIN[2], WIN[3]
    return (f'<g id="winglow"><rect x="{wx-16}" y="{wy-16}" width="{ww+32}" height="{wh+32}" rx="12" fill="#fff6c0" opacity=".45"/>'
            f'<rect x="{wx-14}" y="{wy-14}" width="{ww+28}" height="{wh+28}" rx="12" fill="none" stroke="#ffd23f" stroke-width="10"/></g>'
            f'<g id="wLong"><rect x="{wx-20}" y="{wy-14}" width="14" height="{wh+28}" rx="7" fill="#ff7a00"/><rect x="{wx+ww+6}" y="{wy-14}" width="14" height="{wh+28}" rx="7" fill="#ff7a00"/></g>'
            f'<g id="wShort"><rect x="{wx-14}" y="{wy-20}" width="{ww+28}" height="14" rx="7" fill="#1e64d0"/><rect x="{wx-14}" y="{wy+wh+6}" width="{ww+28}" height="14" rx="7" fill="#1e64d0"/></g>')
def garland():
    s = '<path d="M150,1000 Q600,1120 1100,1000" stroke="#f3ead6" stroke-width="5" fill="none"/>'
    cols = ["#ff7a00", "#2f8cff", "#ff5fa2", "#22b84a", "#ffc51c", "#8e24aa"]
    for i, x in enumerate(range(200, 1080, 52)):
        if any(abs(x - hx) < 70 for hx in HANG.values()): continue
        y = garl_y(x)
        s += f'<path d="M{x-17},{y:.0f} L{x+17},{y:.0f} L{x},{y+34:.0f}Z" fill="{cols[i % 6]}" opacity=".9"/>'
    for k, x in HANG.items():
        cx, cy = HP[k]
        art = {"star": star_art(), "heart": heart_art(), "rect": rect_art()}[k]
        # thread loops are drawn ~150 above the shape centre; place so the loop sits on the string
        s += f'<g transform="translate({cx:.0f},{cy:.0f})"><g id="hsw_{k}"><g id="hs_{k}">{art}</g></g></g>'
    return f'<g id="garland">{s}</g>'
def tree():
    leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gCanopy)"/>' for x, y, r in
                     ((60, 860, 150), (210, 800, 140), (330, 880, 110), (120, 960, 130), (250, 960, 110), (-20, 960, 120)))
    hl = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="16" fill="#e6ffb0" opacity=".35" transform="rotate(-20 {x} {y})"/>' for x, y in ((40, 790), (200, 740), (310, 840)))
    return (f'<g id="tree"><path d="M40,1660 Q70,1300 60,1000 L150,1000 Q130,1300 170,1660Z" fill="url(#gTrunkT)"/>'
            f'<path d="M130,1110 Q220,1080 330,1072" stroke="#8a5a30" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<g id="canopy">{leaves}{hl}</g></g>')
def yard():
    dots = "".join(f'<circle cx="{GX + 300*math.cos(a):.0f}" cy="{GY + 6 + 64*math.sin(a):.0f}" r="9" fill="{c}"/>'
                   for a, c in zip([i * math.pi / 9 for i in range(18)], ["#ff5a5f", "#ffc51c", "#2f8cff", "#22b84a", "#ff7a00", "#8e24aa"] * 3))
    pots = "".join(f'<g transform="translate({x},1520)"><path d="M-34,0 L34,0 L26,58 L-26,58Z" fill="#d0703a"/><rect x="-38" y="-8" width="76" height="14" rx="6" fill="#e2805a"/>'
                   f'<circle cx="-14" cy="-26" r="22" fill="url(#gCanopy)"/><circle cx="14" cy="-30" r="24" fill="url(#gCanopy)"/><circle cx="0" cy="-44" r="10" fill="{c}"/></g>'
                   for x, c in ((285, "#ff5a5f"), (1040, "#ffc51c")))
    return (f'<rect x="0" y="1460" width="1080" height="520" fill="url(#gYard)"/>'
            f'<ellipse cx="560" cy="1700" rx="520" ry="150" fill="url(#gSunPatch)"/>'
            f'<ellipse cx="{GX}" cy="{GY+6}" rx="300" ry="64" fill="none" stroke="#ffffff" stroke-width="7" stroke-dasharray="18 14" opacity=".85"/>{dots}{pots}'
            + "".join(f'<ellipse cx="{(i*157)%1080}" cy="{1500+(i*71)%400}" rx="{6+(i%3)*3}" ry="3" fill="#c99a5e" opacity=".45"/>' for i in range(30)))
def stool():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+62}" rx="92" ry="14" fill="#5a3a2a" opacity=".2"/>'
            f'<rect x="{x-78}" y="{y-6}" width="156" height="26" rx="10" fill="url(#gWood)"/><rect x="{x-78}" y="{y-6}" width="156" height="8" rx="4" fill="#e8b57e"/>'
            f'<rect x="{x-66}" y="{y+18}" width="18" height="44" rx="6" fill="#a86a3a"/><rect x="{x+48}" y="{y+18}" width="18" height="44" rx="6" fill="#a86a3a"/></g>')
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'
def showcase():
    cx, cy = SHOW
    pts = "".join(f'<g transform="translate({cx + SSC*1.25*x:.0f},{cy + SSC*1.25*y:.0f})"><g id="pt{j}" transform="scale(0)"><circle r="34" fill="#ffffff" stroke="#e65100" stroke-width="6"/>'
                  f'<text y="17" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="46" fill="#e65100">{j+1}</text></g></g>' for j, (x, y) in enumerate(STAR_TIPS))
    return (f'<g transform="translate({cx},{cy})"><g id="showglow" transform="scale(0)"><circle r="270" fill="url(#gShowGlow)"/></g></g>'
            f'<g transform="translate({cx},{cy})"><g id="sh_heart" transform="scale(0)">{heart_art(False)}</g></g>' + pts)

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-128 L-11,-128Z" fill="#fff0c8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    mist = '<g id="mist" opacity=".55">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#ffffff"/>' for x, y, rx in ((120, 1450, 260), (560, 1470, 300), (980, 1440, 260), (1300, 1460, 280))) + '</g>'
    breeze = '<g id="breeze">' + "".join(f'<path d="M{900-i*30},{1060+i*40} q-60,-24 -120,-4 q-40,14 -70,-10" stroke="#ffffff" stroke-width="{8-i*2}" fill="none" stroke-linecap="round" opacity=".9"/>' for i in range(3)) + '</g>'
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#5a3a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    kids = (f'<ellipse cx="{PARI[0]}" cy="{PARI[1]+6}" rx="78" ry="14" fill="#5a3a2a" opacity=".2"/><ellipse cx="{CHINTU[0]}" cy="{CHINTU[1]+6}" rx="78" ry="14" fill="#5a3a2a" opacity=".2"/>'
            f'<g transform="translate({PARI[0]},{PARI[1]}) scale({KS})"><g id="ksqA">{ka}</g></g><g transform="translate({CHINTU[0]},{CHINTU[1]}) scale({KS})"><g id="ksqB">{kb}</g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]-6}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    flyStar = f'<g id="flyStar" transform="{tfr(0, 0)}">{star_art(False)}</g>'
    flyHeart = f'<g id="flyHeart" transform="{tfr(0, 0)}"><g>{heart_art(False)}</g></g>'
    flyRect = f'<g id="flyRect" transform="{tfr(0, 0)}">{rect_art(False, sides=True)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<rect y="-100" width="1080" height="2120" fill="url(#gSky)"/>
<g transform="translate(990,740) scale(.5)"><circle r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
<g id="cl0">{cloud("cl0i", 560, 760, .7)}</g><g id="cl1">{cloud("cl1i", 760, 690, .5)}</g>
{school()}
{window_fx()}
{garland()}
{yard()}
{mist}
{tree()}
{mithu}
{stool()}
{kids}
{golu}
{bunny}
{breeze}
{showcase()}
{flyStar}{flyRect}{flyHeart}
{sparkle("sp0", TIP[0], TIP[1], .6)}{sparkle("sp1", SHOW[0], SHOW[1]-40, 1.2)}{sparkle("sp2", HAT_W[0], HAT_W[1]-20, 1.0)}{sparkle("sp4", WIN[0], WIN[1]+60, 1.0)}
</svg>'''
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
print("ok", len(J), "DUR", DUR, "TIP", [round(v) for v in TIP], "HP", {k: [round(a) for a in v] for k, v in HP.items()}, "HAT", HAT_W)
