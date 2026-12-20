"""Golu & Dost Ep 43 — गोलू की कविता #12: थप-थप केक | Pat-a-cake (traditional rhyme, Roud 6486, 1698; own Hindi words, own melody)
Set: Golu's KITCHEN on a sunny winter late morning (Ep39 kitchen re-lit by day) + NEW baking table, dough, rolling pin, cake tin, OVEN,
Mummy's oven-mitt arm (adult does the oven). usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/golu_pipeline")
import props22 as P
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template (same edits as Ep39: rest-mouth wrapper, scarf tail + yellow bow-knot)
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU = ns["rg"], ns["GOLU"]
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '</g>')
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
# flour on the trunk tip after the THAP (fades)
TIPF = '<ellipse cx="70" cy="-262" rx="9" ry="6" fill="#5470c4"/>'
TRK_END = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'
assert TRK_END in GOLU
GOLU = GOLU.replace(TRK_END, TRK_END + '<g id="g-flour" opacity="0"><ellipse cx="66" cy="-250" rx="30" ry="18" fill="#ffffff" opacity=".92"/><circle cx="40" cy="-238" r="8" fill="#fff"/><circle cx="88" cy="-236" r="6" fill="#fff"/><circle cx="54" cy="-276" r="5" fill="#fff"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

def case_svg(s=1.0, hat=False):
    """pink pleated paper cupcake case (as a hat: upside down = narrow top)"""
    if hat:
        body = "M-44,10 L-28,-46 Q0,-54 28,-46 L44,10 Q0,20 -44,10Z"; pl = "".join(f'<path d="M{x*1.0:.0f},12 L{x*.62:.0f},-46" stroke="#c2185b" stroke-width="3" opacity=".7"/>' for x in range(-36, 37, 12))
        rim = '<ellipse cx="0" cy="12" rx="45" ry="9" fill="#ff9cc4"/>'
        return f'<g transform="scale({s})"><path d="{body}" fill="url(#gPaperCase)"/>{pl}{rim}<ellipse cx="-12" cy="-30" rx="8" ry="12" fill="#fff" opacity=".45"/></g>'
    body = "M-44,-46 L-30,10 Q0,18 30,10 L44,-46Z"; pl = "".join(f'<path d="M{x:.0f},-46 L{x*.68:.0f},12" stroke="#c2185b" stroke-width="3" opacity=".7"/>' for x in range(-36, 37, 12))
    return f'<g transform="scale({s})"><path d="{body}" fill="url(#gPaperCase)"/>{pl}<ellipse cx="0" cy="-46" rx="44" ry="9" fill="#ff9cc4"/></g>'
def cupcake(letter, col):
    return (f'{case_svg(1.0)}<path d="M-46,-46 C-50,-96 50,-96 46,-46 Q0,-36 -46,-46Z" fill="url(#gCake)"/>'
            '<path d="M-40,-62 C-30,-92 30,-92 40,-62 C30,-56 -30,-56 -40,-62Z" fill="url(#gIcing)"/><ellipse cx="-18" cy="-78" rx="12" ry="6" fill="#fff" opacity=".6"/>'
            f'<text x="0" y="-60" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="40" fill="{col}" stroke="#ffffff" stroke-width="6" paint-order="stroke">{letter}</text>')
MITHU = open(f"{HERE}/mithu_src.txt").read()
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-238) rotate(-6)">{case_svg(1.35, True)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + P.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gSun", [(0, "#fffbe0"), (.6, "#ffe27a"), (1, "#ffc23a")], "40%", "35%", "70%"),
    rg("gSunPatch", [(0, "#fff3c4"), (.6, "#ffe9a855"), (1, "#ffe9a800")], "50%", "50%", "50%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gStool", [(0, "#ff9fc4"), (.6, "#ff6fa5"), (1, "#d8437c")], "40%", "30%", "75%"),
    rg("gDough", [(0, "#fffaf0"), (.6, "#fbe7c0"), (1, "#e9c88e")], "40%", "30%", "75%"),
    rg("gCake", [(0, "#ffe2a8"), (.6, "#f2b866"), (1, "#c98439")], "40%", "30%", "75%"),
    rg("gIcing", [(0, "#ffffff"), (.7, "#fff4fa"), (1, "#ffd3e6")], "40%", "30%", "75%"),
    lg("gPaperCase", [(0, "#ffe6f1"), (.5, "#ffb8d6"), (1, "#ff8fc0")], 1, 0),
    rg("gTin", [(0, "#ffffff"), (.5, "#dfe6ee"), (1, "#97a6b8")], "35%", "25%", "80%"),
    rg("gOven", [(0, "#ffb0a2"), (.55, "#ff6f5c"), (1, "#d8432f")], "35%", "25%", "85%"),
    rg("gOvenIn", [(0, "#ffd27a"), (.6, "#ff9a3c"), (1, "#c8602a")], "50%", "40%", "70%"),
    rg("gMitt", [(0, "#ff9a8a"), (.55, "#ef4a4a"), (1, "#b8232a")], "38%", "30%", "80%"),
    lg("gArm", [(0, "#b8cbf8"), (1, "#7393e0")]),
    rg("gPin", [(0, "#f6d2a2"), (.6, "#d9a066"), (1, "#a86a36")], "40%", "30%", "80%"),
    lg("gWall", [(0, "#fff6e4"), (.7, "#fff0d8"), (1, "#ffe2bd")]),
    lg("gWin", [(0, "#a9cdee"), (.6, "#d4e7f8"), (1, "#f3f7ff")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gTable", [(0, "#e8b27a"), (1, "#b9773f")]),
    lg("gCounter", [(0, "#4fc0b4"), (1, "#2fb5a8")]),
    rg("gJar", [(0, "#ffffff"), (.5, "#d8f1ff"), (1, "#9fcde8")], "35%", "30%", "75%"),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fsoft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>',
])

# ---- layout (scene coords; world zoom 1.32: screen = 1.32*(scene - (150,600)))
GX, GY, GS = 540, 1830, .78                    # Golu stands BEHIND the baking table
BUN = (244, 1804); BS = .56                    # Bunny on her pink stool, LEFT
MI = (250, 1280); MS = .7                      # Mithu on the window sill
DX, DY = 598, 1716                             # dough on the board (table top 1724)
OVEN = (890, 1468)                             # oven door centre
STACK = (420, 1718)
HAT_W = (MI[0] + 14 * MS, MI[1] - 238 * MS)
CAKES = {"B": (470, "#c2185b"), "M": (600, "#2e9d4f"), "G": (730, "#3b6fd6")}

WORDS = [
    ("wHook", "थप-थप केक!", "Pat-a-cake!", "#d81b60", "#1565c0"),
    ("wSing", "चलो, गाएँ!", "Let's sing!", "#2e7d32", "#1565c0"),
    ("wPat", "थपथपाओ", "Pat", "#e65100", "#1565c0"),
    ("wFast", "जल्दी-जल्दी!", "Fast, fast!", "#6a1fc2", "#1565c0"),
    ("wRoll", "बेलो · B लिखो", "Roll · Mark it with B", "#8a4a12", "#1565c0"),
    ("wMom", "मम्मी सेंकें!", "Mummy bakes!", "#c62828", "#1565c0"),
    ("wE1", "थप-थप केक!", "Pat-a-cake, baker's man!", "#d81b60", "#1565c0"),
    ("wE2", "जल्दी बनाओ!", "As fast as you can!", "#6a1fc2", "#1565c0"),
    ("wE3", "बेलो · थपथपाओ · B", "Roll it · pat it · B", "#8a4a12", "#1565c0"),
    ("wE4", "बेबी और मेरे लिए!", "For baby and me!", "#c62828", "#1565c0"),
    ("wWho", "B किसके लिए?", "B for whom?", "#6a1fc2", "#1565c0"),
    ("wBun", "B — बनी", "B for Bunny!", "#d81b60", "#1565c0"),
    ("wMit", "M — मिठू", "M for Mithu!", "#2e7d32", "#1565c0"),
    ("wGolu", "G — गोलू", "G for Golu!", "#1565c0", "#d81b60"),
    ("wAll", "सबके लिए केक!", "Cake for everyone!", "#d81b60", "#1565c0"),
    ("wOven", "ओवन? बड़ों का काम!", "Grown-ups only!", "#c62828", "#1565c0"),
    ("wYou", "तुम्हारा अक्षर कौन-सा?", "Your letter?", "#6a1fc2", "#1565c0"),
    ("wAgain", "चलो, फिर से!", "Again!", "#e65100", "#1565c0"),
]
REC = (("थपथपाओ", "Pat", "#e65100"), ("बेलो", "Roll", "#8a4a12"), ("लिखो", "Mark", "#d81b60"))
def overlays():
    w = '<div class="badge">गोलू की कविता #12 · Golu\'s Rhymes</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="pill"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div></div>'
    w += '<div class="word" id="wRec" style="left:40px;width:1000px"><div class="pills">' + "".join(
        f'<div class="p" id="rp{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe" style="color:#1565c0">{e}</div></div>' for k, (h, e, c) in enumerate(REC)) + '</div></div>'
    return w

J = []
def tl(s): J.append(s)
def word_in(i, t):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1): word_in(i, t0); word_out(i, t1 - .18)
def pulse(i, t): tl(f'tl.fromTo("#{i} .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def swap(a, b, t0, t1=None):
    tl(f'tl.set("{a}",{{opacity:0}},{f(t0)}); tl.set("{b}",{{opacity:1}},{f(t0)});')
    if t1 is not None: tl(f'tl.set("{a}",{{opacity:1}},{f(t1)}); tl.set("{b}",{{opacity:0}},{f(t1)});')
def happy(t0, t1): swap("#g-eyes", "#g-happy", t0, t1)
def bhappy(t0, t1): swap("#b-eyes", "#b-happy", t0, t1)
def look(x, t, y=0): x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def garm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#g-armL", "-138 -170") if side == "L" else ("#g-armR", "138 -170")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle(t, x, y):
    tl(f'tl.set("#spk",{{attr:{{transform:"translate({x},{y})"}}}},{f(t)}); tl.fromTo("#spk",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')
def cheer(t0, t1):
    bhappy(t0, t1); b_hop(t0 + .05, 34); barm("L", 118, t0, .18); barm("R", -118, t0 + .07, .18)
    barm("L", 0, t1, .3, "power2.inOut"); barm("R", 0, t1 + .07, .3, "power2.inOut")
def b_clap(t, n=4, gap=.5):   # paws meet in front of her tummy, on the beat
    for k in range(n):
        u = t + k * gap
        barm("L", -38, u, .09, "power2.in"); barm("R", 38, u + .02, .09, "power2.in")
        barm("L", -8, u + .14, .16, "power2.out"); barm("R", 8, u + .16, .16, "power2.out")

# ---- dough / props (attr-transform only on wrappers that carry a transform)
DS = {"sx": 1.0, "sy": 1.0}
def dough(t, sx, sy, d=.12, ease="power2.out"):
    a = f"matrix({DS['sx']:.3f},0,0,{DS['sy']:.3f},0,0)"; b = f"matrix({sx:.3f},0,0,{sy:.3f},0,0)"
    tl(f'tl.fromTo("#doughs",{{attr:{{transform:"{a}"}}}},{{attr:{{transform:"{b}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    DS.update(sx=sx, sy=sy)
def puff(t, big=False):
    s1 = 1.6 if big else .9
    tl(f'tl.fromTo("#puffz",{{attr:{{transform:"scale(.2)"}},opacity:1}},{{attr:{{transform:"scale({s1})"}},opacity:0,duration:{.9 if big else .5},ease:"power2.out",immediateRender:false}},{f(t)});')
def pat(t, flat=False, puffit=True):
    """one THAP: trunk up -> down onto the dough -> up; dough squashes and settles"""
    base = (1.45, .52) if flat else (1.0, 1.0)
    trunk(-42, t - .16, .1, "power2.out"); trunk(4, t - .05, .07, "power2.in"); trunk(-30, t + .06, .18, "power2.out")
    dough(t, base[0] * 1.14, base[1] * .78, .05, "power2.in"); dough(t + .07, *base, .2, "back.out(3)")
    if puffit: puff(t)
def letter(i, t): tl(f'tl.fromTo("#{i}",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.3,ease:"back.out(2.5)",immediateRender:false}},{f(t)});')
def letter_off(i, t): tl(f'tl.to("#{i}",{{attr:{{transform:"scale(0)"}},duration:.15}},{f(t)});')
def pin_roll(t0, t1):
    tl(f'tl.set("#pin",{{opacity:1}},{f(t0)}); tl.fromTo("#pinx",{{attr:{{transform:"translate(0,-60)"}}}},{{attr:{{transform:"translate(0,0)"}},duration:.2,ease:"power2.in",immediateRender:false}},{f(t0)});')
    n = max(2, int((t1 - t0 - .3) / .5))
    for k in range(n):
        u = t0 + .2 + k * .5; x0, x1 = (-46, 46) if k % 2 == 0 else (46, -46)
        if k == 0: x0 = 0
        tl(f'tl.fromTo("#pinx",{{attr:{{transform:"translate({x0},0)"}}}},{{attr:{{transform:"translate({x1},0)"}},duration:.48,ease:"sine.inOut",immediateRender:false}},{f(u)});')
    tl(f'tl.to("#pinx",{{attr:{{transform:"translate(0,-70)"}},duration:.2,ease:"power2.out"}},{f(t1)}); tl.set("#pin",{{opacity:0}},{f(t1+.2)});')
def oven_door(t, s, d=.3):
    ty = 1535 * (1 - s)
    tl(f'tl.to("#odoor",{{attr:{{transform:"matrix(1,0,0,{s},0,{ty:.1f})"}},duration:{d},ease:"power2.inOut"}},{f(t)});')
ARM = {"p": (1250, 1640), "r": -8}
def arm_to(t, p, d, r=None, ease="power2.inOut"):
    r = ARM["r"] if r is None else r
    tl(f'tl.fromTo("#marm",{{attr:{{transform:"translate({ARM["p"][0]},{ARM["p"][1]}) rotate({ARM["r"]})"}}}},{{attr:{{transform:"translate({p[0]},{p[1]}) rotate({r})"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    ARM.update(p=p, r=r)

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set("#spk",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-42}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#cam",{transformOrigin:"0px 0px"}); gsap.set("#gwrap .pup",{x:6,y:11}); gsap.set(".mpup",{x:4,y:4}); gsap.set(".bpup",{x:10,y:6});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.97,scaleX:1.012,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0);')
    tl(f'tl.to("#sunpatch",{{opacity:.55,duration:2,yoyo:true,repeat:{int(DUR/2)-1},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 5.2 + k * 3.3
        if t > DUR - 1.5: break
        ear_flap(t)
    C = CUE
    # ===== HOOK: frame 1 = trunk up over the dough ball; THAP + flour puff
    tl('tl.set("#wHook",{opacity:1,scale:.9},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    pat(.32, puffit=False); puff(.32, True); tl('tl.to("#g-flour",{opacity:1,duration:.08},0.34); tl.to("#g-flour",{opacity:0,duration:.8},3.2);')
    tl('tl.fromTo("#gwrap .pup",{scaleY:1},{scaleY:.1,transformOrigin:"50% 50%",duration:.07,yoyo:true,repeat:3},0.5);')  # blinks the flour away
    happy(C["h1"] + .55, END("h1") + .2); g_hop(C["h1"] + .6, 18)
    b_hop(.36, 30); blook(12, .36, 4)
    mithu_talk(C["m1"], D["m1"]); pulse("wHook", C["m1"]); mlook(5, C["m1"], 5); look(-12, C["m1"], -12)
    word_out("wHook", C["g1"] - .05)
    # g1: mime pat, then roll; Bunny claps
    g = C["g1"]; card("wSing", g + .05, C["v1"] - .05); look(0, g, 2); pat(g + .15, puffit=False); trunk(-20, g + .6, .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-20}},{{rotation:-8,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(g+.8)});')
    trunk(-34, END("g1") - .1, .25, "power2.inOut"); ears(g, 10, .2); ears(g + .6, 0, .3); b_clap(g + .3, 3)
    # ===== HINDI VERSE
    v = C["v1"]; card("wPat", v, C["v2"] - .05); look(4, v, 14)
    for k in range(4): pat(v + .02 + k * .5, puffit=(k % 2 == 0))
    pulse("wPat", v + 1.0)
    v = C["v2"]; card("wFast", v, C["v3"] - .05); look(-12, v, 6)
    for k in range(4): b_hop(v + k * .48, 26, .14)
    b_clap(v, 4, .48); dough(v, 1.06, .94, .12); dough(v + .25, 1.0, 1.0, .2, "back.out(3)")
    tl(f'tl.fromTo("#doughw",{{rotation:-6}},{{rotation:6,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(v)}); tl.to("#doughw",{{rotation:0,svgOrigin:"0 0",duration:.1}},{f(v+1.0)});')
    v = C["v3"]; card("wRoll", v, C["v4"] - .05); look(4, v, 14); trunk(-6, v, .2)
    pin_roll(v + .05, v + 1.35); dough(v + .25, 1.25, .7, .45, "sine.inOut"); dough(v + .75, 1.45, .52, .45, "sine.inOut")
    letter("lB", v + 1.62); pat(v + 1.6, flat=True, puffit=False)
    tl(f'')
    v = C["v4"]; card("wMom", v, C["e1"] - .05)
    look(13, v, -4); blook(12, v, -2); mlook(5, v, 4); garm("R", -40, v + .1, .25); garm("R", 0, v + 1.6, .3, "power2.inOut")
    barm("R", -96, v + .1, .2); barm("R", 0, v + 1.6, .25, "power2.inOut")
    tl(f'tl.fromTo("#olight",{{opacity:.15}},{{opacity:1,duration:.2,yoyo:true,repeat:3,immediateRender:false}},{f(v+.3)});')
    # ===== ENGLISH VERSE (kids chorus)
    v = C["e1"]; card("wE1", v, C["e2"] - .05); look(4, v, 14)
    for k in range(4): pat(v + .02 + k * .48, flat=True, puffit=(k % 2 == 1))
    b_clap(v, 4, .48)
    v = C["e2"]; card("wE2", v, C["e3"] - .05); look(-12, v, 6)
    for k in range(4): b_hop(v + k * .46, 30, .13)
    tl(f'tl.fromTo("#bstreak",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:5,immediateRender:false}},{f(v)});')
    v = C["e3"]; card("wE3", v, C["e4"] - .05); look(4, v, 14); trunk(-6, v, .2)
    pin_roll(v + .05, v + 1.0); pat(v + 1.3, flat=True, puffit=False)
    tl(f'tl.fromTo("#lB",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.4)"}},duration:.18,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(v+1.7)});')
    v = C["e4"]; card("wE4", v, C["g2"] - .05)
    garm("L", 70, v + .2, .25); garm("R", -70, v + .25, .25); happy(v + .3, v + 1.4)
    garm("L", 0, v + 1.4, .3, "power2.inOut"); garm("R", 0, v + 1.45, .3, "power2.inOut")
    look(13, v + 1.5, -4); blook(12, v + 1.5, -2)
    # ===== TWIST: B for whom?
    g = C["g2"]; card("wWho", g, C["b2"] - .05); look(-6, g, -14)
    tl(f'tl.to("#rgolu",{{rotation:-5,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(g)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(C["b1"])});')
    trunk(-62, g + .2, .3, "power2.out"); trunk(-34, END("g2") + .2, .3)
    tl(f'tl.fromTo("#lB",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.35)"}},duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(g+.2)});')
    b = C["b1"]; barm("R", -108, b - .05, .2); b_hop(b, 22); look(-13, b, 0); blook(12, b, 0)
    tl(f'tl.to("#b-armR",{{rotation:-92,svgOrigin:"60 -148",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(b+.2)});')
    nd = T["nod"]; tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:12,duration:.14,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(nd)});'); happy(nd, nd + .55)
    b = C["b2"]; card("wBun", b, C["m2"] - .05); barm("R", 0, b, .2); b_hop(b, 46); bhappy(b, END("b2") + .3)
    tl(f'tl.set("#lB",{{attr:{{transform:"scale(1.25)"}}}},{f(b)}); tl.to("#lB",{{attr:{{transform:"scale(1)"}},duration:.3}},{f(b+.2)});'); sparkle(b, DX - 62, DY - 40)
    # M for Mithu + hat #36 (paper cupcake case flips off the stack onto his head)
    h = T["hat"]; mlook(-4, h - .2, 5)
    fly("#capf", h - .45, (STACK[0], STACK[1] - 60), HAT_W, 0, -186, .8, 1.35 * MS, .55, 200)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(h+.1)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h+.1)});')
    m = C["m2"]; card("wMit", m, C["g4"] - .05); mithu_talk(m, D["m2"]); letter("lM", m + .1); sparkle(m + .1, DX, DY - 40)
    look(-13, m, -14); blook(4, m, -8)
    g = C["g4"]; card("wGolu", g, C["k1"] - .05); trunk(-6, g, .2); letter("lG", g + .45); sparkle(g + .45, DX + 62, DY - 40); trunk(-40, g + .9, .3)
    garm("L", 100, g + 1.2, .25); garm("R", -100, g + 1.25, .25); happy(g + 1.2, END("k1") + .2); g_hop(g + 1.3, 20)
    k = C["k1"]; card("wAll", k, C["g5"] - .05); cheer(k, END("k1") + .1); pulse("wAll", k + .3)
    garm("L", 0, END("k1"), .3, "power2.inOut"); garm("R", 0, END("k1") + .05, .3, "power2.inOut")
    # ===== OVEN = grown-ups only: Mummy's mitt arm
    a = T["arm"]; tl(f'tl.to("#tins",{{opacity:1,duration:.15}},{f(a)});'); sparkle(a, DX, DY - 30)
    tl(f'tl.to("#tins",{{attr:{{transform:"translate(764,{DY+6})"}},duration:.45,ease:"power2.inOut"}},{f(a+.35)});')
    tl(f'tl.to("#doughb, #lets",{{opacity:0,duration:.15}},{f(a)});')
    g = C["g5"]; card("wOven", g, C["r1"] - .1); look(13, g, -2); blook(12, g, -2); trunk(-50, g, .3)
    tl(f'tl.to("#rgolu",{{x:-70,duration:.35,ease:"power2.out"}},{f(g)});')
    oven_door(g + .4, -.22, .35)
    arm_to(a + .55, (778, DY - 18), .9, 0, "power2.out")
    gr = T["grab"] + .15; tl(f'tl.set("#tins",{{opacity:0}},{f(gr)}); tl.set("#atin",{{opacity:1}},{f(gr)});')
    arm_to(gr + .05, (OVEN[0] - 14, OVEN[1] + 34), .8, -2)
    io = T["inoven"]; tl(f'tl.set("#atin",{{opacity:0}},{f(io)});')
    arm_to(io + .05, (1250, 1600), .55, -8, "power2.in")
    oven_door(io + .1, 1, .3); tl(f'tl.to("#oglow",{{opacity:1,duration:.3}},{f(io+.3)}); tl.to("#olight",{{opacity:1,duration:.1}},{f(io+.3)});')
    tg = T["ting"]; tl(f'tl.fromTo("#oven",{{y:0}},{{y:-8,duration:.08,yoyo:true,repeat:3,immediateRender:false}},{f(tg)});')
    tl(f'tl.to("#rgolu",{{x:0,duration:.35,ease:"power2.inOut"}},{f(tg)});'); tl(f'tl.to("#oglow",{{opacity:0,duration:.3}},{f(tg+.2)});')
    # ===== three little cakes B·M·G + recap
    ck = T["cakes"]
    for j, kk in enumerate("BMG"):
        tl(f'tl.fromTo("#c{kk}",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.35,ease:"back.out(2.2)",immediateRender:false}},{f(ck+.12*j)});')
    sparkle(ck + .12, CAKES["M"][0], DY - 50); happy(ck, ck + .8); bhappy(ck + .1, ck + .9); g_hop(ck + .1, 22); b_hop(ck + .15, 34); look(4, ck, 14)
    r = C["r1"]; tl(f'tl.set("#wRec",{{opacity:1,scale:1}},{f(r)});'); word_out("wRec", C["x1"] - .05)
    on = [0, .38, .7]
    for j in range(3):
        u = r + D["r1"] * on[j]
        tl(f'tl.fromTo("#rp{j}",{{opacity:0,y:40,scale:.6}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(u)});')
        for v2 in (C["r2"] + D["r2"] * j / 6, C["r2"] + D["r2"] * (j + 3) / 6):
            tl(f'tl.fromTo("#rp{j}",{{scale:1}},{{scale:1.1,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(v2)});')
    pat(r + .1, puffit=False); trunk(-6, r + D["r1"] * .4, .2); trunk(-34, r + D["r1"] * .72, .2)
    mithu_talk(C["r2"], D["r2"]); look(-13, C["r2"], -14)
    # ===== ask the viewer (cakes B·M·G stay visible), pause
    x = C["x1"]; card("wYou", x, C["x2"] - .05); look(0, x, 4); blook(6, x, 2); mlook(2, x, 3)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(C["x2"]-.2)});')
    for j, kk in enumerate("BMG"):
        tl(f'tl.fromTo("#c{kk}",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.12)"}},duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(T["pause"]+.1+.3*j)});')
    # ===== again -> reset to frame 1
    x = C["x2"]; word_in("wAgain", x); word_out("wAgain", T["loop"] - .1); happy(x, END("x2"))
    bk = T["back"]
    for j, kk in enumerate("BMG"):
        tl(f'tl.to("#c{kk}",{{attr:{{transform:"scale(0)"}},duration:.2,ease:"power2.in"}},{f(bk+.1*j)});')
    sparkle(bk + .1, DX, DY - 40)
    for i in ("lB", "lM", "lG"): letter_off(i, bk)
    dough(bk, 1.0, 1.0, .01); tl(f'tl.set("#doughb, #lets",{{opacity:1}},{f(bk+.25)});')
    tl(f'tl.fromTo("#doughs",{{attr:{{transform:"matrix(0.2,0,0,0.2,0,0)"}}}},{{attr:{{transform:"matrix(1,0,0,1,0,0)"}},duration:.35,ease:"back.out(2)",immediateRender:false}},{f(bk+.25)});')
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(bk)}); tl.set("#m-hat",{{opacity:0}},{f(bk+.2)});')
    fly("#capf", bk + .2, HAT_W, (STACK[0], STACK[1] - 60), -186, 0, 1.35 * MS, .8, .5, 120)
    lp = T["loop"]; trunk(-42, lp - .2, .25, "power2.out"); look(6, lp - .3, 11); blook(10, lp - .3, 6); mlook(4, lp - .3, 4)
    tl(f'tl.fromTo("#wHook",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
    # blinks (offset, never in unison)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.5)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+2.2)});')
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
    kb = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]
    lipsync(kb, "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

def kitchen():
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{"#e3f1ee" if (x//60 + y//60) % 2 else "#cfe6e2"}"/>' for x in range(0, 1080, 60) for y in range(1290, 1400, 60))
    floor = "".join(f'<rect x="{x}" y="{y}" width="118" height="78" fill="{"#f6c9a0" if (x//120 + y//80) % 2 else "#e9a877"}"/>' for x in range(0, 1080, 120) for y in range(1500, 2160, 80))
    sun = ('<g id="sunface"><circle cx="290" cy="958" r="58" fill="url(#gSun)" opacity=".35"/><circle cx="290" cy="958" r="40" fill="url(#gSun)"/>'
           '<circle cx="278" cy="952" r="4.5" fill="#8a4a12"/><circle cx="302" cy="952" r="4.5" fill="#8a4a12"/><path d="M278,968 q12,10 24,0" stroke="#8a4a12" stroke-width="4" fill="none" stroke-linecap="round"/>'
           '<circle cx="270" cy="964" r="5" fill="#ff9aa2" opacity=".7"/><circle cx="310" cy="964" r="5" fill="#ff9aa2" opacity=".7"/></g>')
    win = ('<g transform="translate(0,40)"><rect x="56" y="866" width="320" height="372" rx="26" fill="url(#gWood)"/><rect x="74" y="884" width="284" height="336" rx="16" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)">{sun}<g fill="#ffffff" opacity=".9"><ellipse cx="140" cy="1000" rx="46" ry="18"/><ellipse cx="166" cy="988" rx="30" ry="18"/></g>'
           '<g filter="url(#fblur)"><ellipse cx="130" cy="1200" rx="110" ry="36" fill="#b9d3a0"/><ellipse cx="300" cy="1206" rx="120" ry="36" fill="#cfc3e6"/></g></g>'
           '<rect x="210" y="884" width="12" height="336" fill="url(#gWood)"/><rect x="74" y="1046" width="284" height="12" fill="url(#gWood)"/>'
           '<path d="M50,862 Q120,960 92,1210 L44,1210 Z" fill="#ffffff" opacity=".9"/><path d="M382,862 Q312,960 340,1210 L388,1210 Z" fill="#ffffff" opacity=".9"/>'
           '<path d="M50,862 Q120,960 92,1210" stroke="#d7c8f0" stroke-width="6" fill="none"/><path d="M382,862 Q312,960 340,1210" stroke="#d7c8f0" stroke-width="6" fill="none"/>'
           '<rect x="40" y="848" width="356" height="22" rx="11" fill="#8a5fb8"/><rect x="40" y="1230" width="356" height="22" rx="10" fill="url(#gWood)"/></g>')
    jars = ('<g transform="translate(560,1290)"><rect x="-30" y="-92" width="60" height="92" rx="16" fill="url(#gJar)"/><rect x="-34" y="-104" width="68" height="18" rx="7" fill="#ff7a59"/><rect x="-24" y="-40" width="48" height="36" rx="10" fill="#ffffff" opacity=".9"/></g>'
            '<g transform="translate(630,1290)"><rect x="-18" y="-62" width="36" height="62" rx="12" fill="url(#gJar)"/><rect x="-21" y="-72" width="42" height="14" rx="6" fill="#4fb3ff"/><rect x="-12" y="-30" width="24" height="24" rx="6" fill="#ffd36a"/></g>'
            '<g transform="translate(700,1290)"><rect x="-26" y="-78" width="52" height="78" rx="14" fill="url(#gJar)"/><rect x="-30" y="-88" width="60" height="16" rx="6" fill="#5fd66f"/><rect x="-18" y="-40" width="36" height="30" rx="8" fill="#f2b866"/></g>')
    shelf = '<rect x="510" y="1288" width="230" height="16" rx="6" fill="url(#gWood)"/>'
    counter = ('<rect x="0" y="1400" width="1080" height="34" rx="8" fill="url(#gCounter)"/><rect x="0" y="1430" width="1080" height="80" fill="#2a9a90"/>'
               '<rect x="0" y="1430" width="1080" height="10" fill="#1f7a72" opacity=".6"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#f2c08a"/>' for x in range(60, 1080, 120) for y in range(560, 1280, 120) if not (40 < x < 400 and 840 < y < 1260))
    n = 13; pts = [(x, 560 + 70 * math.sin(math.pi * ((x % 360) / 360))) for x in range(0, 1081, 45)]
    wire = "M" + " L".join(f"{x},{y:.0f}" for x, y in pts); cols = ["#ffd23f", "#ff6fa5", "#4fb3ff", "#5fd66f"]
    bulbs = "".join(f'<g class="{"bulbA" if i%2 else "bulbB"}"><circle cx="{x}" cy="{y+18:.0f}" r="24" fill="{cols[i%4]}" opacity=".22"/><circle cx="{x}" cy="{y+16:.0f}" r="12" fill="{cols[i%4]}"/><circle cx="{x-4}" cy="{y+11:.0f}" r="4" fill="#fff" opacity=".8"/></g>' for i, (x, y) in enumerate(pts))
    lights = f'<path d="{wire}" stroke="#4a6a5a" stroke-width="5" fill="none"/>{bulbs}'
    patch = '<g id="sunpatch" opacity=".8" style="mix-blend-mode:screen"><ellipse cx="330" cy="1820" rx="300" ry="70" fill="url(#gSunPatch)"/><path d="M90,1238 L360,1238 L560,1800 L110,1800Z" fill="#fff6d0" opacity=".12"/></g>'
    return (f'<rect width="1080" height="1520" fill="url(#gWall)"/><g opacity=".35">{dots}</g>{tiles}{win}{shelf}{jars}{counter}'
            f'<rect x="0" y="1500" width="1080" height="660" fill="#f6c9a0"/>{floor}'
            f'<rect x="0" y="1500" width="1080" height="14" fill="#b07a55" opacity=".5"/>{lights}{patch}')

def oven():
    return f'<g transform="translate(-40,0)">' + oven_inner() + '</g>'
def oven_inner():
    knob = lambda y: f'<circle cx="1016" cy="{y}" r="15" fill="#fff6ee"/><rect x="1013" y="{y-12}" width="6" height="12" rx="3" fill="#d8432f"/>'
    cab = ('<g><rect x="790" y="1560" width="290" height="360" rx="14" fill="url(#gTable)"/><rect x="806" y="1590" width="124" height="300" rx="12" fill="#f2c08a"/><rect x="944" y="1590" width="124" height="300" rx="12" fill="#f2c08a"/>'
           '<circle cx="912" cy="1740" r="9" fill="#a8693a"/><circle cx="962" cy="1740" r="9" fill="#a8693a"/><rect x="784" y="1552" width="302" height="18" rx="8" fill="#c98a4e"/></g>')
    body = (f'<g id="oven"><g filter="url(#f3d)"><rect x="812" y="1360" width="246" height="196" rx="28" fill="url(#gOven)"/></g>'
            '<rect x="828" y="1388" width="164" height="150" rx="14" fill="#3a2440"/>'
            '<g id="oglow" opacity="0"><rect x="836" y="1396" width="148" height="134" rx="10" fill="url(#gOvenIn)"/></g>'
            '<path d="M840,1480 H980 M840,1440 H980" stroke="#7a5a6a" stroke-width="4" opacity=".7"/>'
            '<g id="odoor" transform="matrix(1,0,0,1,0,0)"><rect x="828" y="1388" width="164" height="150" rx="14" fill="#ffd2c8"/><rect x="842" y="1402" width="136" height="104" rx="10" fill="#4a2e4a" opacity=".85"/>'
            '<path d="M852,1414 l30,0 M852,1424 l18,0" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/><rect x="850" y="1514" width="120" height="12" rx="6" fill="#c9c9d6"/></g>'
            f'{knob(1410)}{knob(1460)}<circle id="olight" cx="1016" cy="1508" r="8" fill="#ffd23f" opacity=".2"/>'
            '<ellipse cx="880" cy="1376" rx="46" ry="8" fill="#fff" opacity=".35"/></g>')
    return cab + body

def table():
    return ('<g><rect x="330" y="1724" width="450" height="30" rx="12" fill="url(#gTable)"/><rect x="330" y="1750" width="450" height="12" rx="6" fill="#8f5528" opacity=".5"/>'
            '<rect x="356" y="1758" width="24" height="170" rx="10" fill="#a8693a"/><rect x="730" y="1758" width="24" height="170" rx="10" fill="#a8693a"/>'
            '<ellipse cx="555" cy="1724" rx="230" ry="8" fill="#ffe3bd" opacity=".5"/>'
            f'<g id="doughg"><rect x="{DX-115}" y="{DY-4}" width="230" height="16" rx="8" fill="url(#gWood)"/><ellipse cx="{DX}" cy="{DY+2}" rx="110" ry="7" fill="#f4dcb0" opacity=".8"/></g>'
            f'<g transform="translate({STACK[0]},{STACK[1]})">' + "".join(f'<g transform="translate({k*3},{-k*7})">{case_svg(.62)}</g>' for k in range(3)) + '</g></g>')

def dough_g():
    return (f'<g id="doughb" transform="translate({DX},{DY})"><g id="doughw"><g id="doughs" transform="matrix(1,0,0,1,0,0)">'
            '<g id="doughgg"><ellipse cx="0" cy="-36" rx="68" ry="40" fill="url(#gDough)"/><ellipse cx="-22" cy="-56" rx="20" ry="9" fill="#fff" opacity=".7"/>'
            '<circle cx="18" cy="-24" r="3" fill="#e9c88e"/><circle cx="-30" cy="-20" r="2.5" fill="#e9c88e"/></g></g></g></g>'
            f'<g transform="translate({DX},{DY})"><g id="lets">' + "".join(
                f'<g transform="translate({x},-22)"><g id="{i}" transform="scale(0)"><text x="0" y="14" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="46" fill="{c}" stroke="#ffffff" stroke-width="7" paint-order="stroke">{ch}</text></g></g>'
                for i, ch, x, c in (("lB", "B", -62, "#c2185b"), ("lM", "M", 0, "#2e9d4f"), ("lG", "G", 62, "#3b6fd6"))) + '</g></g>')

def tin_svg(letters=True):
    lt = "".join(f'<text x="{x}" y="-20" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="34" fill="{c}" stroke="#fff" stroke-width="5" paint-order="stroke">{ch}</text>' for ch, x, c in (("B", -50, "#c2185b"), ("M", 0, "#2e9d4f"), ("G", 50, "#3b6fd6"))) if letters else ""
    return ('<path d="M-104,-36 L-92,8 Q0,22 92,8 L104,-36Z" fill="url(#gTin)"/><ellipse cx="0" cy="-36" rx="104" ry="20" fill="#c9d3de"/>'
            f'<ellipse cx="0" cy="-36" rx="94" ry="15" fill="url(#gDough)"/>{lt}<path d="M-96,-20 Q0,-6 96,-20" stroke="#ffffff" stroke-width="4" fill="none" opacity=".6"/>')

def arm_svg():
    return ('<g id="marm" transform="translate(1250,1640) rotate(-8)">'
            '<rect x="40" y="-46" width="700" height="92" rx="46" fill="url(#gArm)"/><path d="M80,-30 H700" stroke="#e3ecff" stroke-width="10" stroke-linecap="round" opacity=".5"/>'
            '<rect x="40" y="-56" width="56" height="112" rx="22" fill="#ffffff"/><path d="M50,-50 V50 M66,-54 V54 M82,-50 V50" stroke="#e6e6ee" stroke-width="4"/>'
            '<g filter="url(#f3d)"><path d="M48,-52 C-10,-70 -78,-48 -84,6 C-88,52 -30,72 48,52Z" fill="url(#gMitt)"/><ellipse cx="-34" cy="-58" rx="24" ry="36" fill="url(#gMitt)" transform="rotate(-30 -34 -58)"/></g>'
            '<path d="M-60,-10 L20,-30 M-62,20 L30,0 M-40,44 L36,30 M-30,-40 L-10,40 M10,-48 L24,46" stroke="#ff9a8a" stroke-width="3" opacity=".6"/>'
            f'<g id="atin" opacity="0" transform="translate(-6,-8) scale(.9)">{tin_svg()}</g></g>')

def html():
    build()
    conf = ""
    spk = ('<g id="spk" transform="translate(0,0)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({84*math.cos(a):.0f},{84*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    random.seed(43)
    puffs = "".join(f'<circle cx="{random.uniform(-90,90):.0f}" cy="{random.uniform(-110,10):.0f}" r="{random.uniform(26,48):.0f}" fill="#ffffff" opacity=".9"/>' for _ in range(10))
    puff_g = f'<g transform="translate({DX},{DY-40})"><g id="puffz" opacity="0" transform="scale(.2)"><g filter="url(#fsoft)">{puffs}</g></g></g>'
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    golu = f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
    stool = (f'<g><ellipse cx="{BUN[0]}" cy="{BUN[1]+62}" rx="90" ry="14" fill="#3a2e4a" opacity=".22"/><rect x="{BUN[0]-58}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/><rect x="{BUN[0]+40}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/>'
             f'<g filter="url(#f3d)"><ellipse cx="{BUN[0]}" cy="{BUN[1]+4}" rx="82" ry="22" fill="url(#gStool)"/></g></g>')
    bunny = f'<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    streak = f'<g id="bstreak" opacity="0"><path d="M{BUN[0]-110},{BUN[1]-120} h-60 M{BUN[0]-110},{BUN[1]-80} h-90 M{BUN[0]-110},{BUN[1]-40} h-50" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/></g>'
    pin = (f'<g id="pin" opacity="0" transform="translate({DX},{DY-52})"><g id="pinx" transform="translate(0,0)">'
           '<rect x="-128" y="-10" width="40" height="20" rx="10" fill="#a86a36"/><rect x="88" y="-10" width="40" height="20" rx="10" fill="#a86a36"/>'
           '<g id="pinr"><rect x="-92" y="-17" width="184" height="34" rx="17" fill="url(#gPin)"/></g><rect x="-80" y="-12" width="140" height="7" rx="3" fill="#fff" opacity=".35"/></g></g>')
    tins = f'<g id="tins" opacity="0" transform="translate({DX},{DY+6})">{tin_svg()}</g>'
    cakes = "".join(f'<g transform="translate({x},{DY+6})"><g id="c{k}" transform="scale(0)"><g filter="url(#f3d)">{cupcake(k, c)}</g></g></g>' for k, (x, c) in CAKES.items())
    capf = f'<g id="capf" opacity="0" transform="{tfr(STACK[0], STACK[1]-60, 0, .8)}">{case_svg(1.0, True)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipWin"><rect x="74" y="924" width="284" height="336" rx="16"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#e9a877"/>
<g id="shiftall" transform="translate(-198,-792) scale(1.32)">
{kitchen()}
{oven()}
{mithu}
{golu}
{table()}
{dough_g()}
{pin}
{tins}
{cakes}
{puff_g}
{stool}
{bunny}
{streak}
{arm_svg()}
{capf}
{spk}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#fff0d8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:150px;width:780px;top:340px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:108px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:68px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.word .pill{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:10px 34px 16px}
.pills{display:flex;gap:18px;justify-content:center}.pills .p{background:rgba(255,255,255,.95);border-radius:40px;padding:14px 10px 18px;width:300px;opacity:0;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.pills .ph{font-size:66px;font-weight:800;line-height:1.12}.pills .pe{font-size:52px;font-weight:800;line-height:1.05}
.badge{position:absolute;top:274px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#d81b60;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .hi,.word .en').forEach(function(el){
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
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam">{svg}</div><div id="ovl">{overlays()}</div></div>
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
