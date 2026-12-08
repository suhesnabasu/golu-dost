"""Golu & Dost Ep 27 — गोलू की पहेली #5: परछाईं पहचानो | Guess the Shadow
(soft-3D glossy, Golu's PLAYROOM on a winter evening with a glowing bedsheet "shadow theatre").
usage: python3 gen_episode.py <project dir>   (needs timing.json, mithu_src.txt, bunny_v2.svg.txt next to this file and <proj>/assets/lips.json)
Built from src_Ep025 (helpers, Chunmun, Oonie, Bunny v2, Mithu) + src_Ep021 (playroom) + src_Ep026 (Golu scarf tail)."""
import json, math, sys, os, random, re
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
assert FLAP in GOLU   # signature YELLOW bow-knot left of the collar + Ep26 scarf tail
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

# ---------------- props (glossy, no outlines) ----------------
def kite(s=1.0):
    bows = "".join(f'<g transform="translate({x},{y})"><path d="M0,0 l-22,-12 l0,24z M0,0 l22,-12 l0,24z" fill="{c}"/><circle r="6" fill="{c}"/></g>'
                   for x, y, c in ((-8, 236, "#ffd23f"), (22, 296, "#4fc3f7"), (-6, 352, "#ff5e7e")))
    return (f'<g transform="scale({s})">'
            '<path d="M0,170 C-30,220 30,250 0,300 C-26,340 20,360 -4,392" stroke="#8a6fb0" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'{bows}'
            '<path d="M0,-150 L110,0 L0,0Z" fill="#4fc3f7"/><path d="M0,-150 L-110,0 L0,0Z" fill="#ff5e7e"/>'
            '<path d="M-110,0 L0,170 L0,0Z" fill="#ffd23f"/><path d="M110,0 L0,170 L0,0Z" fill="#ff8fb3"/>'
            '<path d="M0,-150 L0,170 M-110,0 L110,0" stroke="#b07a52" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M-14,-118 L-70,-20" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".5"/>'
            '<circle r="12" fill="#b07a52"/></g>')
def bell(s=1.0):
    return (f'<g transform="scale({s})">'
            '<path d="M-26,-150 a26,26 0 1 1 52,0" stroke="#c98a2a" stroke-width="12" fill="none"/>'
            '<circle cx="0" cy="96" r="30" fill="url(#gBellK)"/>'
            '<path d="M0,-132 C-70,-132 -86,-60 -92,10 C-96,52 -120,62 -130,84 L130,84 C120,62 96,52 92,10 C86,-60 70,-132 0,-132Z" fill="url(#gBell)"/>'
            '<rect x="-138" y="74" width="276" height="26" rx="13" fill="#e0a020"/>'
            '<path d="M-44,-100 C-66,-70 -72,-20 -74,30" stroke="#fff6c0" stroke-width="14" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<path d="M-92,30 L92,30" stroke="#d8941a" stroke-width="8" opacity=".6"/></g>')
def umb_closed(s=1.0):
    return (f'<g transform="scale({s})">'
            '<path d="M0,40 L0,200 Q0,250 -40,250 Q-74,250 -74,214" stroke="#7a4a2a" stroke-width="18" fill="none" stroke-linecap="round"/>'
            '<path d="M0,-200 L34,30 Q0,60 -34,30Z" fill="url(#gUmb)"/>'
            '<path d="M-20,20 Q0,40 22,18" stroke="#5a32b8" stroke-width="8" fill="none"/><circle cx="0" cy="-206" r="10" fill="#ffd23f"/>'
            '<path d="M-6,-150 L-18,10" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".45"/></g>')
def umb_open(s=1.0):
    sc = "".join(f'<path d="M{x},20 q35,34 70,0" fill="url(#gUmb)"/>' for x in range(-210, 210, 70))
    return (f'<g transform="scale({s})">'
            '<path d="M0,-150 L0,200 Q0,250 -40,250 Q-74,250 -74,214" stroke="#7a4a2a" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M-210,20 C-206,-110 -110,-170 0,-170 C110,-170 206,-110 210,20Z" fill="url(#gUmb)"/>{sc}'
            '<path d="M0,-170 C-50,-120 -70,-60 -70,20 M0,-170 C50,-120 70,-60 70,20" stroke="#6a3fd0" stroke-width="7" fill="none" opacity=".7"/>'
            '<path d="M-150,-60 C-120,-120 -70,-150 -20,-156" stroke="#ffffff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".45"/>'
            '<circle cx="0" cy="-180" r="12" fill="#ffd23f"/></g>')
def torch_prop():
    return ('<g><ellipse cx="0" cy="34" rx="80" ry="12" fill="#3a2e4a" opacity=".22"/>'
            '<rect x="-70" y="-26" width="120" height="52" rx="24" fill="url(#gTorch)"/>'
            '<path d="M44,-38 L84,-46 L84,46 L44,38Z" fill="#2f6fc0"/><ellipse cx="84" cy="0" rx="12" ry="46" fill="#fff6c0"/>'
            '<rect x="-30" y="-36" width="26" height="14" rx="6" fill="#ffd23f"/><rect x="-60" y="-16" width="90" height="10" rx="5" fill="#ffffff" opacity=".4"/></g>')
def mini_kite(s):
    return (f'<g transform="scale({s})"><path d="M0,-150 L110,0 L0,0Z" fill="#4fc3f7"/><path d="M0,-150 L-110,0 L0,0Z" fill="#ff5e7e"/>'
            '<path d="M-110,0 L0,170 L0,0Z" fill="#ffd23f"/><path d="M110,0 L0,170 L0,0Z" fill="#ff8fb3"/>'
            '<path d="M0,-150 L0,170 M-110,0 L110,0" stroke="#b07a52" stroke-width="9" stroke-linecap="round"/>'
            '</g>')

