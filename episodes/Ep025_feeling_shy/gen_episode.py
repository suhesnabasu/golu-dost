"""Golu & Dost Ep 25 — गोलू की कहानियाँ #7: शर्माना ठीक है | It's Okay to Feel Shy
(soft-3D glossy, Golu's kitchen on a WINTER EVENING with the Ep22 pendulum clock + Chunmun's mouse-hole).
usage: python3 gen_episode.py <project dir>   (needs timing.json, mithu_src.txt, bunny_v2.svg.txt next to this file and <proj>/assets/lips.json)
Built from src_Ep022 (clock, Chunmun, kitchen, helpers) + src_Ep021 (Bunny v2, biscuit plate) + oonie.py (Oonie) + Ep15 dusk palette."""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/golu_pipeline")
import props22 as P
import oonie as O
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU = ns["rg"], ns["GOLU"]
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '</g>')
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU   # signature YELLOW bow-knot left of the collar (Ep21 fix, reads on a phone)
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
# Mithu's 18th hat: the lacy PAPER DOILY from under the biscuits
def doily(s=1.0, flat=.42):
    holes = "".join(f'<circle cx="{34*math.cos(a):.1f}" cy="{34*math.sin(a):.1f}" r="5" fill="#e8d8ef"/>' for a in [k * math.pi / 6 for k in range(12)])
    scal = "".join(f'<circle cx="{52*math.cos(a):.1f}" cy="{52*math.sin(a):.1f}" r="11" fill="#ffffff"/>' for a in [k * math.pi / 8 for k in range(16)])
    return (f'<g transform="scale({s},{s*flat:.3f})">{scal}<circle r="52" fill="#ffffff"/><circle r="40" fill="#fff7fb"/>{holes}'
            '<circle r="18" fill="none" stroke="#f2c6da" stroke-width="4" stroke-dasharray="5 5"/><ellipse cx="-16" cy="-22" rx="18" ry="8" fill="#ffffff"/></g>')
MITHU = open(f"{HERE}/mithu_src.txt").read()
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-238) rotate(-6)">{doily(1.25, .55)}<ellipse cx="0" cy="-8" rx="40" ry="16" fill="#ffffff"/></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')
# Chunmun: shy paws over the eyes, stronger blush, a biscuit in his paw
MOUSE = P.mouse()
SHY = ('<g id="mo-shy" opacity="0"><ellipse cx="-17" cy="-94" rx="15" ry="13" fill="url(#gMouse)"/><ellipse cx="17" cy="-94" rx="15" ry="13" fill="url(#gMouse)"/>'
       '<ellipse cx="-17" cy="-92" rx="7" ry="5" fill="#ffb3c1"/><ellipse cx="17" cy="-92" rx="7" ry="5" fill="#ffb3c1"/></g>'
       '<g id="mo-blush" opacity="0"><ellipse cx="-28" cy="-76" rx="12" ry="7" fill="#ff7f9a"/><ellipse cx="28" cy="-76" rx="12" ry="7" fill="#ff7f9a"/></g>')
k = MOUSE.index('<g id="mo-happy"'); MOUSE = MOUSE[:k] + SHY + MOUSE[k:]
BISC_M = '<g id="mo-bisc" opacity="0"><circle cx="-44" cy="-50" r="16" fill="url(#gBisc)"/><circle cx="-48" cy="-54" r="2.5" fill="#b0702a"/><circle cx="-40" cy="-46" r="2.5" fill="#b0702a"/><path d="M-30,-58 a6,6 0 0 1 0,12" fill="#fff7e8"/></g>'
k = MOUSE.index('<g id="mo-head">'); MOUSE = MOUSE[:k] + BISC_M + MOUSE[k:]

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + P.DEFS + O.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gMoon", [(0, "#fffbe6"), (.7, "#fff0b0"), (1, "#f2d77a")], "40%", "35%", "70%"),
    rg("gLamp", [(0, "#fff4c8"), (.45, "#ffe08a66"), (1, "#ffe08a00")], "50%", "50%", "50%"),
    rg("gPool", [(0, "#ffe7a8"), (.6, "#ffd98a55"), (1, "#ffd98a00")], "50%", "50%", "50%"),
    rg("gCool", [(0, "#8a86d0"), (1, "#8a86d000")], "50%", "50%", "50%"),
    rg("gPlate", [(0, "#ffffff"), (.7, "#eef4ff"), (1, "#c9d6ee")], "45%", "35%", "70%"),
    rg("gBisc", [(0, "#ffe7b0"), (.6, "#f2c26a"), (1, "#c98a3a")], "40%", "35%", "70%"),
    rg("gShade", [(0, "#ffd36a"), (.6, "#ff9a3c"), (1, "#e0702a")], "40%", "30%", "75%"),
    lg("gWall", [(0, "#fbe9cc"), (.7, "#f9e6c8"), (1, "#f2d6ae")]),
    lg("gWin", [(0, "#2d3f8e"), (.55, "#5b6fb8"), (1, "#f2a89a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gCounter", [(0, "#4fc0b4"), (1, "#2fb5a8")]),
    rg("gJar", [(0, "#ffffff"), (.5, "#d8f1ff"), (1, "#9fcde8")], "35%", "30%", "75%"),
    rg("gChow", [(0, "#e8b27a"), (.6, "#c47f45"), (1, "#8f5528")], "40%", "30%", "75%"),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fmist" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>',
])

