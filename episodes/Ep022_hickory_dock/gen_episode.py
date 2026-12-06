"""Golu & Dost Ep 22 — गोलू की कविता #5: टिक-टिक घड़ी | Hickory Dickory Dock (soft-3D glossy, Golu's kitchen on a sunny winter late morning).
usage: python3 gen_episode.py <project dir>   (needs timing.json + props22.py + mithu_src.txt next to this file and <proj>/assets/lips.json)
Built from src_Ep021 (cast helpers, overlays, lip-sync) + src_Ep015 (kitchen) + NEW props22 (tall pendulum clock, Chunmun the mouse)."""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props22 as P
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU, KIDS = ns["rg"], ns["GOLU"], ns["KIDS"]
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '</g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + P.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gSun", [(0, "#fffbe0"), (.6, "#ffe066"), (1, "#ffb627")], "40%", "35%", "70%"),
    rg("gShaft", [(0, "#fff6d0"), (.6, "#fff0b855"), (1, "#fff0b800")], "50%", "50%", "50%"),
    rg("gJar", [(0, "#ffffff"), (.5, "#d8f1ff"), (1, "#9fcde8")], "35%", "30%", "75%"),
    lg("gWall", [(0, "#fff6e4"), (.7, "#fff1d6"), (1, "#ffe2bd")]),
    lg("gWin", [(0, "#a9cdee"), (.7, "#dcebfa"), (1, "#f3f7ff")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gCounter", [(0, "#4fc0b4"), (1, "#2fb5a8")]),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fmist" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>',
])
ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka.replace(' transform="translate(150,1880) scale(.78)"', '')
kb = kb.replace(' transform="translate(930,1880) scale(.78)"', '')

# ---- layout (scene coords; the scene group is translate(0,-200))
GX, GY, GS = 470, 1846, .72
KS = .46
PARI, CHINTU = (78, 1852), (196, 1858)
MI = (250, 1240); MS = .62                    # Mithu on the window sill, facing right
CLK = P.clock(800, 1720); G = P.G
HOLE = (800, 1716); DOME = (800, G["dome_top"] + 2)
HALF = (712, 1440)                            # mouse sits on the case's left edge (half-way up)
MS_C, MS_G, MS_M = .9, .78, .66               # mouse scale on the clock / on Golu / on Mithu
def gp(x, y): return (GX + GS * x, GY + GS * y)   # Golu-local -> scene
G_TOP = gp(0, -548); G_FORE = gp(0, -420); G_TB = gp(4, -350); G_TM = gp(30, -236); G_TIP = gp(84, -262)
M_TOP = (MI[0] + 6 * MS, MI[1] - 236 * MS)
UP_PATH = [HOLE, (716, 1612), (700, 1160), (654, 1010), DOME]