MITHU = open(f"{HERE}/mithu_src.txt").read()
# Mithu's 20th hat: the paper KITE (tail drapes BEHIND him, never round his neck; clear of his eyes)
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(6,-292) rotate(-14)">{mini_kite(.6)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')
MOUSE = P.mouse()
MOUSE_SH = re.sub(r' id="[^"]*"', '', MOUSE)
MOUSE2 = MOUSE.replace('id="mo-', 'id="mo2-')       # id-free copy for the shadow

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + P.DEFS + O.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gMoon", [(0, "#fffbe6"), (.7, "#fff0b0"), (1, "#f2d77a")], "40%", "35%", "70%"),
    rg("gLamp", [(0, "#fff4c8"), (.45, "#ffe08a66"), (1, "#ffe08a00")], "50%", "50%", "50%"),
    rg("gSheetGlow", [(0, "#fff1b8"), (.45, "#ffe9a8cc"), (1, "#ffe9a800")], "50%", "50%", "50%"),
    rg("gBell", [(0, "#fff3a8"), (.5, "#f5c542"), (1, "#c98a1a")], "38%", "30%", "75%"),
    rg("gBellK", [(0, "#d8a040"), (1, "#8a5a1a")], "40%", "35%", "70%"),
    rg("gUmb", [(0, "#c9b2ff"), (.55, "#8e6cf0"), (1, "#5a32b8")], "38%", "25%", "80%"),
    rg("gPouf", [(0, "#ffb3cf"), (.6, "#f06a9a"), (1, "#c83f70")], "40%", "30%", "75%"),
    rg("gBeam", [(0, "#fff6c8cc"), (1, "#fff6c800")], "50%", "100%", "100%"),
    lg("gTorch", [(0, "#7fb8ff"), (.5, "#4a8fe0"), (1, "#2a62b8")]),
    lg("gWall", [(0, "#ffefdc"), (.7, "#f9e2c6"), (1, "#f2d2ae")]),
    lg("gWin", [(0, "#2d3f8e"), (.55, "#5b6fb8"), (1, "#f2a89a")]),
    lg("gFloor", [(0, "#eebb85"), (1, "#d99a5f")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gCurt", [(0, "#cbbcff"), (1, "#9c86f0")]),
    lg("gSheet", [(0, "#fffbf2"), (1, "#fff3dc")], 1, 0),
    lg("gCup", [(0, "#7fd6c8"), (1, "#3fa79b")]),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fshadow" x="-20%" y="-20%" width="140%" height="140%"><feFlood flood-color="#5e557a"/><feComposite in2="SourceAlpha" operator="in"/><feGaussianBlur stdDeviation="3"/></filter>',
])

# ---- layout (screen coords, no world zoom)
GX, GY, GS = 430, 1792, .78
OX, OY, OS = 132, 1722, .5                     # Oonie (feet at OY)
BUN = (792, 1652); BS = .55                    # Bunny on a pink pouf
MI = (148, 1006); MS = .62                     # Mithu on the toy cupboard, facing right
SH = (232, 700, 868, 1500)                     # bedsheet box x0,y0,x1,y1
SC = (552, 1010)                               # shadow / reveal centre
MZ_HID, MZ_PEEK, MS_C = (800, 1496), (916, 1496), .85
TORCH_IN, TORCH_OUT = (640, 1500), (650, 1810)
MZ_FRONT = (708, 1654); MZ_FLOOR = (660, 1880)
def gp(x, y): return (GX + GS * x, GY + GS * y)
HAT_W = (MI[0] + 6 * MS, MI[1] - 292 * MS)
SHM_BIG, SHM_SMALL = (560, 1392, 0, 3.4), (838, 1496, 0, .95)
GSH = (418, 1446, 0, 1.12)                        # Golu's own shadow on the sheet (twist)

