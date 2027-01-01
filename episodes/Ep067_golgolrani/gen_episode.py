"""Golu & Dost Ep 67 — गोलू की कविता #19: गोल गोल रानी, इत्ता इत्ता पानी | Gol Gol Rani (traditional Hindi folk circle-game
rhyme — only the 2-line core is traditional; all other lines, the English pass and the melody are OURS).
Set: Ep24/32 आंगनवाड़ी COURTYARD on a sunny NEW YEAR'S DAY morning + New-Year bunting, chalk circle, steel bucket on a stool,
potted plants. Pari wears a paper crown (today's रानी), Chintu right, Mithu on the neem branch; rainbow paper PARASOL = Mithu's hat #60.
Levels (feet→head) shown ONLY by hand poses + glow rings (no water around anyone). Fountain goes UP, drizzle only on the plants.
usage: python3 gen_episode.py <project dir>   (timing.json, golu_rig_ep20.py, mithu_src.txt, helpers_part.py next to this file)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]; ON = T.get("ON", {})
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
KIDS = ns["KIDS"]
ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka.replace(' transform="translate(150,1880) scale(.78)"', '')
kb = kb.replace(' transform="translate(930,1880) scale(.78)"', '')
MITHU = open(f"{HERE}/mithu_src.txt").read()

def crown_svg(w=1.0):
    pts = "M-56,0 L-58,-34 L-44,-16 L-28,-50 L-14,-18 L0,-56 L14,-18 L28,-50 L44,-16 L58,-34 L56,0Z"
    return (f'<g transform="scale({w})"><path d="{pts}" fill="url(#gCrown)" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-58" y="-16" width="116" height="18" rx="6" fill="#ffc21c"/>'
            '<circle cx="-30" cy="-7" r="5" fill="#ff5a8a"/><circle cx="0" cy="-7" r="5" fill="#3fa9f5"/><circle cx="30" cy="-7" r="5" fill="#4cc36a"/>'
            '<circle cx="-28" cy="-50" r="5" fill="#ff5a8a"/><circle cx="0" cy="-57" r="6" fill="#3fa9f5"/><circle cx="28" cy="-50" r="5" fill="#ff5a8a"/></g>')
CR_END = '  </g>\n</g></g>'
assert ka.endswith(CR_END) or ka.rstrip().endswith('</g>\n</g></g>'.strip())
i_end = ka.rindex('</g>\n</g></g>')
ka = ka[:i_end] + f'<g id="pcrown" opacity="0"><g transform="translate(0,{T.get("crownY", -468)}) rotate(-6)">{crown_svg(1.15)}</g></g>' + ka[i_end:]

def parasol(open_=True, s=1.0, short=False):
    """rainbow paper PARASOL (छतरी): open = 6 coloured paper panels + white rim dots, stick + curved handle; closed = slim folded cone"""
    cols = ["#ff5a5f", "#ff9f1c", "#ffd23f", "#4cc36a", "#3fa9f5", "#9b5de5"]
    if open_:
        pan = ""
        for k, c in enumerate(cols):
            a0 = math.radians(180 + k * 30); a1 = math.radians(180 + (k + 1) * 30)
            pan += (f'<path d="M0,0 L{90*math.cos(a0):.1f},{36*math.sin(a0)-0:.1f} Q{96*math.cos((a0+a1)/2):.1f},{-62*abs(math.sin((a0+a1)/2))-10:.1f} '
                    f'{90*math.cos(a1):.1f},{36*math.sin(a1):.1f}Z" fill="{c}"/>')
        dome = (f'<path d="M-90,0 Q-80,-66 0,-72 Q80,-66 90,0 Q60,-10 45,0 Q22,-12 0,0 Q-22,-12 -45,0 Q-60,-10 -90,0Z" fill="#fff" opacity=".0"/>')
        segs = "".join(f'<path d="M0,-70 Q{-90+36*k},{-40} {-90+36*k},0 L{-54+36*k},0 Q{-54+36*k},-40 0,-70Z" fill="{c}"/>' for k, c in enumerate(cols[:5]))
        rim = "".join(f'<circle cx="{-90+36*k}" cy="0" r="5" fill="#fff"/>' for k in range(6))
        shaft = ('<rect x="-3" y="-80" width="6" height="96" rx="3" fill="#8a5a30"/>' if short else
                 '<rect x="-3" y="-80" width="6" height="150" rx="3" fill="#8a5a30"/><path d="M0,70 q0,22 -18,22 q-12,0 -12,-12" stroke="#8a5a30" stroke-width="7" fill="none" stroke-linecap="round"/>')
        return (f'<g transform="scale({s})">{shaft}'
                f'{segs}<path d="M-90,0 Q-90,-62 0,-72 Q90,-62 90,0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>{rim}'
                '<circle cx="0" cy="-74" r="6" fill="#ffd23f"/><ellipse cx="-40" cy="-46" rx="18" ry="8" fill="#fff" opacity=".45" transform="rotate(-25 -40 -46)"/></g>')
    cone = "".join(f'<path d="M0,-70 L{-14+6*k},40 L{-8+6*k},40Z" fill="{c}"/>' for k, c in enumerate(cols[:5]))
    return (f'<g transform="scale({s})"><rect x="-3" y="-80" width="6" height="150" rx="3" fill="#8a5a30"/>'
            f'<path d="M0,70 q0,22 -18,22 q-12,0 -12,-12" stroke="#8a5a30" stroke-width="7" fill="none" stroke-linecap="round"/>{cone}'
            '<circle cx="0" cy="-74" r="6" fill="#ffd23f"/></g>')

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gCap", [(0, "#ffb3cc"), (.5, "#ff6f9f"), (1, "#d9406f")], "36%", "28%", "80%"),
    rg("gPom", [(0, "#ffffff"), (.6, "#ffe6ef"), (1, "#f4b6cb")], "38%", "30%", "75%"),
    rg("gSwt", [(0, "#9be8a8"), (.5, "#45b866"), (1, "#25864a")], "36%", "28%", "80%"),
    rg("gMitY", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#e59a10")], "36%", "28%", "78%"),
    rg("gSock", [(0, "#ff8a8a"), (.5, "#e94b4b"), (1, "#b82c2c")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gCrown", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "25%", "85%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff3c4"), (.45, "#ffe9a088"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gCanopy", [(0, "#a8ef7a"), (.55, "#58c24a"), (1, "#2f8f3a")], "38%", "30%", "75%"),
    rg("gSunPatch", [(0, "#fff7d6aa"), (1, "#fff7d600")], "50%", "50%", "50%"),
    rg("gDrop", [(0, "#ffffff"), (.5, "#bfe9ff"), (1, "#5fbdf5")], "35%", "30%", "75%"),
    lg("gSky", [(0, "#8fd3ff"), (.7, "#cfeeff"), (1, "#eef9ff")]),
    lg("gSchool", [(0, "#fff4dc"), (1, "#f7deb2")]),
    lg("gRoofS", [(0, "#ef8a62"), (1, "#c45a3c")]),
    lg("gYard", [(0, "#f4dcac"), (1, "#e2b97c")]),
    lg("gTrunkT", [(0, "#a8724a"), (1, "#7a4a2a")], 1, 0),
    lg("gShutter", [(0, "#5fc3ff"), (1, "#2f8cff")]),
    lg("gBoard", [(0, "#3fbf7a"), (1, "#228a52")]),
    lg("gBrick", [(0, "#e2805a"), (1, "#c25a3a")]),
    lg("gSteel", [(0, "#8d99a8"), (.3, "#e8eef4"), (.55, "#b7c2cf"), (1, "#6e7a8a")], 1, 0),
    lg("gWater", [(0, "#9fe0ff"), (1, "#3aa6e8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
])

# ---- layout (screen coords; locked camera — Mithu top-left on the branch)
GX, GY, GS = 540, 1702, .8
KS = .62
PARI, CHINTU = (168, 1712), (902, 1716)
MI = (268, 1062); MS = .7
M_CROWN = (MI[0] + 14 * MS, MI[1] - 262 * MS)
PAR0 = (352, 1112)                 # closed parasol hanging on the branch, right of Mithu
BUCK = (650, 1772)                 # steel bucket base centre, on the ground front-right of Golu
PLANTS = (300, 1000)
TIPR = T.get("tipR", 34)           # trunk rotation that reaches into the bucket
def gp(x, y): return (GX + GS * x, GY + GS * y)
def tip(r):
    a = math.radians(r); vx, vy = 70, 84
    return gp(vx * math.cos(a) - vy * math.sin(a), -352 + vx * math.sin(a) + vy * math.cos(a))

COL = {"feet": "#16853a", "knees": "#1e64d0", "waist": "#7e3fe0", "shoulders": "#b85c00", "head": "#e0282e"}
HI = {"feet": "पैरों तक", "knees": "घुटनों तक", "waist": "कमर तक", "shoulders": "कंधों तक", "head": "सिर तक!"}
HI1 = {"feet": "पैर", "knees": "घुटने", "waist": "कमर", "shoulders": "कंधे", "head": "सिर"}
EN = {"feet": "Feet", "knees": "Knees", "waist": "Waist", "shoulders": "Shoulders", "head": "Head!"}
RING = {"head": [(0, -612, 150)], "shoulders": [(-150, -226, 62), (150, -226, 62)], "knees": [(-62, -64, 50), (62, -64, 50)],
        "feet": [(-60, -8, 52), (60, -8, 52)], "waist": [(0, -130, 140)]}
LV = ["feet", "knees", "waist", "shoulders", "head"]
PCOL = {"feet": "#15803d", "knees": "#1d4ed8", "waist": "#6d28d9", "shoulders": "#a16207", "head": "#b91c1c"}

WORDS = [
    ("wGol", ["गोल-गोल!"], ["Round and round!"], "#e65100", ""),
    ("wGame", ["नए साल का पहला खेल!"], ["First game of the New Year!"], "#c2185b", ""),
    ("wV1", ["गोल गोल रानी,", "इत्ता इत्ता पानी!"], ["Little queen, this much water!"], "#6a1fc2", " two"),
    ("wQ", ["कितना पानी?"], ["How much water?"], "#00838f", ""),
] + [(f"wL{k}", [HI[p]], [("Up to the " + EN[p].rstrip("!").lower()) if p != "head" else "Up to the head!"], COL[p], "") for k, p in enumerate(LV)] + [
    ("wFount", ["फ़व्वारा!"], ["Fountain!"], "#1e88e5", ""),
    ("wHat", ["छतरी टोपी!"], ["Umbrella hat!"], "#6a1fc2", ""),
    ("wPlant", ["पौधों को पानी!"], ["Water for the plants!"], "#2e7d32", ""),
    ("wE1", ["गोल गोल रानी — कितना पानी?"], ["Round and round, little queen!", "How much water?"], "#6a1fc2", " sm"),
    ("wE2", ["पैर · घुटने"], ["Up to my feet!", "Up to my knees!"], "#1e64d0", " sm"),
    ("wE3", ["कमर · कंधे"], ["Up to my waist!", "Up to my shoulders!"], "#7e3fe0", " sm"),
    ("wE4", ["सिर तक! वाह!"], ["Up to my head! Hooray!"], "#e0282e", " sm"),
    ("wNY", ["नया साल मुबारक!"], ["Happy New Year!"], "#c2185b", ""),
    ("wPlay", ["अब तुम खेलो!"], ["Now you play!"], "#e65100", ""),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2", ""),
]
def overlays():
    w = '<div class="badge">गोलू की कविता #19 · Golu\'s Rhymes</div>'
    for i, his, ens, hc, cls in WORDS:
        w += (f'<div class="word{cls}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{PCOL[p]}">{HI1[p]}</div><div class="pe">{EN[p].rstrip("!")}</div></div>' for k, p in enumerate(LV)) + '</div>'
    return w

exec(open(f"{HERE}/helpers_part.py").read())
def word_in(i, t, punch=False):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.16,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1): word_in(i, t0); word_out(i, max(t0 + .45, t1 - .16))
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}",overwrite:"auto"}},{f(t)});')
def garm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}",overwrite:"auto"}},{f(t)});')
def kids_talk(t, dur):
    for k, d in (("A", 0), ("B", .1)):
        n = int(dur / .11)
        tl(f'tl.set("#kid{k} .ksmile",{{opacity:0}},{f(t+d)});')
        for j in range(n):
            big = j % 2 == 0
            tl(f'tl.set("#kid{k} .kmouth",{{opacity:{1 if big else 0}}},{f(t+d+j*.11)}); tl.set("#kid{k} .ksmall",{{opacity:{0 if big else 1}}},{f(t+d+j*.11)});')
        tl(f'tl.set("#kid{k} .kmouth",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmall",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmile",{{opacity:1}},{f(t+d+n*.11)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])

# ---- POSE RIG (Ep24) + NEW waist = hands on hips. Golu: (armL, armR, squash, dip, trunk)
GP = {"rest": (0, 0, 1.0, 0, -30), "head": (98, -98, 1.0, 0, -42), "shoulders": (62, -62, 1.04, 0, -30),
      "knees": (-18, 18, .9, 10, -14), "feet": (-30, 30, .8, 30, 12), "waist": (-40, 40, 1.0, 0, -30),
      "cheer": (92, -92, 1.0, 0, -46)}
KP = {"rest": (0, 1.0, 0), "head": (98, 1.0, 0), "shoulders": (62, 1.0, 6), "knees": (-22, .9, 6), "feet": (-34, .84, 14),
      "waist": (-48, 1.0, 0), "cheer": (98, 1.0, 0)}
def pose(p, t, d=.2, golu=True, kids=True):
    if golu:
        aL, aR, sq, dip, tr = GP[p]
        garm("L", aL, t, d); garm("R", aR, t + .03, d)
        tl(f'tl.to("#gsq",{{scaleY:{sq},scaleX:{2-sq:.3f},svgOrigin:"0 0",duration:{d},ease:"back.out(1.6)",overwrite:"auto"}},{f(t)});')
        tl(f'tl.to("#gdip",{{y:{dip},duration:{d},ease:"power2.out",overwrite:"auto"}},{f(t+.02)});')
        trunk(tr, t + .04, d)
    if kids:
        a, ksq, kdip = KP[p]
        for k, dd, ox in (("A", .05, "-62 -230"), ("B", .1, "-60 -232")):
            aa = min(a, 98) if k == "A" else (118 if p == "cheer" else a)
            oxr = ox.replace("-6", "6", 1)
            tl(f'tl.to("#k{k}-armL",{{rotation:{aa},svgOrigin:"{ox}",duration:{d},ease:"back.out(2)",overwrite:"auto"}},{f(t+dd)}); tl.to("#k{k}-armR",{{rotation:{-aa},svgOrigin:"{oxr}",duration:{d},ease:"back.out(2)",overwrite:"auto"}},{f(t+dd+.03)});')
            tl(f'tl.to("#ksq{k}",{{scaleY:{ksq},scaleX:{2-ksq:.3f},svgOrigin:"0 0",duration:{d},ease:"back.out(1.6)",overwrite:"auto"}},{f(t+dd)});')
            tl(f'tl.to("#k{k}-head",{{y:{kdip},duration:{d},ease:"power2.out",overwrite:"auto"}},{f(t+dd)});')
def ring(p, t, hold=.5):
    for j, (x, y, r) in enumerate(RING[p]):
        tl(f'tl.fromTo("#r_{p}{j}",{{opacity:0}},{{opacity:1,duration:.12,immediateRender:false}},{f(t)}); tl.fromTo("#r_{p}{j} circle",{{attr:{{r:{r*.55:.0f}}}}},{{attr:{{r:{r}}},duration:.18,ease:"back.out(2.5)",immediateRender:false}},{f(t)}); tl.to("#r_{p}{j}",{{opacity:0,duration:.2}},{f(t+hold)});')
def kring(p, t, hold=.5):
    """small glow ring on each kid at the level"""
    for k in "AB":
        tl(f'tl.fromTo("#kr{k}_{p}",{{opacity:0}},{{opacity:1,duration:.12,immediateRender:false}},{f(t)}); tl.to("#kr{k}_{p}",{{opacity:0,duration:.2}},{f(t+hold)});')
def sway_all(t0, t1, a=5):
    n = max(1, int((t1 - t0) / BEAT))
    tl(f'tl.fromTo("#lean",{{rotation:{-a}}},{{rotation:{a},svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(t0+n*BEAT)});')
    for k, dd in (("A", .08), ("B", .16)):
        tl(f'tl.fromTo("#kt{k}",{{rotation:{a}}},{{rotation:{-a},svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0+dd)}); tl.to("#kt{k}",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(t0+dd+n*BEAT)});')
def ons(lid, n, fr0=.0):
    on = ON.get(lid)
    if on and len(on) >= n: return [CUE[lid] + o for o in on[:n]]
    return [CUE[lid] + D[lid] * (fr0 + (1 - fr0) * (i + .1) / n) for i in range(n)]

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set(".ring,.kring",{opacity:0}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0});')
    tl('gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#cam",{transformOrigin:"0px 0px"}); gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30});')
    tl('gsap.set("#m-hat,#flyP,#fount,#rainbow,#drizL,#drizR,#flowL,#flowR",{opacity:0});')
    for k in "AB": tl(f'gsap.set("#ksq{k}",{{svgOrigin:"0 0"}});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#kA",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#kB",{{y:-6,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.to("#canopy",{{rotation:1.2,svgOrigin:"120 900",duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#cl0",{{x:60,duration:{DUR},ease:"none"}},0); tl.to("#cl1",{{x:-50,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#bunt",{{rotation:-.6}},{{rotation:.6,svgOrigin:"600 900",duration:1.5,yoyo:true,repeat:{int(DUR/1.5)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#parc",{{rotation:-4}},{{rotation:4,svgOrigin:"0 -80",duration:1.1,yoyo:true,repeat:{int(DUR/1.1)},ease:"sine.inOut"}},0);')

    # ===== HOOK: frame 1 = Golu mid-spin (squashed, whoosh arcs), kids mid-twirl, card on screen
    tl('gsap.set("#wGol",{opacity:1,scale:1}); gsap.set("#whoosh",{opacity:1}); gsap.set("#lean",{rotation:-8,svgOrigin:"0 0"});')
    tl('gsap.set("#gsq",{scaleX:1.06,scaleY:.92,svgOrigin:"0 0"}); gsap.set("#gwrap .pup",{x:8,y:-4}); gsap.set(".mpup",{x:4,y:3});')
    tl('gsap.set("#g-armL",{rotation:70,svgOrigin:"-128 -226"}); gsap.set("#g-armR",{rotation:-70,svgOrigin:"128 -226"});')
    for k in "AB": tl(f'gsap.set("#k{k}-armL",{{rotation:80,svgOrigin:"{"-62 -230" if k=="A" else "-60 -232"}"}}); gsap.set("#k{k}-armR",{{rotation:-80,svgOrigin:"{"62 -230" if k=="A" else "60 -232"}"}});')
    tl('gsap.set("#ktA",{rotation:10,svgOrigin:"0 0"}); gsap.set("#ktB",{rotation:-10,svgOrigin:"0 0"});')
    tl('tl.fromTo("#lean",{rotation:-8},{rotation:8,svgOrigin:"0 0",duration:.17,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false},0.001); tl.to("#gsq",{scaleX:1,scaleY:1,svgOrigin:"0 0",duration:.2,ease:"back.out(2)"},0.69);')
    tl('tl.fromTo("#ktA",{rotation:10},{rotation:-10,svgOrigin:"0 0",duration:.17,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false},0.001); tl.to("#ktA",{rotation:0,svgOrigin:"0 0",duration:.2},0.69);')
    tl('tl.fromTo("#ktB",{rotation:-10},{rotation:10,svgOrigin:"0 0",duration:.17,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false},0.001); tl.to("#ktB",{rotation:0,svgOrigin:"0 0",duration:.2},0.69);')
    tl('tl.to("#whoosh",{opacity:0,duration:.25},0.6); tl.to("#whooshI",{rotation:200,svgOrigin:"0 0",duration:.8,ease:"power1.out"},0.001);')
    # dizzy wobble + stars
    tl('tl.to("#lean",{rotation:7,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:3,ease:"sine.inOut"},0.7); tl.to("#lean",{rotation:0,svgOrigin:"0 0",duration:.25},1.6);')
    tl('tl.fromTo("#dizzy",{opacity:0},{opacity:1,duration:.15,immediateRender:false},0.75); tl.to("#dizzyI",{rotation:360,svgOrigin:"0 0",duration:1.3,ease:"none"},0.75); tl.to("#dizzy",{opacity:0,duration:.25},2.0);')
    garm("L", 0, .7, .3); garm("R", 0, .73, .3)
    for k in "AB": tl(f'tl.to("#k{k}-armL",{{rotation:0,duration:.3}},0.75); tl.to("#k{k}-armR",{{rotation:0,duration:.3}},0.78);')
    look(-6, .75, -6); look(6, 1.0, -6); look(0, 1.3, 4)
    happy(CUE["h1"] + D["h1"] * .55, END("h1") + .2)
    word_out("wGol", END("h1") - .1)
    tl(f'tl.fromTo("#kA-head",{{rotation:-5}},{{rotation:5,svgOrigin:"0 -250",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["h1"]+D["h1"]*.6)}); tl.fromTo("#kB-head",{{rotation:5}},{{rotation:-5,svgOrigin:"0 -250",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["h1"]+D["h1"]*.6+.08)});')
    # m1: Mithu head-circles
    mtalk("m1"); mlook(5, CUE["m1"], 3)
    tl(f'tl.fromTo("#m-all",{{rotation:-8}},{{rotation:8,svgOrigin:"0 -60",duration:.25,yoyo:true,repeat:{max(1,int(D["m1"]/.25)-1)},ease:"sine.inOut",immediateRender:false}},{f(CUE["m1"])}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 -60",duration:.15}},{f(END("m1"))});')
    look(-13, CUE["m1"], -12)
    # g1: hop, trunk up; crown pops onto Pari
    g1 = CUE["g1"]
    card("wGame", g1, END("g1") + .1); look(0, g1, 6); g_hop(g1 + .05, 30); trunk(-58, g1 + .1, .25); trunk(-30, END("g1"), .3, "sine.inOut")
    tc = CUE["g1"] + D["g1"] * .7
    tl(f'tl.fromTo("#pcrown",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.3,ease:"bounce.out",immediateRender:false}},{f(tc)});')
    sparkle_at(0, tc + .2); look(-13, tc, 2)
    tl(f'tl.fromTo("#kA-head",{{rotation:0}},{{rotation:-6,svgOrigin:"0 -250",duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(tc+.3)});')
    # ===== HINDI ROUND
    card("wV1", CUE["v1"], END("v1") + .15); sway_all(CUE["v1"], END("v1"), 5); kids_talk(CUE["v1"], D["v1"]); look(0, CUE["v1"], 4)
    tl(f'tl.fromTo("#chalk ellipse",{{strokeDashoffset:0}},{{strokeDashoffset:-160,duration:{D["v1"]:.2f},ease:"none",immediateRender:false}},{f(CUE["v1"])});')
    for k, p in enumerate(LV):
        q, a = f"q{k+1}", f"a{k+1}"
        card("wQ", CUE[q] - .05, END(q) + .1); look(-13, CUE[q], 2)
        tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-6,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(CUE[q])});')
        trunk(-52, CUE[q], .2); trunk(-30, END(q), .25, "sine.inOut")
        ta = CUE[a] + .02
        card(f"wL{k}", ta, END(a) + (.35 if k < 4 else .15)); kids_talk(CUE[a], D[a])
        pose(p, ta, .2); ring(p, ta + .05, max(.5, D[a] - .05)); kring(p, ta + .05, max(.5, D[a] - .05))
        look(0, ta, 8 if k < 2 else -6)
        if k < 4: pose("rest", END(a) + .12, .22)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-28,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["a5"]+.1)});')
    for k in "AB": tl(f'tl.fromTo("#kj{k}",{{y:0}},{{y:-40,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["a5"]+.12+(.06 if k=="B" else 0))});')
    pose("rest", END("a5") + .1, .25)
    # ===== FOUNTAIN: trunk dips into the bucket, slurp, lifts −50: water column UP, rainbow
    dp = T["dip"]
    look(10, dp - .1, 11); pose("feet", dp, .3, kids=False); trunk(40, dp + .05, .3, "power2.inOut")
    tl(f'tl.set("#slurp",{{opacity:1}},{f(dp+.3)}); tl.fromTo("#slurpP",{{strokeDashoffset:0}},{{strokeDashoffset:120,duration:.5,ease:"none",immediateRender:false}},{f(dp+.3)}); tl.set("#slurp",{{opacity:0}},{f(dp+.8)});')
    pose("rest", T["spray"] - .3, .25, kids=False)
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.95,scaleX:1.03,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(dp+.35)});')
    tl(f'tl.fromTo("#bwater",{{attr:{{transform:"translate(0,0)"}}}},{{attr:{{transform:"translate(0,22)"}},duration:.4,immediateRender:false}},{f(dp+.35)});')
    sp = T["spray"]
    trunk(-20, sp - .15, .18, "power3.out"); look(6, sp, -16)
    card("wFount", CUE["g3"] + .05, T["hat"] + .2)
    tl(f'tl.set("#fount",{{opacity:1}},{f(sp)}); tl.fromTo("#fcol",{{attr:{{transform:"scale(1,0.01)"}}}},{{attr:{{transform:"scale(1,1)"}},duration:.35,ease:"power2.out",immediateRender:false}},{f(sp)});')
    tl(f'tl.fromTo("#fdrops",{{y:0}},{{y:-24,duration:.2,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(sp+.3)});')
    tl(f'tl.to("#fcol",{{attr:{{transform:"scale(1,0.01)"}},duration:.3,ease:"power2.in"}},{f(sp+1.9)}); tl.set("#fount",{{opacity:0}},{f(sp+2.25)});')
    tl(f'tl.fromTo("#rainbow",{{opacity:0}},{{opacity:.75,duration:.6,immediateRender:false}},{f(sp+.3)}); tl.to("#rainbow",{{opacity:0,duration:.6}},{f(END("g4")+.4)});')
    happy(sp + .2, sp + 1.6); ears(sp, 18, .2); ears(sp + 1.4, 0, .3); trunk(-30, sp + 2.0, .3, "sine.inOut")
    for k in "AB": tl(f'tl.to("#k{k}-head",{{y:-8,duration:.2,yoyo:true,repeat:1}},{f(sp+.2)});')
    tl(f'tl.fromTo("#kA-armL",{{rotation:0}},{{rotation:90,svgOrigin:"-62 -230",duration:.2,immediateRender:false}},{f(sp+.4)}); tl.to("#kA-armL",{{rotation:0,duration:.3}},{f(sp+1.5)});')
    tl(f'tl.fromTo("#kB-armR",{{rotation:0}},{{rotation:-110,svgOrigin:"60 -232",duration:.2,immediateRender:false}},{f(sp+.45)}); tl.to("#kB-armR",{{rotation:0,duration:.3}},{f(sp+1.5)});')
    # parasol: breeze lifts it off the branch, it opens on Mithu's head (hat #60)
    ht = T["hat"]
    tl(f'tl.set("#parc",{{opacity:0}},{f(ht-.55)});')
    fly("#flyP", ht - .55, PAR0, (MI[0] - 4 * MS, MI[1] - 214 * MS), 0, -28, .7, .7 * MS * 1.4, .55, 90, True)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(ht)}); tl.fromTo("#m-hatz",{{attr:{{transform:"scale(.3,1)"}}}},{{attr:{{transform:"scale(1,1)"}},duration:.25,ease:"back.out(2.5)",immediateRender:false}},{f(ht)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht)});')
    sparkle_at(1, ht); mlook(-2, ht - .4, -5)
    mtalk("m2"); card("wHat", CUE["m2"], END("m2") + .15); mlook(4, CUE["m2"], 3); look(-13, CUE["m2"], -14)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m2"])});')
    # g4: drizzle on the plants → flowers pop
    g4 = CUE["g4"]
    card("wPlant", g4, END("g4") + .35); look(-13, g4, 8); look(13, g4 + .6, 8)
    for s, dt in (("L", 0), ("R", .25)):
        tl(f'tl.set("#driz{s}",{{opacity:1}},{f(g4+dt)}); tl.fromTo("#driz{s}I",{{y:-120}},{{y:60,duration:.9,ease:"none",immediateRender:false}},{f(g4+dt)}); tl.set("#driz{s}",{{opacity:0}},{f(g4+dt+.9)});')
        tl(f'tl.set("#flow{s}",{{opacity:1}},{f(g4+dt+.8)}); tl.fromTo("#flow{s}I",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.3,ease:"back.out(3)",immediateRender:false}},{f(g4+dt+.8)});')
    happy(g4 + 1.0, END("g4") + .4)
    # ===== ENGLISH ROUND (kids)
    card("wE1", CUE["e1"], END("e1") + .08); sway_all(CUE["e1"], END("e1"), 5); kids_talk(CUE["e1"], D["e1"]); look(0, CUE["e1"], 4)
    for lid, parts in (("e2", ["feet", "knees"]), ("e3", ["waist", "shoulders"]), ("e4", ["head"])):
        card("w" + lid.upper(), CUE[lid], END(lid) + .08); kids_talk(CUE[lid], D[lid])
        for p, tp in zip(parts, ons(lid, len(parts))):
            pose(p, tp - .03, .16); ring(p, tp, .5); kring(p, tp, .5)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-26,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["e4"]+D["e4"]*.6)});')
    pose("rest", END("e4") + .08, .2)
    # ===== NEW YEAR: confetti from the bunting, cheer
    ny = CUE["g5"]
    card("wNY", ny, END("k1") + .1); happy(ny, END("k1") + .2); trunk(-46, ny, .2); trunk(-30, END("k1"), .3, "sine.inOut")
    pose("cheer", CUE["k1"], .2, golu=True, kids=True); kids_talk(CUE["k1"], D["k1"]); pose("rest", END("k1") + .1, .25)
    random.seed(67)
    for k in range(30):
        x0 = random.uniform(120, 960); dly = random.uniform(0, .7); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:{random.uniform(880,960):.0f},rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.0,ease:"power1.in",immediateRender:false}},{f(ny+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(ny+dly+2.0)});')
    # ===== VIEWER recap x1: poses feet→head with rings + pills
    x1 = CUE["x1"]
    card("wPlay", x1, ons("x1", 5)[0] - .05); look(0, x1, 4)
    tl(f'tl.set("#pills",{{opacity:1}},{f(ons("x1",5)[0]-.1)}); tl.to("#pills",{{opacity:0,duration:.2}},{f(CUE["x2"]-.15)});')
    for k, (p, tp) in enumerate(zip(LV, ons("x1", 5))):
        pose(p, tp - .03, .16, kids=False); ring(p, tp, .45)
        tl(f'tl.fromTo("#pl{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)",immediateRender:false}},{f(tp)});')
    pose("rest", END("x1") + .1, .25, kids=False)
    # bye
    by = CUE["x2"]
    word_in("wBye", by); word_out("wBye", DUR - .75)
    happy(by + .05, END("x3")); garm("R", -85, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-65,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    trunk(-46, by + .1, .2); tl(f'tl.to("#g-trunk",{{rotation:-36,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:3}},{f(by+.3)});'); garm("R", 0, by + 1.3, .25, "power2.inOut")
    for k, dd in (("A", .1), ("B", .2)):
        top = -98 if k == "A" else -118
        tl(f'tl.to("#k{k}-armR",{{rotation:{top},svgOrigin:"62 -230",duration:.2,ease:"back.out(2)"}},{f(CUE["x3"]+dd)}); tl.to("#k{k}-armR",{{rotation:{top+22},svgOrigin:"62 -230",duration:.15,yoyo:true,repeat:3}},{f(CUE["x3"]+dd+.2)}); tl.to("#k{k}-armR",{{rotation:0,svgOrigin:"62 -230",duration:.2}},{f(min(DUR-.75, CUE["x3"]+dd+.9))});')
    kids_talk(CUE["x3"], D["x3"])
    # ===== LOOP (last ~0.7 s): parasol back to the branch (closed), flowers fold, spin into frame-1 pose
    lp = DUR - .72
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(lp)})')
    fly("#flyP", lp, (MI[0] - 4 * MS, MI[1] - 214 * MS), PAR0, -28, 0, .7 * MS * 1.4, .7, .4, 60, True)
    tl(f'tl.set("#parc",{{opacity:1}},{f(lp+.4)});')
    tl(f'tl.to("#flowLI,#flowRI",{{attr:{{transform:"scale(0)"}},duration:.2}},{f(lp)}); tl.set("#pcrown",{{opacity:0}},{f(lp+.1)});')
    sparkle_at(2, lp - .3)
    tl(f'tl.to("#bwater",{{attr:{{transform:"translate(0,0)"}},duration:.3}},{f(lp)});')
    t0 = DUR - .45
    tl(f'tl.set("#whoosh",{{opacity:1}},{f(t0)}); tl.fromTo("#whooshI",{{rotation:-160}},{{rotation:0,svgOrigin:"0 0",duration:.45,ease:"none",immediateRender:false}},{f(t0)});')
    tl(f'tl.to("#gsq",{{scaleX:1.06,scaleY:.92,svgOrigin:"0 0",duration:.4,ease:"sine.inOut"}},{f(t0)}); tl.to("#lean",{{rotation:-8,svgOrigin:"0 0",duration:.4}},{f(t0)});')
    tl(f'tl.to("#g-armL",{{rotation:70,svgOrigin:"-128 -226",duration:.35}},{f(t0)}); tl.to("#g-armR",{{rotation:-70,svgOrigin:"128 -226",duration:.35}},{f(t0)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(t0)});')
    for k in "AB":
        ox = "-62 -230" if k == "A" else "-60 -232"; oxr = ox.replace("-6", "6", 1)
        tl(f'tl.to("#k{k}-armL",{{rotation:80,svgOrigin:"{ox}",duration:.35}},{f(t0)}); tl.to("#k{k}-armR",{{rotation:-80,svgOrigin:"{oxr}",duration:.35}},{f(t0)});')
    tl(f'tl.to("#ktA",{{rotation:10,svgOrigin:"0 0",duration:.4}},{f(t0)}); tl.to("#ktB",{{rotation:-10,svgOrigin:"0 0",duration:.4}},{f(t0)});')
    tl(f'tl.to("#gwrap .pup",{{x:8,y:-4,duration:.3}},{f(t0)}); tl.to(".mpup",{{x:4,y:3,duration:.2}},{f(t0)});')
    tl(f'tl.fromTo("#wGol",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,ease:"power2.out",immediateRender:false}},{f(DUR-.42)});')
    # blinks
    t = 2.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to("#kidA .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.1)});')
        tl(f'tl.to("#kidB .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.6)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if v == prev: continue
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = v
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])

# ---------------- set: आंगनवाड़ी COURTYARD, New Year's Day morning ----------------
def school():
    win = lambda x: (f'<g><rect x="{x-92}" y="1010" width="184" height="190" rx="18" fill="#a8693a"/><rect x="{x-80}" y="1022" width="160" height="166" rx="12" fill="#cfeeff"/>'
                     f'<path d="M{x},1022 V1188 M{x-80},1105 H{x+80}" stroke="#a8693a" stroke-width="8"/>'
                     f'<rect x="{x-140}" y="1010" width="50" height="190" rx="10" fill="url(#gShutter)"/><rect x="{x+90}" y="1010" width="50" height="190" rx="10" fill="url(#gShutter)"/>'
                     f'<rect x="{x-104}" y="1196" width="208" height="20" rx="8" fill="#c98a4e"/>'
                     f'<path d="M{x-60},1040 l40,0 M{x+20},1060 l40,0" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".7"/></g>')
    board = ('<g transform="translate(540,935)"><rect x="-210" y="-48" width="420" height="96" rx="20" fill="#a8693a"/><rect x="-198" y="-38" width="396" height="76" rx="14" fill="url(#gBoard)"/>'
             '<text x="0" y="18" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="50" fill="#ffffff">आंगनवाड़ी</text></g>')
    return (f'<g id="school"><ellipse cx="600" cy="1462" rx="560" ry="30" fill="#7a4a2a" opacity=".15"/>'
            f'<rect x="150" y="880" width="960" height="580" fill="url(#gSchool)"/>'
            f'<rect x="130" y="848" width="1000" height="48" rx="10" fill="url(#gRoofS)"/><rect x="130" y="886" width="1000" height="10" fill="#a8443a" opacity=".5"/>'
            f'{board}{win(300)}{win(800)}'
            f'<rect x="150" y="1410" width="960" height="52" fill="url(#gBrick)"/>'
            + "".join(f'<path d="M{x},1410 v52" stroke="#a8443a" stroke-width="3" opacity=".5"/>' for x in range(190, 1100, 60)) +
            '<path d="M150,1436 H1110" stroke="#a8443a" stroke-width="3" opacity=".5"/></g>')
def bunting():
    cols = ["#ff5a5f", "#ffc21c", "#3fa9f5", "#4cc36a", "#ff7ac0", "#9b5de5"]
    s = '<g id="bunt"><path d="M150,900 Q230,925 310,930 M780,930 Q950,935 1110,900" stroke="#fff6e0" stroke-width="4" fill="none"/>'
    for k in range(18):
        x = 175 + k * 52
        if 300 < x < 790: continue
        y = (900 + 50 * math.sin(math.pi * ((x - 150) / 490))) if x < 640 else (906 + 50 * math.sin(math.pi * ((x - 640) / 470)))
        s += f'<path d="M{x-18:.0f},{y-4:.0f} L{x+18:.0f},{y-4:.0f} L{x:.0f},{y+34:.0f}Z" fill="{cols[k%6]}"/>'
    return s + '</g>'
def tree():
    leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gCanopy)"/>' for x, y, r in
                     ((60, 860, 150), (210, 800, 140), (330, 880, 110), (120, 960, 130), (250, 960, 110), (-20, 960, 120)))
    hl = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="16" fill="#e6ffb0" opacity=".35" transform="rotate(-20 {x} {y})"/>' for x, y in ((40, 790), (200, 740), (310, 840)))
    return (f'<g id="tree"><path d="M40,1660 Q70,1300 60,1000 L150,1000 Q130,1300 170,1660Z" fill="url(#gTrunkT)"/>'
            f'<path d="M130,1110 Q220,1080 380,1066" stroke="#8a5a30" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<g id="canopy">{leaves}{hl}</g></g>')
def pot(x, fid):
    fl = (f'<g transform="translate(0,-58)"><g id="{fid}" opacity="0"><g id="{fid}I" transform="scale(0)">'
          + "".join(f'<ellipse cx="{14*math.cos(math.radians(a)):.1f}" cy="{14*math.sin(math.radians(a)):.1f}" rx="11" ry="7" fill="#ff7ac0" transform="rotate({a} {14*math.cos(math.radians(a)):.1f} {14*math.sin(math.radians(a)):.1f})"/>' for a in range(0, 360, 60))
          + '<circle r="8" fill="#ffd23f"/></g></g></g>')
    return (f'<g transform="translate({x},1520)"><path d="M-34,0 L34,0 L26,58 L-26,58Z" fill="#d0703a"/><rect x="-38" y="-8" width="76" height="14" rx="6" fill="#e2805a"/>'
            f'<circle cx="-14" cy="-26" r="22" fill="url(#gCanopy)"/><circle cx="14" cy="-30" r="24" fill="url(#gCanopy)"/>{fl}</g>')
def yard():
    dots = "".join(f'<circle cx="{GX + 300*math.cos(a):.0f}" cy="{GY + 6 + 64*math.sin(a):.0f}" r="9" fill="{c}"/>'
                   for a, c in zip([i * math.pi / 9 for i in range(18)], ["#ff5a5f", "#ffc51c", "#2f8cff", "#22b84a", "#ff7a00", "#8e24aa"] * 3))
    return (f'<rect x="0" y="1460" width="1080" height="520" fill="url(#gYard)"/>'
            f'<ellipse cx="560" cy="1700" rx="520" ry="150" fill="url(#gSunPatch)"/>'
            f'<g id="chalk"><ellipse cx="{GX}" cy="{GY+6}" rx="300" ry="64" fill="none" stroke="#ffffff" stroke-width="7" stroke-dasharray="18 14" opacity=".85"/></g>{dots}'
            + pot(PLANTS[0], "flowL") + pot(PLANTS[1], "flowR")
            + "".join(f'<ellipse cx="{(i*157)%1080}" cy="{1500+(i*71)%400}" rx="{6+(i%3)*3}" ry="3" fill="#c99a5e" opacity=".45"/>' for i in range(30)))
def stool_bucket():
    x, y = BUCK   # base centre on the ground
    return (f'<g><ellipse cx="{x}" cy="{y+4}" rx="70" ry="12" fill="#5a3a2a" opacity=".22"/>'
            f'<path d="M{x-46},{y} L{x-56},{y-96} L{x+56},{y-96} L{x+46},{y}Z" fill="url(#gSteel)"/>'
            f'<clipPath id="bclip"><ellipse cx="{x}" cy="{y-96}" rx="54" ry="13"/></clipPath>'
            f'<ellipse cx="{x}" cy="{y-96}" rx="56" ry="14" fill="#5d6876"/>'
            f'<g clip-path="url(#bclip)"><g id="bwater" transform="translate(0,0)"><ellipse cx="{x}" cy="{y-92}" rx="54" ry="12" fill="url(#gWater)"/></g></g>'
            f'<ellipse cx="{x}" cy="{y-96}" rx="56" ry="14" fill="none" stroke="#e8eef4" stroke-width="5"/>'
            f'<path d="M{x-52},{y-50} H{x+52}" stroke="#6e7a8a" stroke-width="4" opacity=".6"/>'
            f'<path d="M{x-56},{y-92} Q{x},{y-150} {x+56},{y-92}" stroke="#8d99a8" stroke-width="5" fill="none"/></g>')
def ring_svg():
    out = '<g id="rings">'
    for p, lst in RING.items():
        for j, (x, y, r) in enumerate(lst):
            if p == "head":
                out += (f'<g transform="translate({x},{y}) scale(1,.3)"><g id="r_{p}{j}" class="ring">'
                        f'<circle r="{r}" fill="none" stroke="{COL[p]}" stroke-width="26"/><circle r="{r}" fill="none" stroke="#ffffff" stroke-width="8" stroke-dasharray="6 16"/></g></g>')
                continue
            out += (f'<g transform="translate({x},{y})"><g id="r_{p}{j}" class="ring"><circle r="{r}" fill="{COL[p]}" opacity=".18"/>'
                    f'<circle r="{r}" fill="none" stroke="{COL[p]}" stroke-width="12"/><circle r="{r}" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="6 16"/></g></g>')
    return out + '</g>'
KRING = {"feet": (0, -10, 70), "knees": (0, -70, 60), "waist": (0, -150, 80), "shoulders": (0, -230, 90), "head": (0, -360, 140)}
def kring_svg(k):
    out = ''
    for p, (x, y, r) in KRING.items():
        out += (f'<g id="kr{k}_{p}" class="kring"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.35 if p in ("feet","knees","waist") else r:.0f}" fill="none" stroke="{COL[p]}" stroke-width="12"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.35 if p in ("feet","knees","waist") else r:.0f}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="6 16"/></g>')
    return out
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk" opacity="0">{st}</g></g>'

# Mithu's hat #60: the rainbow paper PARASOL, open, tilted, stick on the far (left) side away from his eye
HAT = f'<g id="m-hat"><g transform="translate(-4,-214) rotate(-28)"><g id="m-hatz" transform="scale(1,1)">{parasol(True, 1.0, short=True)}</g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(30))
    sunrays = "".join(f'<path d="M0,-100 L11,-128 L-11,-128Z" fill="#fff0c8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="160" ry="24" fill="#5a3a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gdip"><g id="gwrap" filter="url(#f3d)">{GOLU}</g>{ring_svg()}</g></g></g></g></g>')
    kids = (f'<ellipse cx="{PARI[0]}" cy="{PARI[1]+6}" rx="80" ry="14" fill="#5a3a2a" opacity=".2"/><ellipse cx="{CHINTU[0]}" cy="{CHINTU[1]+6}" rx="80" ry="14" fill="#5a3a2a" opacity=".2"/>'
            f'<g transform="translate({PARI[0]},{PARI[1]}) scale({KS})"><g id="kjA"><g id="ktA"><g id="ksqA">{ka}</g></g>{kring_svg("A")}</g></g>'
            f'<g transform="translate({CHINTU[0]},{CHINTU[1]}) scale({KS})"><g id="kjB"><g id="ktB"><g id="ksqB">{kb}</g></g>{kring_svg("B")}</g></g>')
    tx, ty = tip(-50)
    slurp = (f'<g id="slurp" opacity="0"><path id="slurpP" d="M{BUCK[0]-14},{BUCK[1]-98} Q{BUCK[0]-40},{BUCK[1]-150} {tip(40)[0]:.0f},1578" stroke="url(#gWater)" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="18 12"/></g>')
    fount = (f'<g transform="translate(640,1450) rotate(44)"><g id="fount" opacity="0"><g id="fcol" transform="scale(1,0.01)">'
             '<circle r="16" fill="url(#gDrop)" opacity=".9"/><path d="M-8,0 Q-24,-240 -4,-480 L8,-480 Q22,-240 8,0Z" fill="url(#gDrop)" opacity=".85"/>'
             '<path d="M-2,-20 Q-8,-240 2,-460" stroke="#fff" stroke-width="5" opacity=".8" fill="none" stroke-linecap="round"/>'
             '<g id="fdrops">' + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r}" ry="{r*1.3:.0f}" fill="url(#gDrop)"/>' for dx, dy, r in
                                         ((-40, -490, 11), (34, -500, 12), (-70, -450, 9), (64, -456, 10), (0, -530, 13), (-96, -400, 8), (92, -406, 8), (-20, -560, 7), (40, -550, 8)))
             + '</g></g></g></g>')
    rainbow = ('<g id="rainbow" opacity="0">' + "".join(f'<path d="M200,900 A400,300 0 0 1 1000,900" stroke="{c}" stroke-width="22" fill="none" opacity=".8" transform="translate(0,{k*22})"/>'
                                                       for k, c in enumerate(["#ff5a5f", "#ff9f1c", "#ffd23f", "#4cc36a", "#3fa9f5", "#9b5de5"])) + '</g>')
    def driz(s, x):
        return (f'<g transform="translate({x},1360)"><g id="driz{s}" opacity="0"><g id="driz{s}I">'
                + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="6" ry="9" fill="url(#gDrop)"/><path d="M{dx+14},{dy-20} l4,-8 l4,8 l-4,8z" fill="#fff6b0"/>' for dx, dy in ((-40, 0), (-10, -40), (24, -10), (46, -50), (-30, -80), (10, -100)))
                + '</g></g></g>')
    dizzy = (f'<g transform="translate({GX},{GY - 560*GS:.0f})"><g id="dizzy" opacity="0"><g id="dizzyI">'
             + "".join(f'<path d="M0,-22 L6,-6 L22,0 L6,6 L0,22 L-6,6 L-22,0 L-6,-6Z" fill="#ffd23f" stroke="#f0a000" stroke-width="3" transform="translate({110*math.cos(math.radians(a)):.0f},{30*math.sin(math.radians(a)):.0f})"/>' for a in (0, 120, 240))
             + '</g></g></g>')
    whoosh = (f'<g transform="translate({GX},{GY - 70}) scale(.85,.7)"><g id="whoosh" opacity="0"><g id="whooshI">'
              '<path d="M-250,-40 A260,120 0 0 1 200,-90" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".85"/>'
              '<path d="M230,60 A260,120 0 0 1 -200,110" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/></g></g></g>')
    parc = f'<g transform="translate({PAR0[0]},{PAR0[1]})"><g id="parc">{parasol(False, .7)}</g></g>'
    flyP = f'<g id="flyP" opacity="0" transform="translate({PAR0[0]},{PAR0[1]})">{parasol(True, 1.0, short=True)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<rect y="-100" width="1080" height="2120" fill="url(#gSky)"/>
<g transform="translate(985,735) scale(.55)"><circle r="270" fill="url(#gHalo)"/><g id="sunr">{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
<g id="cl0">{cloud("cl0i", 560, 760, .7)}</g><g id="cl1">{cloud("cl1i", 760, 690, .5)}</g>
{rainbow}
{school()}
{bunting()}
{yard()}
{tree()}
{parc}
{mithu}
{driz("L", PLANTS[0] + 30)}{driz("R", PLANTS[1])}
{kids}
{golu}
{stool_bucket()}
{slurp}
{fount}
{dizzy}
{whoosh}
{flyP}
{sparkle("sp0", PARI[0], PARI[1] - 330, .9)}
{sparkle("sp1", *M_CROWN, 1.0)}
{sparkle("sp2", PAR0[0], PAR0[1], 1.0)}
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfeeff}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:96px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:60px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.sm .hi{font-size:70px}
.word.sm .en{font-size:58px;margin-top:0}
.word.two .hi{font-size:84px}
.word.two .en{font-size:54px}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:120px;width:780px;top:392px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px 14px}
.pill{width:236px;background:rgba(255,255,255,.95);border-radius:32px;padding:6px 2px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:64px;font-weight:800;line-height:1.15}
.pill .pe{font-size:42px;font-weight:800;color:#1565c0;line-height:1.05}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div, .pill > div').forEach(function(el){
  var lim = el.parentNode.classList.contains('pill') ? 220 : 720;
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > lim && fs > 26) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(x for x in J if x)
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