WORDS = [
    ("wTick", "टिक-टिक… टन!", "Tick-tock… DONG!", "#c2185b", "#1565c0"),
    ("wUp", "ऊपर", "Up", "#e65100", "#1565c0"),
    ("wClock", "घड़ी", "Clock", "#8c4a26", "#1565c0"),
    ("wV1", "टिक-टिक-टिक, घड़ी बोले", "Tick-tick-tick, says the clock", "#8c4a26", "#1565c0"),
    ("wV2", "चूहा ऊपर चढ़कर डोले!", "The mouse climbs up and sways!", "#6a1fc2", "#1565c0"),
    ("wV3", "टन! एक बजा", "One o'clock!", "#d81b60", "#1565c0"),
    ("wV4", "चूहा भागा नीचे, देख!", "The mouse runs down!", "#2e7d32", "#1565c0"),
    ("wE1", "Hickory, dickory, dock", "टिक-टिक घड़ी", "#1565c0", "#8c4a26"),
    ("wE2", "The mouse ran up the clock", "ऊपर", "#1565c0", "#e65100"),
    ("wE3", "The clock struck one", "एक बजा", "#1565c0", "#d81b60"),
    ("wE4", "The mouse ran down", "नीचे", "#1565c0", "#2e7d32"),
    ("wE5", "Hickory, dickory, dock!", "टिक-टिक घड़ी", "#1565c0", "#8c4a26"),
    ("wTwo", "2 · दो बजे", "Two o'clock", "#d81b60", "#1565c0"),
    ("wName", "चुनमुन", "Chunmun", "#6a1fc2", "#1565c0"),
    ("wTickle", "गुदगुदी!", "Tickle!", "#e65100", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wUD", "ऊपर · नीचे", "Up · Down", "#e65100", "#2e7d32"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
def overlays():
    w = '<div class="badge">गोलू की कविता #5 · Golu\'s Rhymes</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    return w

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def mhappy(t0, t1):
    tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-happy",{{opacity:1}},{f(t0)}); tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-happy",{{opacity:0}},{f(t1)});')
def mo_o(t0, t1):
    tl(f'tl.set("#mo-smile",{{opacity:0}},{f(t0)}); tl.set("#mo-o",{{opacity:1}},{f(t0)}); tl.set("#mo-smile",{{opacity:1}},{f(t1)}); tl.set("#mo-o",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur, carry=False):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
    if carry: tl(f'tl.to("#mzi",{{y:{-24*MS/MS_M:.1f},duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def kids_talk(t, dur):
    for k, d in (("A", 0), ("B", .1)):
        n = int(dur / .11)
        tl(f'tl.set("#kid{k} .ksmile",{{opacity:0}},{f(t+d)});')
        for j in range(n):
            big = j % 2 == 0
            tl(f'tl.set("#kid{k} .kmouth",{{opacity:{1 if big else 0}}},{f(t+d+j*.11)}); tl.set("#kid{k} .ksmall",{{opacity:{0 if big else 1}}},{f(t+d+j*.11)});')
        tl(f'tl.set("#kid{k} .kmouth",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmall",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmile",{{opacity:1}},{f(t+d+n*.11)});')
def kids_arms(t, rot, hold, d=.2):
    for k, dd in (("A", 0), ("B", .07)):
        tl(f'tl.to("#k{k}-armL",{{rotation:{rot},duration:{d},ease:"back.out(2)"}},{f(t+dd)}); tl.to("#k{k}-armR",{{rotation:{-rot},duration:{d},ease:"back.out(2)"}},{f(t+dd+.05)});')
        if hold: tl(f'tl.to("#k{k}-armL",{{rotation:0,duration:.3,ease:"power2.inOut"}},{f(t+dd+hold)}); tl.to("#k{k}-armR",{{rotation:0,duration:.3,ease:"power2.inOut"}},{f(t+dd+hold+.06)});')
def kids_cheer(t, hold=.8): kids_arms(t, 80, hold, .18)
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_squash(t, amt=.1): tl(f'tl.fromTo("#rgolu",{{scaleX:1,scaleY:1}},{{scaleX:{1+amt},scaleY:{1-amt},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def cam(t, s, x=0, y=0, d=.45, ease="power2.inOut"):
    tl(f'tl.to("#cam",{{scale:{s},x:{x},y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
# ---- Chunmun moves: the outer #mz carries an attr transform (never GSAP transform props); #mzi = squash / wobble / bob
MZ = {"p": HOLE, "r": 0, "s": MS_C}
def mz_to(t, p, d, s=None, r=0, ease="power2.inOut"):
    s = MZ["s"] if s is None else s
    tl(f'tl.fromTo("#mz",{{attr:{{transform:"{tfr(*MZ["p"], MZ["r"], MZ["s"])}"}}}},{{attr:{{transform:"{tfr(*p, r, s)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    MZ.update(p=p, r=r, s=s)
def mz_path(t, pts, total, s=None, r=0, ease="none"):
    segs = [math.dist(a, b) for a, b in zip([MZ["p"]] + pts[:-1], pts)]; L = sum(segs) or 1
    tt = t
    for p, sg in zip(pts, segs):
        d = total * sg / L; mz_to(tt, p, d, s, r, ease); tt += d
    scurry(t, total)
    return tt
def mz_arc(t, p1, d, lift=140, s=None, r1=0):
    p0 = MZ["p"]; s = MZ["s"] if s is None else s
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    mz_to(t, mid, d / 2, (MZ["s"] + s) / 2, r1 / 2, "power2.out"); mz_to(t + d / 2, p1, d / 2, s, r1, "power2.in")
    m_squash(t + d)
def scurry(t, d):
    n = max(1, int(d / .09))
    tl(f'tl.fromTo("#mzi",{{rotation:-7}},{{rotation:7,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:{n},ease:"none",immediateRender:false}},{f(t)}); tl.to("#mzi",{{rotation:0,svgOrigin:"0 0",duration:.08}},{f(t+d+.02)});')
def m_squash(t, a=.18):
    tl(f'tl.fromTo("#mzi",{{scaleX:1,scaleY:1}},{{scaleX:{1+a},scaleY:{1-a},svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def m_wave(t, hold=.8):
    tl(f'tl.to("#mo-armR",{{rotation:-130,svgOrigin:"36 -50",duration:.18,ease:"back.out(2)"}},{f(t)}); tl.to("#mo-armR",{{rotation:-105,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(t+.18)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.25}},{f(t+hold)});')
def chime(t, hour=None, dot=None):
    cx, fy, R = G["cx"], G["face_y"], G["R"]
    tl(f'tl.set("#chime",{{opacity:1}},{f(t)}); tl.fromTo("#chring",{{attr:{{r:{R+14}}},opacity:1}},{{attr:{{r:{R+150}}},opacity:0,duration:.6,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#chime",{{opacity:0,duration:.35}},{f(t+.3)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.035,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
    if hour is not None: tl(f'tl.to("#hHour",{{rotation:{hour},svgOrigin:"{cx} {fy}",duration:.3,ease:"back.out(2.5)"}},{f(t)});')
    if dot is not None: tl(f'tl.fromTo("#dot{dot}",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#speed",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#kA-armL",{svgOrigin:"-62 -230"}); gsap.set("#kA-armR",{svgOrigin:"62 -230"}); gsap.set("#kB-armL",{svgOrigin:"-60 -232"}); gsap.set("#kB-armR",{svgOrigin:"60 -232"});')
    tl('gsap.set("#cam",{transformOrigin:"0px 0px"}); gsap.set("#gwrap .pup",{x:16,y:-20}); gsap.set(".mpup",{x:6,y:-4});')
    nb = int(DUR / BEAT)
    cx, pv = G["cx"], G["pend_pivot"]
    # pendulum on the beat (tick = one swing per beat)
    tl(f'tl.fromTo("#pend",{{rotation:-12}},{{rotation:12,svgOrigin:"{pv[0]} {pv[1]}",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut",immediateRender:false}},0);')
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:9,rotation:2,svgOrigin:"0 -240",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#kA",{{y:-8,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#kB",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.to("#kA-head",{{rotation:4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#kB-head",{{rotation:-4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.45);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mist0",{{x:40,duration:6,yoyo:true,repeat:{int(DUR/6)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#shaft",{{opacity:.55,duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mo-tail",{{rotation:10,svgOrigin:"30 -20",duration:.6,yoyo:true,repeat:{int(DUR/.6)},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.8 + k * 3.1
        if t > DUR - 1.5: break
        if T["hop"] - .5 < t < T["land"] + .5: continue
        ear_flap(t)
    # ===== HOOK: frame 1 = Golu looks up at the clock, Chunmun peeks from the hole; "टिक-टिक… टन!" -> ZOOM up
    tl('tl.set("#wTick",{opacity:1,scale:.9},0); tl.to("#wTick",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl(f'tl.fromTo("#mzi",{{x:0}},{{x:10,duration:.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},0.05);')   # peeking
    c0 = T["ch0"]; chime(c0)
    mo_o(c0, c0 + .9); m_squash(c0 + .02, .22)
    tl(f'tl.set("#speed",{{opacity:1}},{f(c0+.05)}); tl.to("#speed",{{opacity:0,duration:.3}},{f(c0+.55)});')
    mz_path(c0 + .08, UP_PATH, .7, MS_C)
    m_squash(c0 + .8); mhappy(c0 + .9, c0 + 1.8)
    look(20, c0 + .1, -40); g_hop(c0 + .05, 22); ear_flap(c0 + .05)
    word_out("wTick", CUE["h2"] - .05)
    # "अरे! चूहा… ऊपर!" (card ऊपर/Up), Mithu "Up! Up!"
    card("wUp", CUE["h2"] + D["h2"] * .55, END("m0") + .2)
    trunk(-50, CUE["h2"] + D["h2"] * .55, .3); trunk(-30, END("m0"), .3, "power2.inOut")
    m_wave(CUE["h2"] + .3, 1.0)
    mithu_talk(CUE["m0"], D["m0"]); tl(f'tl.to(".mpup",{{x:12,y:-12,duration:.2}},{f(CUE["m0"])});')
    # "ये है… घड़ी!" — trunk points at the clock, gentle push toward the clock
    cam(CUE["c1"] - .1, 1.08, -20, -90, .5)
    card("wClock", CUE["c1"] + D["c1"] * .5, END("m1") + .15)
    trunk(30, CUE["c1"] + .1, .3); trunk(-30, END("c1") + .1, .3, "power2.inOut")
    look(24, CUE["c1"], -20)
    tl(f'tl.fromTo("#clockhead",{{scale:1}},{{scale:1.06,transformOrigin:"50% 50%",duration:.16,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["c1"]+D["c1"]*.5)});')
    mithu_talk(CUE["m1"], D["m1"])
    cam(END("m1") + .05, 1.0, 0, 0, .45)
    # ===== VERSE 1 (Hindi, our words)
    card("wV1", CUE["v1"], END("v1") + .1)
    card("wV2", CUE["v2"], END("v2") + .1, False)
    kids_talk(CUE["v2"], D["v2"])
    tl(f'tl.fromTo("#mzi",{{rotation:-10}},{{rotation:10,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(T["sway"])}); tl.to("#mzi",{{rotation:0,svgOrigin:"0 0",duration:.2}},{f(T["sway"]+1.5)});')
    mhappy(T["sway"], T["sway"] + 1.6)
    card("wV3", CUE["v3"], END("v3") + .1)
    chime(T["ch1"], hour=30, dot=0); mo_o(T["ch1"], T["ch1"] + .6)
    look(20, CUE["v3"], -36)
    card("wV4", CUE["v4"], END("v4") + .1, False); kids_talk(CUE["v4"], D["v4"])
    mz_path(T["down1"], list(reversed(UP_PATH))[1:], .8)
    m_squash(T["down1"] + .82); look(22, T["down1"] + .3, 10)
    tl(f'tl.to("#dot0",{{opacity:0,duration:.3}},{f(END("v4"))});')
    # v5 "टिक-टिक-टिक!" — pendulum punch, Golu trunk ticks left-right
    tl(f'tl.fromTo("#pendbox",{{scale:1}},{{scale:1.05,transformOrigin:"50% 50%",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["v5"])});')
    tl(f'tl.to("#g-trunk",{{rotation:-10,svgOrigin:"0 -352",duration:.13,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(CUE["v5"])}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.2}},{f(CUE["v5"]+.8)});')
    # ===== VERSE 2 (English, traditional; kids' chorus on screen)
    for lid, wid in (("e1", "wE1"), ("e2", "wE2"), ("e3", "wE3"), ("e4", "wE4"), ("e5", "wE5")):
        card(wid, CUE[lid], END(lid) + .1, lid in ("e1", "e3")); kids_talk(CUE[lid], D[lid])
    kids_cheer(CUE["e1"] + .1, .6)
    mz_path(T["up2"], UP_PATH[1:], .75); m_squash(T["up2"] + .78); look(20, T["up2"] + .2, -40)
    chime(T["ch2"], dot=0); mo_o(T["ch2"], T["ch2"] + .5)
    mz_path(T["down2"], list(reversed(UP_PATH))[1:], .8); m_squash(T["down2"] + .82); look(22, T["down2"] + .3, 10)
    tl(f'tl.to("#dot0",{{opacity:0,duration:.3}},{f(END("e4"))});')
    mz_path(T["half"], [UP_PATH[1], HALF], .6); m_squash(T["half"] + .62); look(22, T["half"] + .3, -6)
    kids_cheer(CUE["e5"] + .4, .7)
    # ===== TWO o'clock: two chimes, dots 1-2, hour hand -> 2
    chime(T["ch3"], hour=60, dot=0); chime(T["ch4"], dot=1)
    mhappy(T["ch3"], T["ch4"] + .8)
    card("wTwo", CUE["d1"] + D["d1"] * .6, END("m3") + .1)
    tl(f'tl.fromTo("#wTwo .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["d2"])});')
    kids_talk(CUE["d2"], D["d2"]); kids_cheer(CUE["d2"], .8)
    mithu_talk(CUE["m3"], D["m3"])
    tl(f'tl.to("#dot0, #dot1",{{opacity:0,duration:.3}},{f(END("m3"))});')
    # ===== TWIST: giggly Chunmun hops onto Golu's head and slides down his trunk; Golu giggles
    hp = T["hop"]
    cam(hp - .2, 1.1, -30, -170, .5)
    word_in("wName", hp, False); word_out("wName", CUE["t1"] + .55)
    mhappy(hp, T["land"] + .3)
    mz_arc(hp, G_TOP, .42, 90, MS_G)
    look(0, hp + .2, -40); g_squash(hp + .42, .06)
    sl = T["slide"]
    tl(f'tl.set("#g-trunk",{{rotation:-30}},{f(sl-.01)}); tl.to("#g-trunk",{{rotation:6,svgOrigin:"0 -352",duration:.3,ease:"power2.out"}},{f(sl)});')
    mz_to(sl, G_FORE, .3, MS_G, 0, "power1.in"); mz_to(sl + .3, G_TB, .2, MS_G, 0, "none")
    mz_to(sl + .5, G_TM, .3, MS_G, -30, "none"); mz_to(sl + .8, G_TIP, .3, MS_G, -60, "power1.out")
    look(0, sl + .1, 10); happy(CUE["t1"], END("t1") + .1)
    tl(f'tl.fromTo("#rgolu",{{rotation:-3}},{{rotation:3,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:9,ease:"sine.inOut",immediateRender:false}},{f(CUE["t1"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.15}},{f(CUE["t1"]+1.25)});')
    ears(CUE["t1"], 14, .25); ears(END("t1"), 0, .3)
    word_in("wTickle", CUE["t1"] + .55, False); word_out("wTickle", CUE["m2"] - .25)
    po = T["pop"]
    cam(po - .05, 1.0, 0, 0, .55)
    trunk(-50, po - .08, .15, "power3.out"); trunk(-30, po + .4, .3, "power2.inOut")
    mz_arc(po, M_TOP, .6, 260, MS_M, 0)
    look(-18, po + .2, -30)
    tl(f'tl.to(".mpup",{{x:4,y:-14,duration:.2}},{f(po+.3)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["land"])});')
    card("wHat", CUE["m2"], END("m2") + .2)
    cam(T["land"] + .1, 1.2, -150, -300, .45); cam(T["back"] + .1, 1.0, 0, 0, .6)
    mithu_talk(CUE["m2"], D["m2"], carry=True)
    m_wave(END("m2") - .2, .55)
    # Chunmun hops back up to the dome (big arc over everyone)
    bk = T["back"] + .45
    mz_arc(bk, DOME, .7, 40, MS_C, 0)
    look(20, bk + .2, -40); tl(f'tl.to(".mpup",{{x:10,y:-8,duration:.2}},{f(bk+.3)});')
    # ===== RECAP: "ऊपर… नीचे!" Golu trunk up then down, Chunmun slides down; kids "Up… and down!"
    r1 = CUE["r1"]
    card("wUD", r1, END("r2") + .15)
    trunk(-50, r1 + .1, .3); trunk(24, T["down3"], .35, "power2.inOut"); trunk(-30, END("r1") + .2, .3, "power2.inOut")
    tl(f'tl.fromTo("#wUD .hi",{{y:0}},{{y:-18,duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(r1+.1)}); tl.fromTo("#wUD .hi",{{y:0}},{{y:18,duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(T["down3"])});')
    mz_path(T["down3"], list(reversed(UP_PATH))[1:], .8); m_squash(T["down3"] + .82); look(22, T["down3"] + .3, 10)
    kids_talk(CUE["r2"], D["r2"]); kids_arms(CUE["r2"], 150, 0, .2); kids_arms(CUE["r2"] + D["r2"] * .55, 0, 0, .25)
    tl(f'tl.fromTo("#wUD .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["r2"])});')
    m_wave(CUE["r2"] + .2, .9)
    # confetti on the recap
    random.seed(22)
    for k in range(26):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .8); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.0,ease:"power1.in",immediateRender:false}},{f(CUE["r2"]+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(CUE["r2"]+dly+2.0)});')
    # ===== BYE + loop
    by = CUE["g1"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .1)
    happy(by + .05, END("g1"))
    look(0, by, 6)
    tl(f'tl.to("#g-trunk",{{rotation:-62,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    mithu_talk(CUE["g2"], D["g2"])
    # hands go back to 12 (time for tomorrow), Chunmun peeks from the hole again
    tl(f'tl.to("#hHour",{{rotation:360,svgOrigin:"{cx} {G["face_y"]}",duration:1.2,ease:"power2.inOut"}},{f(T["home"])}); tl.set("#hHour",{{rotation:0}},{f(T["home"]+1.25)});')
    tl(f'tl.to("#hMin",{{rotation:720,svgOrigin:"{cx} {G["face_y"]}",duration:1.2,ease:"power2.inOut"}},{f(T["home"])}); tl.set("#hMin",{{rotation:0}},{f(T["home"]+1.25)});')
    tl(f'tl.to("#mzi",{{y:30,duration:.25,ease:"power2.in"}},{f(T["home"])}); tl.to("#mzi",{{y:0,duration:.35,ease:"back.out(2)"}},{f(T["home"]+.5)});')
    lp = T["loop"]
    look(16, lp - .3, -20); tl(f'tl.to(".mpup",{{x:6,y:-4,duration:.2}},{f(lp-.3)});')
    tl(f'tl.fromTo("#wTick",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
    # blinks (offset)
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

# ---------------- set: Golu's kitchen on a SUNNY WINTER LATE MORNING (Ep7/Ep15 kitchen re-lit) ----------------
def kitchen():
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{"#e6f6f2" if (x//60 + y//60) % 2 else "#d2eee8"}"/>' for x in range(0, 600, 60) for y in range(1290, 1400, 60))
    floor = "".join(f'<rect x="{x}" y="{y}" width="118" height="78" fill="{"#f6c9a0" if (x//120 + y//80) % 2 else "#e9a877"}"/>' for x in range(0, 1080, 120) for y in range(1500, 1920, 80))
    sun = ('<g transform="translate(290,960)"><circle r="54" fill="#fff6c8" opacity=".5"/><circle r="38" fill="url(#gSun)"/>'
           '<circle cx="-12" cy="-6" r="4" fill="#8a4a1a"/><circle cx="12" cy="-6" r="4" fill="#8a4a1a"/><path d="M-12,8 q12,10 24,0" stroke="#8a4a1a" stroke-width="3.5" fill="none" stroke-linecap="round"/></g>')
    win = ('<g><rect x="56" y="866" width="320" height="372" rx="26" fill="url(#gWood)"/><rect x="74" y="884" width="284" height="336" rx="16" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)">{sun}'
           '<g filter="url(#fblur)"><ellipse cx="130" cy="1200" rx="100" ry="34" fill="#b9cbe8"/><ellipse cx="300" cy="1206" rx="120" ry="36" fill="#c9b9e8"/></g>'
           '<g filter="url(#fmist)" opacity=".7"><rect id="mist0" x="40" y="1130" width="300" height="44" rx="22" fill="#ffffff"/></g></g>'
           '<rect x="210" y="884" width="12" height="336" fill="url(#gWood)"/><rect x="74" y="1046" width="284" height="12" fill="url(#gWood)"/>'
           '<path d="M50,862 Q120,960 92,1210 L44,1210 Z" fill="#ff8fb3"/><path d="M382,862 Q312,960 340,1210 L388,1210 Z" fill="#ff8fb3"/>'
           '<rect x="40" y="848" width="356" height="22" rx="11" fill="#d4566f"/><rect x="40" y="1230" width="356" height="22" rx="10" fill="url(#gWood)"/></g>')
    shaft = '<path id="shaft" d="M90,880 L360,880 L760,1900 L240,1900Z" fill="url(#gShaft)" opacity=".35" style="mix-blend-mode:screen"/>'
    jars = ('<g transform="translate(470,1290)"><rect x="-30" y="-92" width="60" height="92" rx="16" fill="url(#gJar)"/><rect x="-34" y="-104" width="68" height="18" rx="7" fill="#ff7a59"/><rect x="-24" y="-40" width="48" height="36" rx="10" fill="#ffd36a" opacity=".85"/></g>'
            '<g transform="translate(540,1290)"><rect x="-18" y="-62" width="36" height="62" rx="12" fill="url(#gJar)"/><rect x="-21" y="-72" width="42" height="14" rx="6" fill="#4fb3ff"/></g>')
    shelf = '<rect x="420" y="1288" width="170" height="16" rx="6" fill="url(#gWood)"/>'
    counter = ('<rect x="0" y="1400" width="610" height="34" rx="8" fill="url(#gCounter)"/><rect x="0" y="1430" width="600" height="80" fill="#2a9a90"/>'
               '<rect x="0" y="1430" width="600" height="10" fill="#1f7a72" opacity=".6"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#ffc68a"/>' for x in range(60, 1080, 120) for y in range(560, 1280, 120) if not (40 < x < 400 and 840 < y < 1260))
    return (f'<rect width="1080" height="1520" fill="url(#gWall)"/><g opacity=".35">{dots}</g>{tiles}{win}{shelf}{jars}{counter}'
            f'<rect x="0" y="1500" width="1080" height="420" fill="#f6c9a0"/>{floor}'
            f'<rect x="0" y="1500" width="1080" height="14" fill="#c98a55" opacity=".5"/>{shaft}')

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(26))
    speed = '<g id="speed">' + "".join(f'<path d="M{650+i*26},{1200+(i%2)*120} l0,200" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".85"/>' for i in range(3)) + '</g>'
    # clock: wrap the head part for a pulse; the pendulum window for a punch
    clk = CLK.replace('<g filter="url(#f3d)"><circle cx', '<g id="clockhead"><g filter="url(#f3d)"><circle cx', 1)
    clk = clk.replace('<g id="chime"', '</g><g id="chime"', 1)
    mouse = f'<g id="mz" transform="{tfr(*HOLE, 0, MS_C)}"><g id="mzi"><g filter="url(#f3d)">{P.mouse()}</g></g></g>'
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    chars = (f'<g transform="translate({PARI[0]},{PARI[1]}) scale({KS})">{ka}</g><g transform="translate({CHINTU[0]},{CHINTU[1]}) scale({KS})">{kb}</g>'
             f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{P.clip_defs()}<clipPath id="clipWin"><rect x="74" y="884" width="284" height="336" rx="16"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#e9a877"/>
<g id="shiftall" transform="translate(0,-200)">
{kitchen()}
<g id="clock">{clk}</g>
{speed}
{mithu}
{chars}
{mouse}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#fff1d6}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 55%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:112px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:74px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.badge{position:absolute;top:296px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#8c4a26;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word > div').forEach(function(el){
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