WORDS = [
    ("wWho", "ये कौन?", "Who's that?", "#6a1fc2", "#1565c0"),
    ("wShadow", "परछाईं", "Shadow", "#6a1fc2", "#1565c0"),
    ("wFact", "रोशनी के पास, बड़ी परछाईं!", "Near the light = big shadow!", "#e65100", "#1565c0"),
    ("wPlay", "परछाईं पहचानो!", "Guess the shadow!", "#d81b60", "#1565c0"),
    ("wAsk", "तुम बताओ!", "You tell!", "#2e7d32", "#1565c0"),
    ("wKite", "पतंग", "Kite", "#d81b60", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wBell", "घंटी", "Bell", "#c77700", "#1565c0"),
    ("wWell", "शाबाश, ऊनी!", "Well done, Oonie!", "#e65100", "#1565c0"),
    ("wUmb", "छाता", "Umbrella", "#6a1fc2", "#1565c0"),
    ("wWho2", "और ये कौन?", "And who's this?", "#6a1fc2", "#1565c0"),
    ("wMe", "ये तो मैं हूँ!", "That's me!", "#e65100", "#1565c0"),
    ("wYou", "तुम्हारी परछाईं कैसी है?", "What does your shadow look like?", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
PILLS = [("pK", "पतंग", "Kite", "#ff5e7e"), ("pB", "घंटी", "Bell", "#e0a020"), ("pU", "छाता", "Umbrella", "#8e6cf0")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #5 · Golu\'s Riddles</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    w += '<div id="pills">' + "".join(f'<div class="pill" id="{i}"><span class="dot" style="background:{c}"></span><div><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div></div>' for i, hi, en, c in PILLS) + '</div>'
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
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def llook(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.25,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def alllook(t, g=(0, -30), b=(-14, -12), l=(16, -10), m=(14, -8)):
    look(*g[:1], t, g[1]); blook(b[0], t + .05, b[1]); llook(l[0], t + .1, l[1]); mlook(m[0], t + .08, m[1])
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def garm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#g-armL", "-138 -170") if side == "L" else ("#g-armR", "138 -170")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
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
def cam(t, s, x=0, y=0, d=.45, ease="power2.inOut"):
    x = max(min(x, 0), round(1080 * (1 - s))); y = max(min(y, 0), round(1920 * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x},y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def cam_on(t, s, sx, sy, tx, ty, d=.45): cam(t, s, round(tx - sx * s), round(ty - sy * s), d)
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def l_ears(t, a, d=.35):   # Oonie ears: positive a = droop, negative = perk up
    tl(f'tl.to("#l-earL",{{rotation:{-a},svgOrigin:"-96 -8",duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#l-earR",{{rotation:{a},svgOrigin:"96 -8",duration:{d+.06},ease:"power2.out"}},{f(t+.07)});')
def l_earwave(t, n=3):
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:-48,svgOrigin:"96 -8",duration:.2,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def attr_to(sel, t, a, b, d, ease="power2.inOut"):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*a)}"}}}},{{attr:{{transform:"{tfr(*b)}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
def sparkle(t, x, y, sid="spk"):
    tl(f'tl.set("#{sid}",{{attr:{{transform:"translate({x},{y})"}}}},{f(t)}); tl.fromTo("#{sid}",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')
# ---- Chunmun (outer #mz = attr transform only; #mzw wobble; #mzs squash)
MZ = {"p": MZ_HID, "s": MS_C}
def mz_to(t, p, d, s=None, ease="power2.inOut"):
    s = MZ["s"] if s is None else s
    attr_to("#mz", t, (*MZ["p"], 0, MZ["s"]), (*p, 0, s), d, ease); MZ.update(p=p, s=s)
def scurry(t, d):
    n = max(1, int(d / .09))
    tl(f'tl.fromTo("#mzw",{{rotation:-7}},{{rotation:7,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:{n},ease:"none",immediateRender:false}},{f(t)}); tl.to("#mzw",{{rotation:0,svgOrigin:"0 0",duration:.08}},{f(t+d+.02)});')
def m_squash(t, a=.18):
    tl(f'tl.fromTo("#mzs",{{scaleX:1,scaleY:1}},{{scaleX:{1+a},scaleY:{1-a},svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def m_wave(t, hold=.8):
    tl(f'tl.to("#mo-armR",{{rotation:-130,svgOrigin:"36 -50",duration:.18,ease:"back.out(2)"}},{f(t)}); tl.to("#mo-armR",{{rotation:-105,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(t+.18)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.25}},{f(t+hold)});')
# ---- shadows on the sheet
def sh_in(sel, t, d=.35):
    tl(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:.72,duration:{d},ease:"power2.out",immediateRender:false}},{f(t)});')
def sh_out(sel, t, d=.3): tl(f'tl.to("{sel}",{{opacity:0,duration:{d},ease:"power2.in"}},{f(t)});')
def wiggle(sel, t, n=4, a=6):
    tl(f'tl.fromTo("{sel}",{{rotation:{-a}}},{{rotation:{a},transformOrigin:"50% 100%",duration:.18,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("{sel}",{{rotation:0,transformOrigin:"50% 100%",duration:.15}},{f(t+.18*n)});')
def reveal(sel, t):
    tl(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}z",{{attr:{{transform:"scale(0.4)"}}}},{{attr:{{transform:"scale(1)"}},duration:.4,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def gone(sel, t, d=.3):
    tl(f'tl.fromTo("{sel}z",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(0.3)"}},duration:{d},ease:"power3.in",immediateRender:false}},{f(t)}); tl.to("{sel}",{{opacity:0,duration:{d},ease:"power3.in"}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#spk, #spk2",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#cam",{transformOrigin:"0px 0px"}); gsap.set("#gwrap .pup",{x:6,y:-30}); gsap.set(".mpup",{x:12,y:-6}); gsap.set(".bpup",{x:-14,y:-12}); gsap.set(".lpup",{x:16,y:-10});')
    tl('gsap.set("#g-armL",{rotation:70,svgOrigin:"-138 -170"}); gsap.set("#g-armR",{rotation:-70,svgOrigin:"138 -170"}); gsap.set("#g-trunk",{rotation:-62,svgOrigin:"0 -352"}); gsap.set("#mz2",{opacity:0});'); tl('gsap.set("#shK, #shB, #shU, #shG",{opacity:0}); gsap.set("#oKite, #oBell, #oUmb, #uOpen, #torch, #beam",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:7,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#l-head",{{y:-6,duration:{BEAT*1.5},yoyo:true,repeat:{int(DUR/(BEAT*1.5))-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#twinkle",{{opacity:.35,duration:.75,yoyo:true,repeat:{int(DUR/.75)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#lampglow",{{opacity:.6,duration:1.5,yoyo:true,repeat:{int(DUR/1.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#sheetwave",{{skewX:1.2,transformOrigin:"50% 0%",duration:1.5,yoyo:true,repeat:{int(DUR/1.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mo-tail",{{rotation:10,svgOrigin:"30 -20",duration:.6,yoyo:true,repeat:{int(DUR/.6)},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3.3)):
        t = 3.0 + k * 3.3
        if t > DUR - 1.5: break
        ear_flap(t)
    # ===== HOOK: frame 1 = GIANT round-eared shadow on the glowing sheet; Golu jumps back "अरे! ये कौन?"
    tl('tl.set("#wWho",{opacity:1,scale:.9},0); tl.to("#wWho",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    g_hop(.08, 34); ears(.08, 18, .2); ears(.6, 0, .4)
    garm("L", 0, END("h1") - .2, .35, "power2.inOut"); garm("R", 0, END("h1") - .15, .35, "power2.inOut")
    trunk(-30, END("h1") - .2, .3, "power2.inOut")
    wiggle("#shMr", .5, 4, 4)
    word_out("wWho", END("m1") - .1)
    mithu_talk(CUE["m1"], D["m1"])
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:8,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE["m1"])});')
    # the shadow SHRINKS as Chunmun walks from the torch to the sheet, then the real Chunmun peeks out + waves
    sk = T["shrink"]
    attr_to("#shM", sk, SHM_BIG, SHM_SMALL, .75, "power2.inOut")
    alllook(sk, (14, 8), (-6, 2), (18, 2), (16, 6))
    pk = T["peek"]
    mz_to(pk, MZ_PEEK, .3, None, "back.out(1.6)"); scurry(pk, .3); m_squash(pk + .3)
    tl(f'tl.to("#shM",{{opacity:0,duration:.25}},{f(pk)});')
    m_wave(pk + .35, 1.1); mhappy(pk + .4, T["grow"])
    alllook(pk, (26, 8), (8, -4), (24, 6), (20, 8))
    # "हा-हा! चुनमुन की परछाईं!" — Golu giggles
    happy(CUE["g1"], END("g1") - .1)
    tl(f'tl.fromTo("#rgolu",{{rotation:-3}},{{rotation:3,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(CUE["g1"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.15}},{f(CUE["g1"]+1.0)});')
    bhappy(CUE["g1"] + .2, END("g1")); lhappy(CUE["g1"] + .3, END("g1"))
    # "परछाईं!" — kids "Shadow!"
    card("wShadow", CUE["g2"], END("k1") + .3)
    trunk(-58, CUE["g2"], .25); trunk(-30, END("k1"), .3, "power2.inOut")
    pulse("wShadow", CUE["k1"]); look(10, CUE["g2"], -30)
    # demo: Chunmun runs back to the torch → the shadow GROWS big again; "रोशनी के पास, बड़ी परछाईं!"
    gr = T["grow"]
    mz_to(gr, MZ_HID, .3); scurry(gr, .3)
    tl(f'tl.set("#shM",{{attr:{{transform:"{tfr(*SHM_SMALL)}"}}}},{f(gr+.25)});')
    tl(f'tl.to("#shM",{{opacity:.72,duration:.15}},{f(gr+.25)});')
    attr_to("#shM", gr + .35, SHM_SMALL, SHM_BIG, .8, "power2.inOut")
    card("wFact", CUE["f1"], END("f1") + .3)
    alllook(gr + .3, (0, -34), (-16, -14), (16, -12), (16, -8))
    hd = T["hide"]
    sh_out("#shM", END("f1") - .1, .3)
    # "चलो, परछाईं पहचानो!" — hop, arms up
    card("wPlay", CUE["g3"], T["s1"] + .3)
    g_hop(CUE["g3"] + .1, 30); garm("L", 110, CUE["g3"] + .05); garm("R", -110, CUE["g3"] + .1)
    garm("L", 0, END("g3"), .3, "power2.inOut"); garm("R", 0, END("g3") + .06, .3, "power2.inOut")
    b_hop(CUE["g3"] + .2, 28)
    # ===== RIDDLES
    def riddle(sh, s_t, clue, ask):
        sh_in(sh, s_t); wiggle(sh + "r", s_t + .3, 4, 6)
        alllook(s_t, (0, -34), (-16, -14), (16, -12), (16, -8))
        look(4, CUE[clue], -36)
        card("wAsk", T[ask], T[ask] + 1.15)
        tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(T[ask])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T[ask]+.85)});')
    # riddle 1 — kite: "ये हवा में उड़ती है!"
    riddle("#shK", T["s1"], "g4", "ask1")
    tl(f'tl.fromTo("#shKr",{{y:0}},{{y:-30,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE["g4"])});')
    # Bunny: raises her paw and WAITS "मेरी बारी?" — Golu nods — "पतंग!"
    b1 = CUE["b1a"]
    barm("R", -150, b1 - .2, .22); blook(-18, b1, -2)
    cam(b1 - .25, 1.06, -65, -100, .45)
    nd = T["nod"]; look(24, nd - .1, 10)
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:5,svgOrigin:"0 -240",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(nd)});')
    happy(nd, nd + .45)
    bhappy(CUE["b1b"], CUE["b1b"] + 1.0); b_hop(CUE["b1b"], 30); barm("R", 0, END("b1b") + .4, .3, "power2.inOut")
    cam(T["rev1"] - .05, 1.0, 0, 0, .45)
    sh_out("#shK", T["rev1"], .25); reveal("#oKite", T["rev1"]); sparkle(T["rev1"], SC[0], SC[1])
    card("wKite", T["rev1"], END("m2") + .1)
    happy(T["rev1"], T["rev1"] + 1.0)
    # the kite glides onto Mithu's head = hat #20
    fl = T["fly1"]
    tl(f'tl.set("#oKite",{{opacity:0}},{f(fl)}); tl.set("#kfly",{{opacity:1}},{f(fl)});')
    fly("#kfly", fl, (SC[0], SC[1]-90), HAT_W, 0, -14, 1.0, .6 / 1.05 * MS, T["hat"] - fl, 120)
    tl(f'tl.set("#kfly",{{opacity:0}},{f(T["hat"])}); tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    alllook(fl, (-22, -20), (-30, -14), (-6, -14), (-4, -16)); mlook(0, fl, -22)
    mithu_talk(CUE["m2"], D["m2"]); pulse("wKite", CUE["m2"])
    card("wHat", CUE["m3"], END("m3") + .2); mithu_talk(CUE["m3"], D["m3"])
    tl(f'tl.fromTo("#mlean",{{scaleX:1}},{{scaleX:1.08,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["m3"])});')
    alllook(CUE["m3"], (-20, -10), (-30, -8), (4, -10), (12, -4))
    # riddle 2 — bell: "ये बजती है… टन-टन!" (shadow swings)
    riddle("#shB", T["s2"], "g5", "ask2")
    tl(f'tl.fromTo("#shBr",{{rotation:-12}},{{rotation:12,transformOrigin:"50% 0%",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(T["s2"]+.45)}); tl.to("#shBr",{{rotation:0,transformOrigin:"50% 0%",duration:.2}},{f(T["s2"]+1.45)});')
    # Oonie: shy → brave: "घंटी!" (ears perk up)
    o1 = CUE["o1"]
    cam_on(o1 - .3, 1.15, OX + 40, OY - 200, 260, 1420, .45)
    l_ears(o1 - .25, -16, .3); llook(10, o1 - .2, -14)
    alllook(o1 - .1, (-30, 6), (-30, 4), (16, -12), (-2, 18))
    sh_out("#shB", T["rev2"], .25); reveal("#oBell", T["rev2"]); sparkle(T["rev2"], SC[0], SC[1] - 40)
    card("wBell", T["rev2"], END("m4") + .1)
    lhappy(o1 + .1, END("g8")); l_earwave(END("o1"), 2)
    cam(END("o1") + .2, 1.0, 0, 0, .45)
    tl(f'tl.fromTo("#oBellr",{{rotation:-16}},{{rotation:16,transformOrigin:"50% 0%",duration:.25,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(CUE["m4"])}); tl.to("#oBellr",{{rotation:0,transformOrigin:"50% 0%",duration:.2}},{f(CUE["m4"]+1.5)});')
    mithu_talk(CUE["m4"], D["m4"]); pulse("wBell", CUE["m4"])
    alllook(CUE["m4"], (6, -34), (-16, -14), (16, -12), (16, -8))
    # "शाबाश, ऊनी!" — Golu turns to Oonie, trunk wave
    card("wWell", CUE["g8"], END("g8") + .2, False)
    look(-30, CUE["g8"], 6); happy(CUE["g8"] + .1, END("g8"))
    tl(f'tl.to("#g-trunk",{{rotation:-60,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["g8"])}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(END("g8"))});')
    l_ears(END("g8"), 0, .3)
    gone("#oBell", T["out2"])
    # riddle 3 — umbrella: "ये बारिश में खुलता है!" (Golu mimes rain with his trunk)
    riddle("#shU", T["s3"], "g6", "ask3")
    tl(f'tl.fromTo("#g-trunk",{{rotation:-30}},{{rotation:-6,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(CUE["g6"]+.2)});')
    sh_out("#shU", T["rev3"], .25); reveal("#oUmb", T["rev3"]); sparkle(T["rev3"], SC[0], SC[1])
    card("wUmb", T["rev3"], END("m5") + .1)
    bhappy(CUE["k2"], END("k2") + .4); lhappy(CUE["k2"], END("k2") + .4); happy(CUE["k2"], END("k2") + .4)
    barm("L", 120, CUE["k2"], .18); barm("L", 0, END("k2") + .3, .3, "power2.inOut")
    # POP! it opens
    op = T["open"]
    tl(f'tl.set("#uClosed",{{opacity:0}},{f(op)}); tl.set("#uOpen",{{opacity:1}},{f(op)});')
    tl(f'tl.fromTo("#oUmbs",{{attr:{{transform:"scale(0.5,1.2)"}}}},{{attr:{{transform:"scale(1,1)"}},duration:.45,ease:"elastic.out(1,0.5)",immediateRender:false}},{f(op)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(op)});')
    g_hop(op, 22); ear_flap(op + .05); b_hop(op + .08, 26)
    mithu_talk(CUE["m5"], D["m5"]); pulse("wUmb", CUE["m5"])
    gone("#oUmb", T["out3"])
    # ===== TWIST: Chunmun pushes the torch out IN FRONT of Golu → the sheet glow dims, Golu's own BIG shadow appears
    to = T["torch"]
    tl(f'tl.set("#torch",{{opacity:1}},{f(to)});')
    attr_to("#torch", to, (*TORCH_IN, -90, .9), (*TORCH_OUT, -145, 1.0), .8, "power2.inOut")
    mz_to(to, (640, 1496), .4); scurry(to, .4)          # back Chunmun goes behind the sheet to the torch (hidden)
    tl(f'tl.set("#mz2",{{opacity:1}},{f(to+.75)});')
    attr_to("#mz2", to + .75, (*MZ_FLOOR, 0, .5), (*MZ_FLOOR, 0, .8), .2, "back.out(2)")
    m2a = (MZ_FLOOR[0] + 20, MZ_FRONT[1] - 140, 0, .8)
    attr_to("#mz2", to + 1.0, (*MZ_FLOOR, 0, .8), m2a, .22, "power2.out"); attr_to("#mz2", to + 1.22, m2a, (*MZ_FRONT, 0, .8), .2, "power2.in")
    alllook(to, (16, 16), (6, 14), (20, 14), (16, 16))
    bm = T["beam"]
    tl(f'tl.fromTo("#beam",{{opacity:0}},{{opacity:1,duration:.25,ease:"power2.out",immediateRender:false}},{f(bm)});')
    tl(f'tl.to("#sheetglow",{{opacity:.25,duration:.35}},{f(bm)});')
    sh_in("#shG", bm + .05, .4)
    swap("#mo2-eyes", "#mo2-happy", bm, T["back"])
    card("wWho2", CUE["b2"], min(END("b2") + .5, CUE["g7"] + .1))
    barm("R", -110, CUE["b2"] - .1, .2); barm("R", 0, END("b2") + .5, .3, "power2.inOut")
    alllook(CUE["b2"], (-10, -40), (-26, -16), (24, -14), (24, -10))
    # "हा-हा! ये तो मैं हूँ!" — Golu looks up at it and waves his trunk + arm: the shadow waves too
    g7 = CUE["g7"]
    card("wMe", g7, END("g7") + .3)
    happy(g7, END("g7"))
    tl(f'tl.to("#g-trunk",{{rotation:-64,svgOrigin:"0 -352",duration:.22,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(g7)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(g7+1.4)});')
    garm("L", 120, g7 + .05, .2)
    tl(f'tl.to("#g-armL",{{rotation:95,svgOrigin:"-138 -170",duration:.18,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(g7+.25)});')
    garm("L", 0, END("g7") + .1, .3, "power2.inOut")
    bhappy(g7 + .3, END("g7") + .3); lhappy(g7 + .3, END("g7") + .3)
    cam(g7 - .15, 1.1, 0, -170, .5)
    cam(END("g7") + .1, 1.0, 0, 0, .45)
    # ===== RECAP: pills pop one by one (Golu Hindi) → kids English
    r1, dr = CUE["r1"], D["r1"]
    for k, (pid, *_r) in enumerate(PILLS):
        tl(f'tl.fromTo("#{pid}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(r1 + k * dr / 3)});')
    r2, dr2 = CUE["r2"], D["r2"]
    for k, (pid, *_r) in enumerate(PILLS):
        tl(f'tl.fromTo("#{pid} .pen",{{scale:1}},{{scale:1.18,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(r2 + k * dr2 / 3)});')
    tl(f'tl.to(".pill",{{opacity:0,scale:.6,duration:.2,ease:"power2.in"}},{f(END("r2")+.15)});')
    bhappy(r2, END("r2")); lhappy(r2, END("r2")); happy(r1, END("r2"))
    barm("L", 120, r2, .18); barm("R", -120, r2 + .06, .18); barm("L", 0, END("r2"), .3, "power2.inOut"); barm("R", 0, END("r2") + .06, .3, "power2.inOut")
    l_earwave(r2, 2)
    random.seed(27)
    for k in range(26):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .8); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.0,ease:"power1.in",immediateRender:false}},{f(r2+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(r2+dly+2.0)});')
    # ===== ASK the child (pause) — gentle push-in on Golu; his shadow still on the sheet
    yo = T["you"]
    cam_on(yo - .1, 1.12, GX, GY - 380, 470, 1330, .5)
    card("wYou", yo, T["bye"] - .05)
    look(0, yo, 4); blook(-20, yo, 0); llook(16, yo, 0); mlook(14, yo, 4)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["bye"]-.2)});')
    cam(T["bye"] - .1, 1.0, 0, 0, .5)
    # ===== BYE + loop: wave; the torch + Chunmun go back behind the sheet; the giant mouse shadow rises again = frame 1
    by = CUE["e2"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .05)
    happy(by + .05, END("e2"))
    tl(f'tl.to("#g-trunk",{{rotation:-62,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    mithu_talk(CUE["e3"], D["e3"])
    bhappy(CUE["e3"], END("e3")); lhappy(CUE["e3"], END("e3")); barm("R", -125, CUE["e3"], .2); barm("R", 0, END("e3"), .3, "power2.inOut")
    l_earwave(CUE["e3"], 2)
    bk = T["back"]
    tl(f'tl.to("#mo2-armR",{{rotation:-130,svgOrigin:"36 -50",duration:.18,ease:"back.out(2)"}},{f(by)}); tl.to("#mo2-armR",{{rotation:-105,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.18)}); tl.to("#mo2-armR",{{rotation:0,svgOrigin:"36 -50",duration:.25}},{f(by+.8)});')
    tl(f'tl.to("#beam",{{opacity:0,duration:.2}},{f(bk)}); tl.to("#sheetglow",{{opacity:1,duration:.4}},{f(bk+.2)});')
    sh_out("#shG", bk, .3)
    attr_to("#mz2", bk, (*MZ_FRONT, 0, .8), (*MZ_FLOOR, 0, .8), .3, "power2.in")
    tl(f'tl.to("#mz2",{{opacity:0,duration:.15}},{f(bk+.3)});')
    attr_to("#torch", bk + .1, (*TORCH_OUT, -145, 1.0), (*TORCH_IN, -90, .9), .5, "power2.inOut")
    tl(f'tl.to("#torch",{{opacity:0,duration:.15}},{f(bk+.5)});')
    mz_to(bk + .3, MZ_HID, .4)
    # Mithu bows: the kite hat glides back behind the sheet (loop: no hat at frame 1)
    mb = round(CUE["e2"] - .1, 2)
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:24,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(mb)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(mb+.2)}); tl.set("#kfly",{{opacity:1}},{f(mb+.2)});')
    fly("#kfly", mb + .2, HAT_W, (720, 760), -14, 10, .6 / 1.05 * MS, .5, .8, 80)
    tl(f'tl.to("#kfly",{{opacity:0,duration:.2}},{f(mb+.85)});')
    mlook(16, mb + .2, -10)
    lp = T["loop"]
    tl(f'tl.set("#shM",{{attr:{{transform:"{tfr(*SHM_BIG)}"}}}},{f(lp-.3)}); tl.fromTo("#shM",{{opacity:0}},{{opacity:.72,duration:.3,immediateRender:false}},{f(lp-.3)});')
    alllook(lp - .35, (6, -30), (-14, -12), (16, -10), (12, -6))
    garm("L", 70, lp - .3, .25); garm("R", -70, lp - .25, .25); trunk(-62, lp - .3, .25)
    tl(f'tl.fromTo("#wWho",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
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
    lipsync(lips["kids"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
    lipsync([0, 0] + lips["kids"][:-2], "#l-mouth", "#l-smile", "0 82", [0, .55, .8, 1.05])

# ---------------- set: Golu's PLAYROOM on a WINTER EVENING + bedsheet shadow theatre ----------------
def room():
    planks = "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#c88a52" opacity=".45"/>' for y in range(1560, 1920, 70))
    seams = "".join(f'<rect x="{(i*263 + (y//70)*131) % 1080}" y="{y}" width="4" height="70" fill="#c88a52" opacity=".4"/>' for y in range(1500, 1920, 70) for i in range(4))
    random.seed(11)
    stars = "".join(f'<circle cx="{random.uniform(915,1045):.0f}" cy="{random.uniform(790,930):.0f}" r="{random.choice((2.5,3,3.5))}" fill="#fff6c8"/>' for _ in range(7))
    win = ('<g><rect x="896" y="748" width="184" height="330" rx="24" fill="url(#gWood)"/><rect x="912" y="764" width="168" height="298" rx="14" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)"><g id="twinkle">{stars}</g><circle cx="1010" cy="830" r="30" fill="url(#gMoon)"/><circle cx="1024" cy="820" r="26" fill="#3d4f9c"/></g>'
           '<path d="M890,740 Q930,850 912,1080 L884,1080 Z" fill="url(#gCurt)"/><rect x="880" y="730" width="200" height="20" rx="10" fill="#7b5cd6"/></g>')
    flags = "".join(f'<path d="M{x},596 l30,0 l-15,40z" fill="{c}"/>' for x, c in zip(range(250, 860, 56), ["#ff5a4e", "#ffc51c", "#4a8fe0", "#47c46a", "#ff8fb3", "#ff8a3d"] * 2))
    bunting = f'<path d="M232,590 Q550,620 868,590" stroke="#a8693a" stroke-width="4" fill="none"/>{flags}'
    lamp = ('<g transform="translate(130,770)"><circle id="lampglow" cx="0" cy="40" r="200" fill="url(#gLamp)" opacity=".75"/>'
            '<rect x="-7" y="-60" width="14" height="40" fill="#a8693a"/><path d="M-50,30 L50,30 L30,-26 L-30,-26Z" fill="#ffd36a"/>'
            '<ellipse cx="0" cy="34" rx="30" ry="9" fill="#fffbe0"/><path d="M-38,22 L38,22" stroke="#ffe9a8" stroke-width="5"/></g>')
    cupboard = ('<g><rect x="30" y="1010" width="236" height="500" rx="22" fill="url(#gCup)"/><rect x="30" y="1000" width="236" height="26" rx="12" fill="#2f8a80"/>'
                '<rect x="52" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/><rect x="154" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/>'
                '<circle cx="128" cy="1146" r="8" fill="#ffd23f"/><circle cx="168" cy="1146" r="8" fill="#ffd23f"/>'
                '<rect x="52" y="1262" width="192" height="200" rx="14" fill="#5fc4b8"/><rect x="118" y="1300" width="60" height="16" rx="8" fill="#ffd23f"/>'
                '<rect x="44" y="1030" width="20" height="440" rx="10" fill="#ffffff" opacity=".18"/></g>')
    rug = ('<g><ellipse cx="520" cy="1830" rx="520" ry="86" fill="#3fa79b"/><ellipse cx="520" cy="1826" rx="490" ry="74" fill="#5fc4b8"/>'
           '<ellipse cx="520" cy="1826" rx="400" ry="56" fill="none" stroke="#9fe3da" stroke-width="8" stroke-dasharray="20 14"/></g>')
    return (f'<rect width="1080" height="1500" fill="url(#gWall)"/>'
            '<g opacity=".18">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ff9f6b"/>' for x in range(40, 1080, 110) for y in range(120, 1480, 110)) + '</g>'
            f'{win}{lamp}'
            '<rect x="0" y="1488" width="1080" height="22" fill="#f3c9a0"/>'
            f'<rect x="0" y="1508" width="1080" height="412" fill="url(#gFloor)"/>{planks}{seams}{rug}', cupboard, bunting)
def sheet():
    x0, y0, x1, y1 = SH
    folds = "".join(f'<path d="M{x},{y0+20} C{x+8},{y0+300} {x-8},{y0+560} {x+4},{y1}" stroke="#f1e2c6" stroke-width="10" fill="none" opacity=".55"/>' for x in range(x0 + 80, x1, 110))
    clips = "".join(f'<rect x="{x-8}" y="{y0-18}" width="16" height="34" rx="5" fill="#ff8a3d"/>' for x in range(x0 + 40, x1, 140))
    return (f'<path d="M{x0-30},{y0-12} L{x1+30},{y0-12}" stroke="#a8693a" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{x0-30}" cy="{y0-12}" r="9" fill="#a8693a"/><circle cx="{x1+30}" cy="{y0-12}" r="9" fill="#a8693a"/>'
            f'<g id="sheetwave"><path d="M{x0},{y0} L{x1},{y0} L{x1+6},{y1} Q{(x0+x1)/2},{y1+12} {x0-6},{y1}Z" fill="url(#gSheet)"/>'
            f'<g clip-path="url(#clipSheet)"><ellipse id="sheetglow" cx="{SC[0]}" cy="{SC[1]+40}" rx="420" ry="520" fill="url(#gSheetGlow)"/>{folds}'
            '<g id="shadows">'
            f'<g id="shM" transform="{tfr(*SHM_BIG)}" opacity=".72"><g id="shMr"><g filter="url(#fshadow)">{MOUSE_SH}</g></g></g>'
            f'<g transform="translate({SC[0]},{SC[1]-90})"><g id="shK"><g id="shKr"><g filter="url(#fshadow)">{kite(1.05)}</g></g></g></g>'
            f'<g transform="translate({SC[0]},{SC[1]-20})"><g id="shB"><g id="shBr"><g filter="url(#fshadow)">{bell(1.35)}</g></g></g></g>'
            f'<g transform="translate({SC[0]},{SC[1]-80})"><g id="shU"><g id="shUr"><g filter="url(#fshadow)">{umb_closed(1.3)}</g></g></g></g>'
            f'<g transform="{tfr(*GSH)}"><g id="shG"><g filter="url(#fshadow)"><use href="#gwrap"/></g></g></g>'
            '</g></g>'
            f'{clips}</g>')
def pouf():
    return (f'<g transform="translate({BUN[0]},{BUN[1]})"><ellipse cx="0" cy="118" rx="120" ry="18" fill="#3a2e4a" opacity=".2"/>'
            '<rect x="-108" y="0" width="216" height="112" rx="44" fill="url(#gPouf)"/><ellipse cx="0" cy="6" rx="108" ry="30" fill="#ffc4dc"/>'
            '<ellipse cx="-40" cy="0" rx="40" ry="10" fill="#ffffff" opacity=".45"/><path d="M-80,60 Q0,80 80,60" stroke="#ffd6e6" stroke-width="8" fill="none" opacity=".6"/></g>')

def html():
    build()
    walls, cupboard, bunting = room()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(26))
    def spk(i): return (f'<g id="{i}" transform="translate(0,0)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({90*math.cos(a):.0f},{90*math.sin(a):.0f}) scale(1.8)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    mouse = (f'<g id="mz" transform="{tfr(*MZ_HID, 0, MS_C)}"><g id="mzw"><g id="mzs">'
             f'<g filter="url(#f3d)">{MOUSE}</g></g></g></g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    oonie = (f'<g transform="translate({OX},{OY - 370 * OS}) scale({OS})"><ellipse cx="0" cy="372" rx="170" ry="26" fill="#3a2e4a" opacity=".22"/>'
             f'<g id="roonie"><g filter="url(#f3d)">{O.oonie()}</g></g></g>')
    chars = (f'{oonie}<g transform="translate({GX},{GY})"><ellipse cx="0" cy="8" rx="{150*GS*1.4:.0f}" ry="22" fill="#3a2e4a" opacity=".2"/></g>'
             f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
             f'{pouf()}<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>')
    objs = (f'<g transform="translate({SC[0]},{SC[1]-90})"><g id="oKite"><g id="oKitez" transform="scale(1)"><g filter="url(#f3d)">{kite(1.05)}</g></g></g></g>'
            f'<g transform="translate({SC[0]},{SC[1]-20})"><g id="oBell"><g id="oBellz" transform="scale(1)"><g id="oBellr"><g filter="url(#f3d)">{bell(1.35)}</g></g></g></g></g>'
            f'<g transform="translate({SC[0]},{SC[1]-80})"><g id="oUmb"><g id="oUmbz" transform="scale(1)"><g id="oUmbs" transform="scale(1,1)"><g id="uClosed">{umb_closed(1.3)}</g><g id="uOpen">{umb_open(1.3)}</g></g></g></g></g>'
            f'<g id="kfly" opacity="0" transform="{tfr(*SC)}">{kite(1.05)}</g>')
    tx, ty = TORCH_OUT
    beam = (f'<g id="beam" style="mix-blend-mode:screen"><path d="M{tx-60},{ty-50} L{SH[0]+40},{SH[1]+160} L{SH[2]-60},{SH[1]+60} Z" fill="url(#gBeam)" opacity=".55"/></g>')
    torch = f'<g id="torch" transform="{tfr(*TORCH_IN, 0, .9)}">{torch_prop()}</g>'
    x0, y0, x1, y1 = SH
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipWin"><rect x="912" y="764" width="168" height="298" rx="14"/></clipPath>
<clipPath id="clipSheet"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0+10}"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#d99a5f"/>
<g id="shiftall">
{walls}
{mouse}
{sheet()}
{cupboard}
{mithu}
{beam}
{torch}
{chars}
<g id="mz2" transform="{tfr(*MZ_FLOOR, 0, .8)}"><g filter="url(#f3d)">{MOUSE2}</g></g>
{objs}
{spk("spk")}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffefdc}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 55%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:780px;top:420px;padding:4px 0 12px;text-align:center;line-height:1.08;white-space:nowrap;background:rgba(255,246,232,.85);border-radius:48px}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:66px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.badge{position:absolute;top:296px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#pills{position:absolute;top:430px;left:40px;width:880px;display:flex;justify-content:center;gap:16px}
.pill{display:flex;align-items:center;gap:10px;padding:12px 20px 12px 14px;border-radius:44px;background:rgba(255,255,255,.95);box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .dot{width:36px;height:36px;border-radius:50%;flex:none}
.pill .phi{font-size:64px;font-weight:800;line-height:1.05}
.pill .pen{font-size:44px;font-weight:800;color:#1565c0;line-height:1.05}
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