# ---- layout (scene coords; the scene group is translate(0,-200))
GX, GY, GS = 410, 1846, .72
OX, OY, OS = 140, 1850, .4                     # Oonie feet at OY (legs end at local y 370)
BUN = (652, 1850); BS = .5
BUN_D = (730, 1850)                            # Bunny's dash spot next to the hole
MI = (250, 1240); MS = .62                     # Mithu on the window sill, facing right
CLK = P.clock(830, 1720); G = P.G
HOLE = (830, 1716)
PLT = (548, 1868)
PLATE_M = (545, 1822)                           # Chunmun stands on the plate
MS_C, MS_G = .9, .78
INHOLE = 200                                   # #mzi y when hidden inside the hole
def gp(x, y): return (GX + GS * x, GY + GS * y)
G_TOP = gp(0, -548); G_FORE = gp(0, -420); G_TB = gp(4, -350); G_TM = gp(30, -236); G_TIP = gp(84, -262)
HAT_W = (MI[0] + 14 * MS, MI[1] - 238 * MS)
DOILY_P = (PLT[0], PLT[1] - 6)

WORDS = [
    ("wToot", "पू-पू! टन्न!", "Toot-toot! DONG!", "#e65100", "#1565c0"),
    ("wHide", "छुप गया!", "Hiding!", "#6a1fc2", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wShy", "शर्माना", "Shy", "#d81b60", "#1565c0"),
    ("wReady", "जब मन करे, हाय!", "Say hi when you're ready!", "#6a1fc2", "#1565c0"),
    ("wHi", "हाय!", "Hi!", "#e65100", "#1565c0"),
    ("wTickle", "गुदगुदी!", "Tickle!", "#e65100", "#1565c0"),
    ("wOk", "शर्माना ठीक है!", "It's okay to feel shy!", "#d81b60", "#1565c0"),
    ("wYou", "तुम कब शर्माते हो?", "When do you feel shy?", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #7 · Golu\'s Stories</div>'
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
def pulse(i, t): tl(f'tl.fromTo("#{i} .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def swap(a, b, t0, t1=None):
    tl(f'tl.set("{a}",{{opacity:0}},{f(t0)}); tl.set("{b}",{{opacity:1}},{f(t0)});')
    if t1 is not None: tl(f'tl.set("{a}",{{opacity:1}},{f(t1)}); tl.set("{b}",{{opacity:0}},{f(t1)});')
def happy(t0, t1): swap("#g-eyes", "#g-happy", t0, t1)
def bhappy(t0, t1): swap("#b-eyes", "#b-happy", t0, t1)
def lhappy(t0, t1): swap("#l-eyes", "#l-happy", t0, t1)
def mhappy(t0, t1): swap("#mo-eyes", "#mo-happy", t0, t1)
def mo_o(t0, t1): swap("#mo-smile", "#mo-o", t0, t1)
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def llook(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.25,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur, hat=False):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_squash(t, amt=.1): tl(f'tl.fromTo("#rgolu",{{scaleX:1,scaleY:1}},{{scaleX:{1+amt},scaleY:{1-amt},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
Z, ZO = 1.1, (-48, -370)                       # world zoom: screen = Z*scene + ZO
def scr(x, y): return (Z * x + ZO[0], Z * y + ZO[1])
def cam(t, s, x=0, y=0, d=.45, ease="power2.inOut"):
    x = max(min(x, 0), round(1080 * (1 - s))); y = max(min(y, 0), round(1920 * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x},y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def cam_on(t, s, sx, sy, tx, ty, d=.45):
    """scale s so that SCENE point (sx,sy) lands at screen (tx,ty)"""
    sx, sy = scr(sx, sy)
    cam(t, s, round(tx - sx * s), round(ty - sy * s), d)
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def l_ears(t, a, d=.35):   # Oonie ears: positive a = droop
    tl(f'tl.to("#l-earL",{{rotation:{-a},svgOrigin:"-96 -8",duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#l-earR",{{rotation:{a},svgOrigin:"96 -8",duration:{d+.06},ease:"power2.out"}},{f(t+.07)});')
def l_earwave(t, n=3):     # Oonie waves with her right ear
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:-48,svgOrigin:"96 -8",duration:.2,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
# ---- Chunmun moves (outer #mz = attr transform only; inner #mzi = y in/out of the hole, squash, wobble)
MZ = {"p": HOLE, "r": 0, "s": MS_C}
def mz_to(t, p, d, s=None, r=0, ease="power2.inOut"):
    s = MZ["s"] if s is None else s
    tl(f'tl.fromTo("#mz",{{attr:{{transform:"{tfr(*MZ["p"], MZ["r"], MZ["s"])}"}}}},{{attr:{{transform:"{tfr(*p, r, s)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    MZ.update(p=p, r=r, s=s)
def scurry(t, d):
    n = max(1, int(d / .09))
    tl(f'tl.fromTo("#mzw",{{rotation:-7}},{{rotation:7,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:{n},ease:"none",immediateRender:false}},{f(t)}); tl.to("#mzw",{{rotation:0,svgOrigin:"0 0",duration:.08}},{f(t+d+.02)});')
def mz_path(t, pts, total, s=None, r=0, ease="none"):
    segs = [math.dist(a, b) for a, b in zip([MZ["p"]] + pts[:-1], pts)]; L = sum(segs) or 1
    tt = t
    for p, sg in zip(pts, segs):
        d = total * sg / L; mz_to(tt, p, d, s, r, ease); tt += d
    scurry(t, total); return tt
def m_squash(t, a=.18):
    tl(f'tl.fromTo("#mzs",{{scaleX:1,scaleY:1}},{{scaleX:{1+a},scaleY:{1-a},svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def mz_arc(t, p1, d, lift=140, s=None, r1=0):
    p0 = MZ["p"]; s = MZ["s"] if s is None else s
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    mz_to(t, mid, d / 2, (MZ["s"] + s) / 2, r1 / 2, "power2.out"); mz_to(t + d / 2, p1, d / 2, s, r1, "power2.in")
    m_squash(t + d)
def m_wave(t, hold=.8):
    tl(f'tl.to("#mo-armR",{{rotation:-130,svgOrigin:"36 -50",duration:.18,ease:"back.out(2)"}},{f(t)}); tl.to("#mo-armR",{{rotation:-105,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(t+.18)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.25}},{f(t+hold)});')
def pop_up(t, d=.28):   # out of the hole
    tl(f'tl.to("#mzi",{{y:0,duration:{d},ease:"back.out(1.8)"}},{f(t)});'); m_squash(t + d)
def duck(t, d=.22): tl(f'tl.to("#mzi",{{y:{INHOLE},duration:{d},ease:"power3.in"}},{f(t)});')
def shy(t0, t1=None):
    tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-shy",{{opacity:1}},{f(t0)}); tl.set("#mo-armL, #mo-armR",{{opacity:0}},{f(t0)}); tl.to("#mo-blush",{{opacity:1,duration:.2}},{f(t0)});')
    if t1 is not None:
        tl(f'tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-shy",{{opacity:0}},{f(t1)}); tl.set("#mo-armL, #mo-armR",{{opacity:1}},{f(t1)});')
def chime(t):
    cx, fy, R = G["cx"], G["face_y"], G["R"]
    tl(f'tl.set("#chime",{{opacity:1}},{f(t)}); tl.fromTo("#chring",{{attr:{{r:{R+14}}},opacity:1}},{{attr:{{r:{R+150}}},opacity:0,duration:.6,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#chime",{{opacity:0,duration:.35}},{f(t+.3)});')
def sparkle(t, x, y):
    tl(f'tl.set("#spk",{{attr:{{transform:"translate({x},{y})"}}}},{f(t)}); tl.fromTo("#spk",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#speedv",{opacity:0}); gsap.set("#dfly",{opacity:0}); gsap.set("#spk",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-55}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl(f'gsap.set("#cam",{{transformOrigin:"0px 0px"}}); gsap.set("#gwrap .pup",{{x:18,y:-16}}); gsap.set(".mpup",{{x:8,y:2}}); gsap.set(".bpup",{{x:10,y:4}}); gsap.set(".lpup",{{x:6,y:2}}); gsap.set("#mzi",{{y:{INHOLE}}});')
    nb = int(DUR / BEAT)
    pv = G["pend_pivot"]
    tl(f'tl.fromTo("#pend",{{rotation:-10}},{{rotation:10,svgOrigin:"{pv[0]} {pv[1]}",duration:{BEAT*2},yoyo:true,repeat:{nb//2-1},ease:"sine.inOut",immediateRender:false}},0);')
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:7,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#l-head",{{y:-6,duration:{BEAT*1.5},yoyo:true,repeat:{int(DUR/(BEAT*1.5))-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#twinkle",{{opacity:.35,duration:.75,yoyo:true,repeat:{int(DUR/.75)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#lampglow",{{opacity:.6,duration:1.5,yoyo:true,repeat:{int(DUR/1.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mo-tail",{{rotation:10,svgOrigin:"30 -20",duration:.6,yoyo:true,repeat:{int(DUR/.6)},ease:"sine.inOut"}},0);')
    busy = [(T["hop"] - .4, T["plate"] + .6)]
    for k in range(int(DUR / 3)):
        t = 3.4 + k * 3.1
        if t > DUR - 1.5: break
        if any(a < t < b for a, b in busy): continue
        ear_flap(t)
    # ===== HOOK: frame 1 = Golu trumpets at the clock "पू-पू!" -> chime -> Chunmun pops up, sees everyone, paws over eyes, ducks
    tl('tl.set("#wToot",{opacity:1,scale:.9},0); tl.to("#wToot",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl(f'tl.fromTo("#g-trunk",{{rotation:-55}},{{rotation:-62,svgOrigin:"0 -352",duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(CUE["h1"])});')
    tl(f'tl.fromTo("#toot",{{opacity:0,scale:.4}},{{opacity:1,scale:1.1,transformOrigin:"0% 100%",duration:.25,ease:"back.out(2)",immediateRender:false}},0.05); tl.to("#toot",{{opacity:0,duration:.25}},{f(T["ch0"]+.1)});')
    c0 = T["ch0"]; chime(c0); ear_flap(c0)
    trunk(-30, c0 + .35, .35, "power2.inOut")
    cam(T["pk1"] - .2, 1.12, -50, -276, .45)
    pop_up(T["pk1"]); mo_o(T["pk1"], T["shy1"])
    tl(f'tl.fromTo("#mzw",{{rotation:-8}},{{rotation:8,svgOrigin:"0 0",duration:.14,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(T["pk1"]+.3)});')
    shy(T["shy1"], T["duck1"] + .25)
    duck(T["duck1"])
    word_out("wToot", T["duck1"] + .1)
    look(26, T["pk1"], 8); blook(16, T["pk1"], 6); llook(10, T["pk1"], 0); mlook(10, T["pk1"], 8)
    cam(T["duck1"] + .2, 1.0, 0, 0, .5)
    # Mithu: "छुप गया! छुप गया!" (curious bob) / "Hiding! Hiding!"
    card("wHide", CUE["m1"], END("m2") + .1)
    mithu_talk(CUE["m1"], D["m1"]); mithu_talk(CUE["m2"], D["m2"]); pulse("wHide", CUE["m2"])
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:8,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE["m1"])});')
    # peek #2 -> Bunny dashes to the hole -> Chunmun ducks; the gust lifts the doily onto Mithu
    p2 = T["pk2"]
    pop_up(p2, .3); m_squash(p2 + .3); mo_o(p2, T["duck2"])
    da = T["dash"]
    bhappy(da - .3, da + .05); barm("L", 120, da - .2, .15); barm("R", -120, da - .15, .15)
    tl(f'tl.fromTo("#pbunny",{{attr:{{transform:"{tfr(*BUN, 0, BS)}"}}}},{{attr:{{transform:"{tfr(*BUN_D, 8, BS)}"}},duration:.22,ease:"power3.out",immediateRender:false}},{f(da)});')
    tl(f'tl.set("#speedv",{{opacity:1}},{f(da)}); tl.to("#speedv",{{opacity:0,duration:.3}},{f(da+.35)});')
    shy(da + .12, T["duck2"] + .3); duck(T["duck2"], .18)
    tl(f'tl.set("#doily",{{opacity:0}},{f(T["doily"])});')
    fly("#dfly", T["doily"], DOILY_P, HAT_W, 0, -366, 1.0, 1.25 * MS, T["hat"] - T["doily"], 260)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    mlook(-6, T["doily"] + .2, -10); mlook(10, T["hat"] + .2, 4)
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    look(-10, T["doily"] + .1, -26)
    card("wHat", CUE["m3"], END("m3") + .2)
    mithu_talk(CUE["m3"], D["m3"])
    barm("L", 0, END("b1") + .1, .3, "power2.inOut"); barm("R", 0, END("b1") + .16, .3, "power2.inOut")
    # Golu notices: "रुको, बनी…" (trunk gently down, looks at the hole) "चुनमुन थोड़ा शर्मा रहा है।"
    trunk(-12, CUE["g1a"], .4, "power2.inOut"); look(24, CUE["g1a"], 10); blook(-14, CUE["g1a"], 2)
    ears(CUE["g1a"], -6, .4)
    cam(CUE["g1b"] - .1, 1.12, -50, -220, .6)
    card("wShy", CUE["g2"], END("m4") + .15)
    pulse("wShy", CUE["m4"]); mithu_talk(CUE["m4"], D["m4"])
    ears(END("m4"), 0, .4)
    cam(CUE["b2"] - .1, 1.0, 0, 0, .55)
    # Bunny catches herself: "ओह! मैं रुकती हूँ।" paw to mouth, hops back to her spot
    bk = T["back"]
    barm("R", -150, bk, .2)
    tl(f'tl.fromTo("#pbunny",{{attr:{{transform:"{tfr(*BUN_D, 8, BS)}"}}}},{{attr:{{transform:"{tfr(*BUN, 0, BS)}"}},duration:.35,ease:"power2.inOut",immediateRender:false}},{f(bk+.15)});')
    b_hop(bk + .15, 26, .17)
    barm("R", 0, END("b2") - .1, .3, "power2.inOut")
    # Oonie: "मैं भी कभी-कभी शर्माती हूँ।" (ears droop, eyes down, small smile)
    o1 = CUE["o1"]
    cam(o1 - .15, 1.18, 0, -345, .55)
    l_ears(o1, 22); llook(0, o1, 10)
    tl(f'tl.to("#l-head",{{rotation:-8,svgOrigin:"0 60",duration:.4,ease:"power2.out"}},{f(o1)});')
    look(-24, o1 + .1, 6); blook(-20, o1 + .2, 4); mlook(2, o1, 14)
    tl(f'tl.to("#l-head",{{rotation:0,svgOrigin:"0 60",duration:.4,ease:"power2.inOut"}},{f(CUE["o2"])});')
    l_ears(CUE["o2"] + .1, 0); llook(8, CUE["o2"], 0)
    card("wReady", CUE["o2"] + .2, T["pk3"] + .35)
    lhappy(END("o2") - .6, END("o2"))
    cam(T["pk3"] - .15, 1.0, 0, 0, .5)
    # peek #3: Chunmun peeks, paws on cheeks; Oonie waves with her ear "हाय, चुनमुन!" -> pause -> he waves back
    p3 = T["pk3"]
    pop_up(p3 + .1, .4); tl(f'tl.to("#mo-blush",{{opacity:1,duration:.2}},{f(p3)});')
    look(26, p3, 8); blook(14, p3, 6); llook(14, p3, 2); mlook(12, p3, 10)
    l_earwave(CUE["o3"], 3)
    tl(f'tl.fromTo("#mzw",{{rotation:0}},{{rotation:-9,svgOrigin:"0 0",duration:.4,ease:"sine.inOut",immediateRender:false}},{f(T["think"])}); tl.to("#mzw",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["waveback"]-.1)});')
    cam(T["think"] - .1, 1.2, -218, -330, .5)
    wb = T["waveback"]
    m_wave(wb, 1.3); sparkle(wb + .1, HOLE[0] + 50, HOLE[1] - 120)
    tl(f'tl.to("#mo-blush",{{opacity:.35,duration:.4}},{f(wb+.3)});')
    mhappy(wb + .25, T["join"]); tl(f'tl.to("#mo-smile",{{scaleX:1.25,svgOrigin:"0 -70",duration:.2}},{f(wb+.25)});')
    cam(wb + .5, 1.0, 0, 0, .45)
    card("wHi", CUE["k1"], END("k1") + .3)
    bhappy(CUE["k1"], END("k1") + .3); lhappy(CUE["k1"], END("k1") + .3); happy(CUE["k1"], END("k1") + .3)
    barm("R", -125, CUE["k1"], .2); barm("R", 0, END("k1") + .2, .3, "power2.inOut")
    l_earwave(CUE["k1"], 2)
    tl(f'tl.to("#g-trunk",{{rotation:-62,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["k1"])}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(END("k1")+.2)});')
    mithu_talk(CUE["k1"], D["k1"])
    # ===== PAYOFF: Chunmun scurries out, hops onto Golu's head, slides down the trunk -> onto the plate
    jn = T["join"]
    tl(f'tl.to("#mzi",{{y:0,duration:.01}},{f(jn)});')
    mz_path(jn, [(760, 1722)], .35)
    mz_arc(T["hop"], G_TOP, .5, 120, MS_G)
    look(0, T["hop"] + .2, -40); g_squash(T["hop"] + .5, .06); blook(-20, T["hop"], -14); llook(14, T["hop"], -8)
    sl = T["slide"]
    tl(f'tl.to("#g-trunk",{{rotation:6,svgOrigin:"0 -352",duration:.3,ease:"power2.out"}},{f(sl)});')
    mz_to(sl, gp(150, -480), .3, MS_G, 20, "power1.in"); mz_to(sl + .3, gp(118, -330), .2, MS_G, 10, "none")
    mz_to(sl + .5, gp(205, -400), .3, MS_G, 30, "none"); mz_to(sl + .8, gp(180, -250), .3, MS_G, 10, "power1.out")
    look(10, sl + .1, 14); happy(CUE["g3"], END("g3") + .1)
    tl(f'tl.fromTo("#rgolu",{{rotation:-3}},{{rotation:3,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:9,ease:"sine.inOut",immediateRender:false}},{f(CUE["g3"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.15}},{f(CUE["g3"]+1.25)});')
    ears(CUE["g3"], 14, .25); ears(END("g3"), 0, .3)
    card("wTickle", CUE["g3"] + .2, END("g3") + .35)
    pl = T["plate"]
    trunk(-30, pl + .1, .35, "power2.inOut")
    mz_arc(pl, PLATE_M, .5, 90, MS_C, 0)
    look(16, pl + .2, 20); blook(-16, pl + .3, 10); llook(16, pl + .2, 6)
    bi = T["bisc"]
    tl(f'tl.set("#bisc2",{{opacity:0}},{f(bi)}); tl.set("#mo-bisc",{{opacity:1}},{f(bi)});')
    tl(f'tl.to("#mo-armL",{{rotation:30,svgOrigin:"-36 -42",duration:.15}},{f(bi)});')
    tl(f'tl.fromTo("#mo-head",{{rotation:0}},{{rotation:6,svgOrigin:"0 -60",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(bi+.3)});')
    mhappy(bi + .25, T["home"])
    # Mithu bows: the doily drops back onto the plate — "ये लो! ये लो!"
    bw = T["bow"]
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:24,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(bw)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bw+.2)});')
    dd = T["dback"] - bw - .2; WP = (700, 1150)
    fly("#dfly", bw + .2, HAT_W, WP, -366, -180, 1.25 * MS, .7, dd * .5, 160)
    fly("#dfly", bw + .2 + dd * .5, WP, DOILY_P, -180, 0, .7, 1.0, dd * .5, 10)
    tl(f'tl.set("#doily",{{opacity:1}},{f(T["dback"])});')
    mithu_talk(CUE["m5"], D["m5"])
    # ===== LESSON: "शर्माना ठीक है!" -> chorus "It's okay to feel shy!" + confetti
    mo = CUE["g4"]
    card("wOk", mo, END("k2") + .2)
    happy(mo, END("g4")); pulse("wOk", CUE["k2"])
    tl(f'tl.to("#g-trunk",{{rotation:-60,svgOrigin:"0 -352",duration:.3,ease:"back.out(2)"}},{f(mo)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(END("k2"))});')
    bhappy(CUE["k2"], END("k2") + .2); lhappy(CUE["k2"], END("k2") + .2)
    barm("L", 120, CUE["k2"], .18); barm("R", -120, CUE["k2"] + .06, .18); barm("L", 0, END("k2"), .3, "power2.inOut"); barm("R", 0, END("k2") + .06, .3, "power2.inOut")
    b_hop(CUE["k2"] + .1, 30)
    m_wave(CUE["k2"] + .2, 1.0)
    random.seed(25)
    for k in range(26):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .8); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.0,ease:"power1.in",immediateRender:false}},{f(CUE["k2"]+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(CUE["k2"]+dly+2.0)});')
    # ===== ASK the child (1 s pause) — gentle push-in on Golu
    yo = T["you"]
    cam(yo - .1, 1.15, -50, -288, .5)
    card("wYou", yo, T["bye"] - .05)
    look(0, yo, 4); blook(-20, yo, 0); llook(16, yo, 0)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["bye"]-.2)});')
    cam(T["bye"] - .1, 1.0, 0, 0, .5)
    # ===== BYE + loop: Chunmun waves, takes his biscuit home and ducks into the hole; Golu's trunk back up = frame 1
    by = CUE["e2"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .05)
    happy(by + .05, END("e2"))
    tl(f'tl.to("#g-trunk",{{rotation:-62,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    m_wave(by + .1, .9); mithu_talk(CUE["e3"], D["e3"])
    bhappy(CUE["e3"], END("e3")); lhappy(CUE["e3"], END("e3")); barm("R", -125, CUE["e3"], .2); barm("R", 0, END("e3"), .3, "power2.inOut")
    hm = T["home"]
    mz_arc(hm, (775, 1722), .6, 300, MS_C); mz_path(hm + .65, [HOLE], .3, MS_C)
    look(26, hm + .1, 8); blook(16, hm + .2, 6); llook(10, hm + .1, 0); mlook(10, hm + .2, 8)
    duck(T["duckh"], .2)
    tl(f'tl.set("#mo-happy",{{opacity:0}},{f(T["duckh"]+.25)}); tl.set("#mo-eyes",{{opacity:1}},{f(T["duckh"]+.25)}); tl.set("#mo-bisc",{{opacity:0}},{f(T["duckh"]+.25)}); tl.set("#mo-armL",{{rotation:0}},{f(T["duckh"]+.25)}); tl.set("#mo-smile",{{scaleX:1}},{f(T["duckh"]+.25)}); tl.set("#mo-blush",{{opacity:0}},{f(T["duckh"]+.25)});')
    lp = T["loop"]
    look(18, lp - .3, -16); blook(10, lp - .3, 4); llook(6, lp - .3, 2); mlook(8, lp - .3, 2)
    trunk(-55, lp - .25, .25, "power2.out")
    tl(f'tl.fromTo("#wToot",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
    # blinks (offset, never in unison)
    t = 2.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.5)});')
        tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.7)});')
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
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
    lipsync(lips["nar"], "#l-mouth", "#l-smile", "0 82", [0, .55, .8, 1.05])
    # chorus: Bunny + Oonie mouths on the kids' lines (Oonie 2 frames late)
    lipsync(lips["kids"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
    lipsync([0, 0] + lips["kids"][:-2], "#l-mouth", "#l-smile", "0 82", [0, .55, .8, 1.05])

# ---------------- set: Golu's kitchen on a WINTER EVENING (Ep15 dusk palette, Ep22 layout) ----------------
def kitchen():
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{"#e3f1ee" if (x//60 + y//60) % 2 else "#cfe6e2"}"/>' for x in range(0, 600, 60) for y in range(1290, 1400, 60))
    floor = "".join(f'<rect x="{x}" y="{y}" width="118" height="78" fill="{"#f2d3a2" if (x//120 + y//80) % 2 else "#e4a86a"}"/>' for x in range(0, 1080, 120) for y in range(1500, 1920, 80))
    random.seed(7)
    stars = "".join(f'<circle cx="{random.uniform(84,350):.0f}" cy="{random.uniform(895,1110):.0f}" r="{random.choice((2.5,3,3.5))}" fill="#fff6c8"/>' for _ in range(14))
    moon = '<g transform="translate(300,950)"><circle r="34" fill="url(#gMoon)"/><circle cx="16" cy="-8" r="30" fill="#3d4e9c"/></g>'
    win = ('<g><rect x="56" y="866" width="320" height="372" rx="26" fill="url(#gWood)"/><rect x="74" y="884" width="284" height="336" rx="16" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)"><g id="twinkle">{stars}</g>{moon}'
           '<g filter="url(#fblur)"><ellipse cx="130" cy="1200" rx="100" ry="34" fill="#6a5fa8"/><ellipse cx="300" cy="1206" rx="120" ry="36" fill="#8a6fb0"/></g>'
           '<g filter="url(#fmist)" opacity=".45"><rect x="40" y="1140" width="300" height="40" rx="20" fill="#f6d0e0"/></g></g>'
           '<rect x="210" y="884" width="12" height="336" fill="url(#gWood)"/><rect x="74" y="1046" width="284" height="12" fill="url(#gWood)"/>'
           '<path d="M50,862 Q120,960 92,1210 L44,1210 Z" fill="#c98fd6"/><path d="M382,862 Q312,960 340,1210 L388,1210 Z" fill="#c98fd6"/>'
           '<rect x="40" y="848" width="356" height="22" rx="11" fill="#8a5fb8"/><rect x="40" y="1230" width="356" height="22" rx="10" fill="url(#gWood)"/></g>')
    jars = ('<g transform="translate(470,1290)"><rect x="-30" y="-92" width="60" height="92" rx="16" fill="url(#gJar)"/><rect x="-34" y="-104" width="68" height="18" rx="7" fill="#ff7a59"/><rect x="-24" y="-40" width="48" height="36" rx="10" fill="#ffd36a" opacity=".85"/></g>'
            '<g transform="translate(540,1290)"><rect x="-18" y="-62" width="36" height="62" rx="12" fill="url(#gJar)"/><rect x="-21" y="-72" width="42" height="14" rx="6" fill="#4fb3ff"/></g>')
    shelf = '<rect x="420" y="1288" width="170" height="16" rx="6" fill="url(#gWood)"/>'
    counter = ('<rect x="0" y="1400" width="610" height="34" rx="8" fill="url(#gCounter)"/><rect x="0" y="1430" width="600" height="80" fill="#2a9a90"/>'
               '<rect x="0" y="1430" width="600" height="10" fill="#1f7a72" opacity=".6"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#f2c08a"/>' for x in range(60, 1080, 120) for y in range(560, 1280, 120) if not (40 < x < 400 and 840 < y < 1260))
    # warm pendant lamp over the party (no flame: an electric bulb in a glossy shade)
    lamp = ('<path d="M560,0 L560,760" stroke="#6b4a3a" stroke-width="5"/>'
            '<g transform="translate(560,800)"><path d="M-70,30 Q-60,-40 0,-44 Q60,-40 70,30Z" fill="url(#gShade)"/><ellipse cx="0" cy="30" rx="70" ry="12" fill="#c8602a"/>'
            '<circle cx="0" cy="40" r="18" fill="#fff6c8"/><ellipse cx="-26" cy="-14" rx="18" ry="8" fill="#ffe7b0" opacity=".7"/></g>')
    glow = ('<g id="lampglow" opacity=".8" style="mix-blend-mode:screen"><circle cx="560" cy="860" r="380" fill="url(#gLamp)"/>'
            '<ellipse cx="520" cy="1880" rx="420" ry="120" fill="url(#gPool)"/></g>')
    cool = '<ellipse cx="830" cy="1640" rx="200" ry="170" fill="url(#gCool)" opacity=".28"/>'
    return (f'<rect width="1080" height="1520" fill="url(#gWall)"/><g opacity=".35">{dots}</g>{tiles}{win}{shelf}{jars}{counter}'
            f'<rect x="0" y="1500" width="1080" height="420" fill="#f2d3a2"/>{floor}'
            f'<rect x="0" y="1500" width="1080" height="14" fill="#b07a55" opacity=".5"/>{lamp}{glow}{cool}')

def plate():
    bis = "".join(f'<g id="bisc{n}" transform="translate({x},{y})"><circle r="24" fill="url(#gBisc)"/><circle r="17" fill="none" stroke="#c98a3a" stroke-width="2" stroke-dasharray="4 5" opacity=".7"/>'
                  '<circle cx="-6" cy="-5" r="2.5" fill="#b0702a"/><circle cx="6" cy="3" r="2.5" fill="#b0702a"/><circle cx="-2" cy="8" r="2" fill="#b0702a"/><ellipse cx="-8" cy="-10" rx="8" ry="4" fill="#fff6d8" opacity=".6"/></g>'
                  for n, (x, y) in enumerate(((-50, -6), (-12, -14), (62, -4))))
    return (f'<g transform="translate({PLT[0]},{PLT[1]})"><ellipse cx="0" cy="12" rx="106" ry="28" fill="#3a2e4a" opacity=".22"/>'
            '<ellipse cx="0" cy="0" rx="100" ry="30" fill="url(#gPlate)"/>'
            f'<g id="doily" transform="translate(0,-6)">{doily(1.45, .3)}</g>'
            f'{bis}</g>')

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(26))
    speedv = ('<g id="speedv">' + "".join(f'<path d="M{BUN[0]-150+i*34},{1660+(i%2)*46} l110,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".85"/>' for i in range(3)) + '</g>')
    toot = (f'<g transform="translate({gp(70, -300)[0]:.0f},{gp(70, -300)[1]:.0f})"><g id="toot" opacity="0">' + "".join(
        f'<path d="M{20+i*22},{-40-i*30} q30,-10 50,8" stroke="#ffb02e" stroke-width="10" fill="none" stroke-linecap="round"/>' for i in range(3)) + '</g></g>')
    spk = ('<g id="spk" transform="translate(0,0)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({60*math.cos(a):.0f},{60*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    mouse = (f'<g clip-path="url(#clipMz)"><g id="mz" transform="{tfr(*HOLE, 0, MS_C)}"><g id="mzi"><g id="mzw"><g id="mzs">'
             f'<g filter="url(#f3d)">{MOUSE}</g></g></g></g></g></g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    oonie = (f'<g transform="translate({OX},{OY - 370 * OS}) scale({OS})"><ellipse cx="0" cy="372" rx="170" ry="26" fill="#3a2e4a" opacity=".22"/>'
             f'<g id="roonie"><g filter="url(#f3d)">{O.oonie()}</g></g></g>')
    chars = (f'{oonie}<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
             f'<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>')
    dfly = f'<g id="dfly" transform="{tfr(*DOILY_P, 0, 1)}">{doily(1.45, .3)}</g>'
    hx = HOLE[0]
    clip_mz = (f'<clipPath id="clipMz"><rect x="0" y="0" width="1080" height="1718"/><rect x="0" y="1718" width="{hx-80}" height="400"/>'
               f'<rect x="{hx+80}" y="1718" width="400" height="400"/></clipPath>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{P.clip_defs()}<clipPath id="clipWin"><rect x="74" y="884" width="284" height="336" rx="16"/></clipPath>{clip_mz}</defs>
<rect x="0" y="0" width="1080" height="1920" fill="#e4a86a"/>
<g id="shiftall" transform="translate(-48,-370) scale(1.1)">
{kitchen()}
<g id="clock">{CLK}</g>
{mithu}
{chars}
{plate()}
{speedv}
{toot}
{mouse}
{dfly}
{spk}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f9e6c8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 55%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:780px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:112px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:72px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.badge{position:absolute;top:296px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#d81b60;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 700 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
