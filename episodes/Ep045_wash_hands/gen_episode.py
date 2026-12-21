"""Golu & Dost Ep 45 — गोलू की कविता #13: ऐसे हम हाथ धोते हैं | This Is the Way We Wash Our Hands
(traditional "Here We Go Round the Mulberry Bush", Roud 7882, Halliwell 1849; own Hindi words, own music_gm melody)
Set (NEW): Golu's FRONT YARD beside the hut on a FOGGY WINTER MORNING — hand pump + bucket + soap (right), clothesline with
Golu's Ep20 sweater + cap, Bunny's crate (left), Mithu on the hut roof. usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes (hidden until v5) + scarf tail + yellow knot
exec(open(f"{HERE}/golu_rig_ep20.py").read())
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)
# toothbrush in FRONT of the face (inside g-head, before the trunk): handle from the raised left hand to the mouth
BRUSH = ('<g id="g-brush" opacity="0"><g id="g-brushx">'
         '<path d="M-176,-206 L-96,-284" stroke="url(#gBrushH)" stroke-width="18" stroke-linecap="round"/>'
         '<path d="M-176,-206 L-96,-284" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".45" transform="translate(-4,-3)"/>'
         '<g transform="translate(-84,-296) rotate(-45)"><rect x="-8" y="-20" width="30" height="16" rx="5" fill="#ffffff"/>'
         + "".join(f'<rect x="{x}" y="-34" width="4" height="16" rx="2" fill="#7fd0ff"/>' for x in range(-6, 22, 6)) +
         '<path d="M-6,-38 q10,-12 26,-2" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
         '</g><g id="g-teeth" opacity="0"><path d="M-0,0" /></g></g>')
TRK = '<g id="g-trunk">'
assert TRK in GOLU
GOLU = GOLU.replace(TRK, BRUSH + TRK, 1)
TIPS = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'
assert TIPS in GOLU
GOLU = GOLU.replace(TIPS, TIPS + '<g id="g-wet" opacity="0"><circle cx="96" cy="-262" r="9" fill="#bfe9ff"/><circle cx="84" cy="-238" r="7" fill="#bfe9ff"/><circle cx="104" cy="-240" r="5" fill="#ffffff"/></g>', 1)
GOLU = GOLU.replace(FLAP, '<ellipse id="scarfglow" cx="0" cy="-232" rx="150" ry="46" fill="#ffe0a0" opacity="0" style="mix-blend-mode:screen"/>' + FLAP, 1)
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

def bubble(r=40, hat=False):
    return (f'<circle r="{r}" fill="url(#gBub)" stroke="#7fc8f0" stroke-width="{max(3, r//10)}" stroke-opacity=".9"/>'
            f'<ellipse cx="{-r*.35:.0f}" cy="{-r*.4:.0f}" rx="{r*.28:.0f}" ry="{r*.16:.0f}" fill="#ffffff" opacity=".85" transform="rotate(-35 {-r*.35:.0f} {-r*.4:.0f})"/>'
            f'<circle cx="{r*.4:.0f}" cy="{r*.35:.0f}" r="{max(2, r//9)}" fill="#ffffff" opacity=".7"/>')
MITHU = open(f"{HERE}/mithu_src.txt").read()
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-272)"><g id="m-hatz" transform="scale(1)">{bubble(64)}</g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')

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
    rg("gSun", [(0, "#fffbe0"), (.6, "#ffe27a"), (1, "#ffc23a")], "40%", "35%", "70%"),
    rg("gHalo", [(0, "#fff6d8"), (.45, "#fff0c088"), (1, "#fff0c000")], "50%", "50%", "50%"),
    rg("gWinH", [(0, "#fff6e0"), (.6, "#ffe9c0"), (1, "#f6d29a")], "50%", "45%", "70%"),
    rg("gPump", [(0, "#a8e0ff"), (.5, "#3f8fd8"), (1, "#22589c")], "30%", "25%", "85%"),
    rg("gPumpCap", [(0, "#c8ecff"), (.6, "#5fa8e8"), (1, "#2a64a8")], "35%", "25%", "80%"),
    rg("gBucket", [(0, "#ffffff"), (.5, "#d6e2ee"), (1, "#8fa2b8")], "30%", "25%", "85%"),
    rg("gSoap", [(0, "#ffe3f0"), (.55, "#ff9cc8"), (1, "#e0609a")], "35%", "25%", "80%"),
    rg("gBub", [(0, "#e8f8ff55"), (.62, "#a8e4ff88"), (.82, "#ffc2ecbb"), (.93, "#fff3a0dd"), (1, "#ffffff")], "50%", "50%", "50%"),
    rg("gStone", [(0, "#eef0f4"), (.6, "#cfd5de"), (1, "#a8b0bd")], "40%", "30%", "85%"),
    rg("gMist", [(0, "#ffffff"), (.6, "#ffffffaa"), (1, "#ffffff00")], "50%", "50%", "50%"),
    lg("gBrushH", [(0, "#ffd23f"), (1, "#ff9a1a")], 1, 1),
    lg("gSky", [(0, "#bcdcf3"), (.55, "#dcecf8"), (1, "#f4f8fc")]),
    lg("gGround", [(0, "#d6e6c2"), (1, "#a9c98a")]),
    lg("gWall", [(0, "#fff0d4"), (1, "#f0cfa0")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWin", [(0, "#a9cdee"), (1, "#eaf4ff")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gWater", [(0, "#dff5ff"), (1, "#7fcff5")]),
    '<filter id="fblur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>',
    '<filter id="fmist" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="22"/></filter>',
])

# ---- layout (screen coords 1080x1920, no world zoom)
GX, GY, GS = 540, 1760, .8
BUN = (190, 1644); BS = .55            # Bunny on her crate (crate top = BUN y)
BWASH = (870, 1716)                    # Bunny's washing spot on the dry stone in front of the pump
MI = (216, 1104); MS = .7              # Mithu on the hut roof peak
PUMP = (840, 1700)                     # pump base centre
SPOUT = (748, 1588)                    # spout tip (water falls from here)
BUCKET = (742, 1742)
SOAP0 = (930, 1702)                    # soap bar resting on the stone
HANDS = (GX, GY - 140 * GS)            # where Golu rubs his hands (belly)
SWEAT0 = (712, 1172); CAP0 = (596, 1158)   # clothes hanging on the line
HAT_W = (MI[0] + 14 * MS, MI[1] - 262 * MS)
CAP_ON = (GX, GY - 560 * GS); SWT_ON = (GX, GY - 160 * GS)

WORDS = [
    ("wHook", "ठंडी सुबह!", "Cold morning!", "#1565c0", "#d81b60"),
    ("wSing", "सुबह की आदतें", "Morning habits!", "#2e7d32", "#1565c0"),
    ("wHand", "हाथ धोओ", "Wash your hands", "#d81b60", "#1565c0"),
    ("wCold", "ठंडी-ठंडी सुबह में!", "On a cold morning!", "#1565c0", "#6a1fc2"),
    ("wTeeth", "दाँत ब्रश करो", "Brush your teeth", "#0b7d8a", "#1565c0"),
    ("wSwt", "स्वेटर पहनो", "Put on your sweater", "#2e7d32", "#1565c0"),
    ("wE1", "हाथ धोओ", "…we wash our hands", "#d81b60", "#1565c0"),
    ("wE2", "दाँत ब्रश करो", "…we brush our teeth", "#0b7d8a", "#1565c0"),
    ("wE3", "स्वेटर पहनो", "…we put on our sweaters", "#2e7d32", "#1565c0"),
    ("wE4", "ठंडी-ठंडी सुबह में!", "On a cold and frosty morning!", "#1565c0", "#6a1fc2"),
    ("wDone", "हो गया?", "Done?", "#e65100", "#1565c0"),
    ("wSlow", "साबुन से, धीरे-धीरे", "With soap, slowly!", "#d81b60", "#1565c0"),
    ("wWell", "शाबाश, बनी!", "Well done, Bunny!", "#2e7d32", "#d81b60"),
    ("wYou", "तुमने साबुन से हाथ धोए?", "Did you wash with soap?", "#6a1fc2", "#1565c0"),
    ("wAgain", "चलो, फिर से!", "Again!", "#e65100", "#1565c0"),
]
REC = (("हाथ", "Hands", "#d81b60"), ("दाँत", "Teeth", "#0b7d8a"), ("स्वेटर", "Sweater", "#2e7d32"))
def overlays():
    w = '<div class="badge">गोलू की कविता #13 · Golu\'s Rhymes</div>'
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
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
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
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150, hide=True, mid=None):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle(t, x, y):
    tl(f'tl.set("#spk",{{attr:{{transform:"translate({x:.0f},{y:.0f})"}}}},{f(t)}); tl.fromTo("#spkz",{{opacity:1,attr:{{transform:"scale(.2)"}}}},{{opacity:0,attr:{{transform:"scale(1.4)"}},duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')
def b_clap(t, n=4, gap=.5):
    for k in range(n):
        u = t + k * gap
        barm("L", -38, u, .09, "power2.in"); barm("R", 38, u + .02, .09, "power2.in")
        barm("L", -8, u + .14, .16, "power2.out"); barm("R", 8, u + .16, .16, "power2.out")
def shiver(t, d=.9):
    tl(f'tl.fromTo("#shiv",{{x:-5}},{{x:5,duration:.05,yoyo:true,repeat:{int(d/.05)-1},ease:"none",immediateRender:false}},{f(t)}); tl.set("#shiv",{{x:0}},{f(t+d)});')
def rub(t, d, gap=.25):   # Golu rubs his hands at the belly: arms tuck in/out alternately, bubbles
    n = max(2, int(d / gap))
    for k in range(n):
        u = t + k * gap; a = 46 if k % 2 == 0 else 30
        garm("L", -a, u, .12, "sine.inOut"); garm("R", a - 8 if k % 2 == 0 else a + 10, u + .03, .12, "sine.inOut")
    garm("L", 0, t + n * gap, .25, "power2.inOut"); garm("R", 0, t + n * gap + .04, .25, "power2.inOut")
def bubbles(t, k0, n, x, y, spread=110, rise=260, d=1.6):
    for j in range(n):
        k = k0 + j; dx = (1 if j % 2 else -1) * spread * (.75 + .25 * ((j // 2) % 2)); u = t + j * .14
        tl(f'tl.fromTo("#bb{k}",{{opacity:0,attr:{{transform:"{tfr(x + dx*.3, y, 0, .2)}"}}}},{{opacity:1,attr:{{transform:"{tfr(x + dx, y - rise*.5, 0, .8)}"}},duration:{d*.45:.2f},ease:"power2.out",immediateRender:false}},{f(u)});')
        tl(f'tl.to("#bb{k}",{{opacity:0,attr:{{transform:"{tfr(x + dx*1.2, y - rise, 0, 1.05)}"}},duration:{d*.55:.2f},ease:"power1.in"}},{f(u + d*.45)});')
def water(t, d):
    tl(f'tl.fromTo("#stream",{{opacity:0,attr:{{transform:"scale(1,0.1)"}}}},{{opacity:1,attr:{{transform:"scale(1,1)"}},duration:.12,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#stream",{{opacity:0,duration:.15}},{f(t+d)});')
    tl(f'tl.fromTo("#bwater",{{attr:{{transform:"translate(0,0)"}}}},{{attr:{{transform:"translate(0,-8)"}},duration:{d:.2f},ease:"none",immediateRender:false}},{f(t)});')
def handle(t, ang, d=.12, ease="power2.in"):   # 0 = resting on the trunk (frame 1), -12 = pressed, 95 = sprung UP (vertical) clear of Golu
    tl(f'tl.to("#handle",{{attr:{{transform:"rotate({ang} 830 1560)"}},duration:{d},ease:"{ease}"}},{f(t)});')
def press(t, back_up=True):   # trunk comes down onto the raised handle, ठक!, handle springs up again
    trunk(24, t - .2, .14, "power2.in"); handle(t - .2, 0, .14, "power2.in"); trunk(36, t - .04, .08, "power2.in"); handle(t - .04, -12, .08)
    if back_up: trunk(-20, t + .3, .25, "back.out(2)"); handle(t + .32, 95, .4, "back.out(1.4)")
GOL = {"x": 0}
def golu_x(t, x, d=.35):
    tl(f'tl.to("#rgolu",{{x:{x},duration:{d},ease:"power2.inOut"}},{f(t)});'); GOL["x"] = x

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".bb",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:24}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#gwrap .pup",{x:12,y:6}); gsap.set(".mpup",{x:4,y:4}); gsap.set(".bpup",{x:10,y:2});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.97,scaleX:1.012,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#line",{{attr:{{transform:"translate(0,4)"}},duration:1.2,yoyo:true,repeat:{int(DUR/1.2)-1},ease:"sine.inOut"}},0);')
    # mist: drifts, thins out as the song goes on, rolls back for the loop
    for i, dx in enumerate((60, -50, 40)):
        tl(f'tl.fromTo("#mist{i}",{{x:0}},{{x:{dx},duration:{DUR},ease:"none",immediateRender:false}},0);')
    C = CUE
    tl(f'tl.fromTo("#mist",{{opacity:.95}},{{opacity:.35,duration:{T["mistd"]:.2f},ease:"sine.inOut",immediateRender:false}},{f(C["v1"])});')
    tl(f'tl.fromTo("#sunwrap",{{opacity:.45}},{{opacity:1,duration:{T["mistd"]:.2f},ease:"sine.inOut",immediateRender:false}},{f(C["v1"])});')
    tl(f'tl.to("#mist",{{opacity:.95,duration:.8,ease:"sine.inOut"}},{f(T["back"])}); tl.to("#sunwrap",{{opacity:.45,duration:.8}},{f(T["back"])});')
    for k in range(int(DUR / 3)):
        t = 6.2 + k * 3.3
        if t > DUR - 1.5: break
        ear_flap(t)
    # ===== HOOK: frame 1 = trunk on the pump handle; ठक! water -> splash onto the trunk -> brrr shiver
    tl('tl.set("#wHook",{opacity:1,scale:.9},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    trunk(36, .12, .1, "power2.in"); handle(.12, -12, .1); water(.2, .55); handle(.62, 95, .45, "back.out(1.4)")
    tl('tl.fromTo("#splash",{opacity:0,attr:{transform:"translate(742,1700) scale(.3)"}},{opacity:1,attr:{transform:"translate(700,1600) scale(1)"},duration:.25,ease:"power2.out",immediateRender:false},0.32); tl.to("#splash",{opacity:0,duration:.2},0.62);')
    tl('tl.set("#g-wet",{opacity:1},0.5); tl.to("#g-wet",{opacity:0,duration:.6},2.6);')
    trunk(-46, .52, .18, "back.out(3)"); trunk(-20, 1.3, .3, "power2.inOut")
    shiver(.55, 1.0); ears(.55, 22, .15); ears(1.6, 0, .3); swap("#g-eyes", "#g-happy", .55, 1.5)
    tl('tl.set("#g-breath",{opacity:1},0.75); tl.fromTo("#g-breath",{opacity:1},{opacity:0,duration:.7,immediateRender:false},0.8);')
    garm("L", -40, .55, .15); garm("R", 40, .58, .15); garm("L", 0, 1.6, .3, "power2.inOut"); garm("R", 0, 1.64, .3, "power2.inOut")
    b_hop(.4, 26); blook(12, .4, 2)
    mithu_talk(C["m1"], D["m1"]); pulse("wHook", C["m1"]); mlook(5, C["m1"], 5); look(-12, C["m1"], -14)
    tl(f'tl.fromTo("#mshiv",{{x:-3}},{{x:3,duration:.05,yoyo:true,repeat:11,ease:"none",immediateRender:false}},{f(C["m1"]+.1)}); tl.set("#mshiv",{{x:0}},{f(C["m1"]+.7)});')
    word_out("wHook", C["g1"] - .05)
    g = C["g1"]; card("wSing", g + .05, C["v1"] - .05); look(0, g, 4); garm("L", 110, g, .2); garm("R", -110, g + .06, .2)
    garm("L", 0, END("g1") - .1, .3, "power2.inOut"); garm("R", 0, END("g1") - .05, .3, "power2.inOut"); g_hop(g + .1, 18); b_clap(g + .3, 3)
    # ===== HINDI VERSE
    v = C["v1"]; card("wHand", v, C["v2"] - .05); look(10, v - .3, 8)
    fly("#soapf", v - .35, SOAP0, (HANDS[0], HANDS[1] - 6), 0, 8, 1, 1, .45, 90, hide=False)
    rub(v + .1, D["v1"] + .3); bubbles(v + .2, 0, 6, HANDS[0], HANDS[1] - 20, 230, 300)
    v = C["v2"]; card("wCold", v, C["v3"] - .05); b_clap(v, 4, .48); shiver(v + .2, .6)
    tl(f'tl.to("#soapf",{{opacity:0,duration:.15}},{f(v)}); tl.set("#soapf",{{attr:{{transform:"{tfr(*SOAP0)}"}}}},{f(v+.2)}); tl.to("#soapf",{{opacity:1,duration:.2}},{f(v+.25)});')
    press(v + .3); water(v + .32, .6); bubbles(v + .3, 6, 3, HANDS[0], HANDS[1] + 10, 230, 90, 1.0)
    v = C["v3"]; card("wTeeth", v, C["v4"] - .05); look(-6, v, -6)
    garm("L", 110, v - .15, .2); tl(f'tl.set("#g-brush",{{opacity:1}},{f(v+.02)});')
    tl(f'tl.fromTo("#g-brushx",{{x:-9}},{{x:9,duration:.12,yoyo:true,repeat:{int(D["v3"]/.12)},ease:"sine.inOut",immediateRender:false}},{f(v+.05)});')
    tl(f'tl.fromTo("#g-armL",{{rotation:106}},{{rotation:114,svgOrigin:"-138 -170",duration:.12,yoyo:true,repeat:{int(D["v3"]/.12)},ease:"sine.inOut",immediateRender:false}},{f(v+.05)});')
    v = C["v4"]; card("wCold", v, C["v5"] - .05); tl(f'tl.set("#g-brush",{{opacity:0}},{f(v+.1)});'); garm("L", 0, v + .1, .3, "power2.inOut")
    sparkle(v + .15, GX - 50 * GS, GY - 300 * GS); happy(v + .15, v + 1.0); b_clap(v, 4, .48)
    v = C["v5"]; card("wSwt", v, C["v6"] - .05); look(12, v - .3, -14); trunk(-50, v - .3, .25)
    fly("#swtf", v + .05, SWEAT0, SWT_ON, 0, 0, .8, 1.0, .55, 120)
    fly("#capf", v + .25, CAP0, CAP_ON, 0, 0, .8, 1.0, .5, 120)
    tl(f'tl.set("#g-sweat, #g-cap, #g-armL .sleeve, #g-armR .sleeve",{{opacity:1}},{f(v+.6)});'); tl(f'tl.set("#hangS",{{opacity:0}},{f(v+.05)}); tl.set("#hangC",{{opacity:0}},{f(v+.25)});')
    sparkle(v + .62, GX, GY - 330 * GS); trunk(-20, v + .7, .3); look(0, v + .7, 4)
    tl(f'tl.fromTo("#rgolu",{{scaleY:1}},{{scaleY:.93,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(v+.62)});')
    v = C["v6"]; card("wCold", v, C["e1"] - .05); b_clap(v, 4, .48); happy(v + .1, v + 1.6)
    garm("L", -44, v + .1, .25); garm("R", 44, v + .14, .25); tl(f'tl.to("#scarfglow",{{opacity:.7,duration:.3,yoyo:true,repeat:1}},{f(v+.2)});')
    tl(f'tl.fromTo("#rgolu",{{rotation:-3}},{{rotation:3,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(v+.1)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.2}},{f(v+1.6)});')
    garm("L", 0, v + 1.6, .3, "power2.inOut"); garm("R", 0, v + 1.64, .3, "power2.inOut")
    # ===== ENGLISH VERSE (kids' chorus; Golu mimes, Bunny copies)
    v = C["e1"]; card("wE1", v, C["e2"] - .05); rub(v + .05, D["e1"]); bubbles(v + .2, 12, 4, HANDS[0], HANDS[1] - 20, 230, 260, 1.2)
    for k in range(4): barm("L", -40 if k % 2 == 0 else -20, v + k * .45, .14, "sine.inOut"); barm("R", 40 if k % 2 == 0 else 20, v + .03 + k * .45, .14, "sine.inOut")
    barm("L", 0, v + 1.9, .2); barm("R", 0, v + 1.92, .2)
    v = C["e2"]; card("wE2", v, C["e3"] - .05); garm("L", 110, v - .1, .2); tl(f'tl.set("#g-brush",{{opacity:1}},{f(v+.05)}); tl.set("#g-brush",{{opacity:0}},{f(END("e2"))});')
    tl(f'tl.fromTo("#g-brushx",{{x:-9}},{{x:9,duration:.12,yoyo:true,repeat:{int(D["e2"]/.12)},ease:"sine.inOut",immediateRender:false}},{f(v+.05)});')
    garm("L", 0, END("e2"), .25, "power2.inOut")
    tl(f'tl.fromTo("#b-armR",{{rotation:-100}},{{rotation:-112,svgOrigin:"60 -148",duration:.12,yoyo:true,repeat:{int(D["e2"]/.12)},ease:"sine.inOut",immediateRender:false}},{f(v+.05)}); tl.to("#b-armR",{{rotation:0,svgOrigin:"60 -148",duration:.2}},{f(END("e2"))});')
    v = C["e3"]; card("wE3", v, C["e4"] - .05); happy(v, END("e3")); garm("L", 100, v, .2); garm("R", -100, v + .05, .2)
    g_hop(v + .5, 30); g_hop(v + 1.3, 22); ear_flap(v + .55)
    garm("L", 0, END("e3") - .1, .25, "power2.inOut"); garm("R", 0, END("e3") - .05, .25, "power2.inOut")
    v = C["e4"]; card("wE4", v, END("e4") + .45); b_clap(v, 4, .5); shiver(v + .4, .5)
    tl(f'tl.fromTo("#rgolu",{{rotation:-4}},{{rotation:4,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(v)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.2}},{f(v+1.6)});')
    tl(f'tl.fromTo("#sunface",{{scale:1}},{{scale:1.15,transformOrigin:"50% 50%",duration:.25,yoyo:true,repeat:1,immediateRender:false}},{f(v+.6)});')
    # ===== TWIST: Bunny rushes (zooms behind everyone, stops on the dry stone, one splash, zooms back)
    z = T["zoom"]; golu_x(z - .2, -95, .35); look(13, z, 2)
    tl(f'tl.to("#pbunny",{{opacity:0,duration:.08}},{f(z)}); tl.fromTo("#zstreak",{{opacity:0}},{{opacity:.9,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(z)});')
    tl(f'tl.set("#bwash",{{opacity:1}},{f(z+.2)}); tl.fromTo("#bwashi",{{x:30}},{{x:0,duration:.15,ease:"power2.out",immediateRender:false}},{f(z+.2)});')
    tl(f'tl.fromTo("#splash2",{{opacity:0,attr:{{transform:"translate({BUCKET[0]},{BUCKET[1]-40}) scale(.3)"}}}},{{opacity:1,attr:{{transform:"translate({BUCKET[0]},{BUCKET[1]-90}) scale(.8)"}},duration:.2,immediateRender:false}},{f(z+.35)}); tl.to("#splash2",{{opacity:0,duration:.15}},{f(z+.55)});')
    b = C["b1"]; card("wDone", b, C["g2"] - .05)
    zb = T["zback"]; tl(f'tl.set("#bwash",{{opacity:0}},{f(zb)}); tl.fromTo("#zstreak",{{opacity:0}},{{opacity:.9,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(zb)}); tl.to("#pbunny",{{opacity:1,duration:.08}},{f(zb+.15)});')
    b_hop(zb + .2, 30); blook(12, zb + .2, 0)
    g = C["g2"]; card("wSlow", g, C["b2"] - .05); look(-13, g, 0)
    tl(f'tl.to("#rgolu",{{rotation:-5,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(g)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(END("g2"))});')
    rub(g + D["g2"] * .5, D["g2"] * .5, .32)
    b = C["b2"]; barm("R", -108, b - .05, .2); b_hop(b, 20); blook(12, b, 0)
    tl(f'tl.to("#b-armR",{{rotation:-94,svgOrigin:"60 -148",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(b+.2)});')
    nd = T["nod"]; tl(f'tl.fromTo("#g-head",{{y:0}},{{y:14,duration:.14,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(nd)});'); happy(nd, nd + .55)
    w = T["wash"]; barm("R", 0, w - .1, .15)
    tl(f'tl.to("#pbunny",{{opacity:0,duration:.08}},{f(w)}); tl.fromTo("#zstreak",{{opacity:0}},{{opacity:.9,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(w)}); tl.set("#bwash",{{opacity:1}},{f(w+.15)});')
    fly("#soapf", w + .25, SOAP0, (BWASH[0] - 4, BWASH[1] - 72), 0, 6, 1, .75, .35, 60, hide=False)
    for k in range(6):
        u = w + .5 + k * .3
        tl(f'tl.to("#bw-armL",{{rotation:{-30 if k%2==0 else -10},svgOrigin:"-60 -148",duration:.28,ease:"sine.inOut"}},{f(u)}); tl.to("#bw-armR",{{rotation:{30 if k%2==0 else 10},svgOrigin:"60 -148",duration:.28,ease:"sine.inOut"}},{f(u+.04)});')
    bubbles(w + .5, 16, 6, BWASH[0] - 120, BWASH[1] - 76, 50, 260, 1.4)
    rn = T["rinse"]; tl(f'tl.to("#soapf",{{opacity:0,duration:.12}},{f(rn-.2)}); tl.set("#soapf",{{attr:{{transform:"{tfr(*SOAP0)}"}}}},{f(rn)}); tl.to("#soapf",{{opacity:1,duration:.2}},{f(rn+.1)});')
    golu_x(rn - .6, 0, .3); press(rn); water(rn + .05, .8); golu_x(rn + .7, -95, .3)
    tl(f'tl.to("#bw-armL",{{rotation:62,svgOrigin:"-60 -148",duration:.2}},{f(rn-.05)});')
    tl(f'tl.to("#bw-armL",{{rotation:0,svgOrigin:"-60 -148",duration:.2}},{f(rn+.9)}); tl.to("#bw-armR",{{rotation:0,svgOrigin:"60 -148",duration:.2}},{f(rn+.92)});')
    # big bubble floats up to Mithu = hat #38
    h = T["hat"]; mlook(-4, h - .5, 5)
    fly("#bigb", h - .9, (BWASH[0] - 60, BWASH[1] - 120), HAT_W, 0, 0, .5, MS, .9, 0, mid=(560, 1020))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(h)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(h)});')
    m = C["m2"]; mithu_talk(m, D["m2"]); look(-13, m, -14); blook(-12, m, -8)
    tl(f'tl.fromTo("#m-hatz",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.1,.92)"}},duration:.25,yoyo:true,repeat:{int(D["m2"]/.25)},ease:"sine.inOut",immediateRender:false}},{f(m)});')
    g = C["g3"]; card("wWell", g, END("g3") + .35); happy(g, END("g3") + .3); g_hop(g + .1, 20)
    tl(f'tl.set("#bw-eyes",{{opacity:0}},{f(g)}); tl.set("#bw-happy",{{opacity:1}},{f(g)}); tl.fromTo("#bwashi",{{y:0}},{{y:-36,duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(g+.05)});')
    zr = T["zret"]; tl(f'tl.set("#bwash",{{opacity:0}},{f(zr)}); tl.fromTo("#zstreak",{{opacity:0}},{{opacity:.9,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(zr)}); tl.to("#pbunny",{{opacity:1,duration:.08}},{f(zr+.15)});')
    tl(f'tl.set("#bw-eyes",{{opacity:1}},{f(zr)}); tl.set("#bw-happy",{{opacity:0}},{f(zr)});')
    golu_x(zr, 0, .35); bhappy(zr + .15, zr + 1.0)
    # ===== RECAP
    r = C["r1"]; tl(f'tl.set("#wRec",{{opacity:1,scale:1}},{f(r)});'); word_out("wRec", C["x1"] - .05)
    on = [0, .36, .68]
    for j in range(3):
        u = r + D["r1"] * on[j]
        tl(f'tl.fromTo("#rp{j}",{{opacity:0,y:40,scale:.6}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(u)});')
        for v2 in (C["r2"] + D["r2"] * j / 6, C["r2"] + D["r2"] * (j + 3) / 6):
            tl(f'tl.fromTo("#rp{j}",{{scale:1}},{{scale:1.1,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(v2)});')
    rub(r, D["r1"] * .33, .2); garm("L", 110, r + D["r1"] * .36, .15); garm("L", 0, r + D["r1"] * .66, .15)
    tl(f'tl.set("#g-brush",{{opacity:1}},{f(r+D["r1"]*.4)}); tl.set("#g-brush",{{opacity:0}},{f(r+D["r1"]*.66)});')
    tl(f'tl.fromTo("#rgolu",{{scaleY:1}},{{scaleY:.94,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(r+D["r1"]*.7)});')
    mithu_talk(C["r2"], D["r2"]); look(-13, C["r2"], -14); b_clap(C["r2"], 6, D["r2"] / 6)
    # ===== viewer question + pause
    x = C["x1"]; card("wYou", x, C["x2"] - .05); look(0, x, 4); blook(6, x, 2); mlook(2, x, 3)
    garm("L", -40, x + .2, .25); garm("R", 40, x + .24, .25); garm("L", 0, T["pause"] + .6, .3, "power2.inOut"); garm("R", 0, T["pause"] + .64, .3, "power2.inOut")
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(C["x2"]-.2)});')
    # ===== again -> reset to frame 1 (bubble hat pops, clothes sparkle back to the line, mist rolls in)
    x = C["x2"]; word_in("wAgain", x); word_out("wAgain", T["loop"] - .1); happy(x, END("x2"))
    bk = T["back"]
    tl(f'tl.to("#m-hatz",{{attr:{{transform:"scale(1.5)"}},duration:.12}},{f(bk)}); tl.set("#m-hat",{{opacity:0}},{f(bk+.12)}); tl.set("#m-hatz",{{attr:{{transform:"scale(1)"}}}},{f(bk+.2)});')
    tl(f'tl.fromTo("#popring",{{opacity:1,attr:{{transform:"{tfr(*HAT_W, 0, .3)}"}}}},{{opacity:0,attr:{{transform:"{tfr(*HAT_W, 0, 1.2)}"}},duration:.35,immediateRender:false}},{f(bk+.1)});')
    tl(f'tl.set("#g-sweat, #g-cap, #g-armL .sleeve, #g-armR .sleeve",{{opacity:0}},{f(bk+.25)});')
    fly("#swtf", bk + .25, (GX + 230, GY - 520 * GS), SWEAT0, 0, 0, .8, .8, .5, 100); fly("#capf", bk + .3, (GX - 200, GY - 700 * GS), CAP0, 0, 0, .8, .8, .45, 60)
    tl(f'tl.set("#hangS",{{opacity:1}},{f(bk+.75)}); tl.set("#hangC",{{opacity:1}},{f(bk+.75)});')
    sparkle(bk + .25, GX, GY - 330 * GS)
    lp = T["loop"]; trunk(24, lp - .25, .25, "power2.out"); handle(lp - .25, 0, .25, "power2.out"); look(12, lp - .3, 6); blook(10, lp - .3, 2); mlook(4, lp - .3, 4)
    tl(f'tl.fromTo("#wHook",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
    # blinks (offset, never in unison)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.5)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+2.2)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales, t0=0, t1=1e9):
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
    lipsync(lips["bunny"], "#bw-mouth", "#bw-rest", "0 -204", [0, .55, .8, 1.05])

# ---------------- set
def sky():
    sun = ('<g id="sunwrap" opacity=".45"><circle cx="860" cy="860" r="150" fill="url(#gHalo)"/><g id="sunface"><circle cx="860" cy="860" r="62" fill="url(#gSun)"/>'
           '<circle cx="842" cy="852" r="6" fill="#8a4a12"/><circle cx="878" cy="852" r="6" fill="#8a4a12"/><path d="M842,874 q18,14 36,0" stroke="#8a4a12" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<circle cx="830" cy="870" r="7" fill="#ff9aa2" opacity=".7"/><circle cx="890" cy="870" r="7" fill="#ff9aa2" opacity=".7"/></g></g>')
    hills = ('<g filter="url(#fblur)"><ellipse cx="200" cy="1420" rx="420" ry="140" fill="#cfd9ee"/><ellipse cx="820" cy="1410" rx="460" ry="150" fill="#d8d2ec"/>'
             '<ellipse cx="520" cy="1460" rx="600" ry="120" fill="#c4dcc0"/></g>')
    trees = "".join(f'<g opacity=".55" filter="url(#fblur)"><rect x="{x-8}" y="{y}" width="16" height="70" fill="#9aa7b8"/><ellipse cx="{x}" cy="{y-10}" rx="{r}" ry="{r*1.2:.0f}" fill="#b8c8d6"/></g>' for x, y, r in ((470, 1380, 50), (640, 1370, 60), (1040, 1385, 55)))
    return (f'<rect x="-100" y="0" width="1300" height="1500" fill="url(#gSky)"/>{sun}{hills}{trees}'
            '<rect x="0" y="1470" width="1080" height="450" fill="url(#gGround)"/>'
            + "".join(f'<path d="M{x},{y} q4,-16 8,0 M{x+10},{y} q4,-12 8,0" stroke="#7fae64" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((80, 1800), (330, 1880), (460, 1700), (980, 1860), (620, 1890), (40, 1560), (900, 1560)))
            + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#ffffff" opacity=".7"/>' for x, y in ((120, 1720), (420, 1840), (700, 1850), (1010, 1800), (250, 1900), (560, 1540))))
def mist_layer():
    bands = []
    for i, (y, h, op) in enumerate(((1250, 120, .8), (1420, 110, .75), (1560, 90, .55))):
        bands.append(f'<g id="mist{i}"><g filter="url(#fmist)">' + "".join(f'<ellipse cx="{x}" cy="{y + (k%2)*18}" rx="{260}" ry="{h/2:.0f}" fill="#ffffff" opacity="{op}"/>' for k, x in enumerate(range(-200, 1400, 300))) + '</g></g>')
    return '<g id="mist" opacity=".95" style="pointer-events:none">' + "".join(bands) + '</g>'
def hut():
    return ('<g transform="translate(-60,40) scale(.95)"><g transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a5a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/><rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWinH)"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g></g>')
def sweater_svg():
    zig = "M-60,-10 " + " ".join(f"l15,{'-' if i % 2 == 0 else ''}14" for i in range(8))
    return ('<path d="M-70,-60 L-30,-74 Q0,-60 30,-74 L70,-60 L112,-10 L86,14 L62,-8 L62,70 L-62,70 L-62,-8 L-86,14 L-112,-10Z" fill="url(#gSwt)"/>'
            f'<path d="{zig}" stroke="#f4fff4" stroke-width="7" fill="none" stroke-linejoin="round"/><rect x="-62" y="58" width="124" height="14" rx="6" fill="#2f8f4c"/>'
            '<ellipse cx="-24" cy="-40" rx="26" ry="10" fill="#fff" opacity=".25"/>')
def cap_svg():
    return ('<path d="M-60,10 C-66,-62 66,-62 60,10Z" fill="url(#gCap)"/><path d="M-50,-20 Q0,-36 50,-20" stroke="#fff3f7" stroke-width="6" fill="none"/>'
            '<rect x="-64" y="0" width="128" height="20" rx="9" fill="url(#gCuff)"/><circle cx="0" cy="-52" r="15" fill="url(#gPom)"/>')
def line():
    pegs = lambda x, y: f'<rect x="{x-5}" y="{y-14}" width="10" height="24" rx="3" fill="#ffb347"/>'
    return ('<g><rect x="990" y="1060" width="16" height="660" rx="7" fill="url(#gWood)"/><circle cx="998" cy="1058" r="11" fill="#c98a4e"/>'
            '<g id="line" transform="translate(0,0)"><path d="M400,1150 Q700,1140 998,1066" stroke="#f3dcae" stroke-width="5" fill="none"/>'
            f'<g id="hangC" transform="translate({CAP0[0]},{CAP0[1]+18}) scale(.8)">{cap_svg()}</g>{pegs(CAP0[0], CAP0[1]-14)}'
            f'<g id="hangS" transform="translate({SWEAT0[0]},{SWEAT0[1]+50}) scale(.8)">{sweater_svg()}</g>{pegs(SWEAT0[0]-50, SWEAT0[1]-14)}{pegs(SWEAT0[0]+44, SWEAT0[1]-20)}'
            '</g></g>')
def pump():
    x, y = PUMP
    stone = (f'<ellipse cx="840" cy="1764" rx="210" ry="18" fill="#4a5a3a" opacity=".18"/><rect x="640" y="1712" width="380" height="48" rx="18" fill="url(#gStone)"/>'
             '<path d="M700,1724 h60 M800,1740 h70 M900,1726 h50" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".5"/>')
    body = (f'<g filter="url(#f3d)"><rect x="812" y="1440" width="56" height="276" rx="20" fill="url(#gPump)"/>'
            '<rect x="798" y="1690" width="84" height="30" rx="10" fill="url(#gPumpCap)"/>'
            '<ellipse cx="840" cy="1440" rx="40" ry="22" fill="url(#gPumpCap)"/><circle cx="840" cy="1418" r="14" fill="url(#gPumpCap)"/></g>'
            '<path d="M816,1580 C790,1580 770,1576 752,1584 L748,1602 C766,1596 790,1600 816,1602Z" fill="url(#gPump)"/>'
            '<rect x="824" y="1470" width="10" height="200" rx="5" fill="#ffffff" opacity=".35"/>')
    hdl = ('<g id="handle" transform="rotate(0 830 1560)"><path d="M830,1560 L612,1592" stroke="#2a64a8" stroke-width="20" stroke-linecap="round"/>'
           '<path d="M826,1554 L618,1584" stroke="#a8e0ff" stroke-width="5" stroke-linecap="round" opacity=".6"/><circle cx="612" cy="1592" r="16" fill="url(#gPumpCap)"/><circle cx="830" cy="1560" r="12" fill="#22589c"/></g>')
    stream = ('<g transform="translate(748,1598)"><g id="stream" opacity="0" transform="scale(1,0.1)"><path d="M-10,0 C-14,40 -6,90 -10,124 L10,124 C6,90 14,40 10,0Z" fill="url(#gWater)" opacity=".9"/>'
              '<path d="M-2,8 C-4,40 0,80 -2,110" stroke="#ffffff" stroke-width="4" opacity=".8"/></g></g>')
    bucket = (f'<g transform="translate({BUCKET[0]},{BUCKET[1]})"><g filter="url(#f3d)"><path d="M-56,-70 L-46,0 Q0,12 46,0 L56,-70Z" fill="url(#gBucket)"/></g>'
              '<ellipse cx="0" cy="-70" rx="56" ry="13" fill="#9fb2c6"/><g id="bwater" transform="translate(0,0)"><ellipse cx="0" cy="-64" rx="48" ry="9" fill="#9ad8f5"/></g>'
              '<path d="M-56,-70 Q0,-150 56,-70" stroke="#8fa2b8" stroke-width="5" fill="none"/></g>')
    return stone + body + stream + bucket
def handle_svg():
    return ('<g id="handle" transform="rotate(0 830 1560)"><path d="M830,1560 L612,1592" stroke="#2a64a8" stroke-width="20" stroke-linecap="round"/>'
           '<path d="M826,1554 L618,1584" stroke="#a8e0ff" stroke-width="5" stroke-linecap="round" opacity=".6"/><circle cx="612" cy="1592" r="16" fill="url(#gPumpCap)"/><circle cx="830" cy="1560" r="12" fill="#22589c"/></g>')
def soap_svg():
    return '<g filter="url(#f3d)"><rect x="-30" y="-16" width="60" height="30" rx="13" fill="url(#gSoap)"/></g><ellipse cx="-10" cy="-8" rx="13" ry="5" fill="#fff" opacity=".7"/>'
def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a4a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')
def splash_svg():
    return "".join(f'<path d="M0,0 Q{dx*.5:.0f},{dy-10:.0f} {dx},{dy}" stroke="#bfe9ff" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="{dx}" cy="{dy}" r="8" fill="#dff5ff"/>' for dx, dy in ((-50, -50), (-20, -78), (16, -70), (46, -44), (-64, -10)))

def html():
    build()
    spk = ('<g id="spk" transform="translate(0,0)"><g id="spkz" opacity="0" transform="scale(.2)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({84*math.cos(a):.0f},{84*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g></g>')
    bbs = "".join(f'<g id="bb{k}" class="bb" opacity="0" transform="translate(0,0) scale(.2)">{bubble(22 + (k * 7) % 16)}</g>' for k in range(22))
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mshiv">{MITHU}</g></g></g></g>'
    golu = f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="shiv"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>'
    shadowG = f'<ellipse cx="{GX}" cy="{GY+6}" rx="150" ry="20" fill="#3a4a2a" opacity=".2"/>'
    bunny = f'<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    import re
    BW = BUNNY
    for idn in re.findall(r'id="([a-zA-Z0-9_-]+)"', BUNNY): BW = BW.replace(f'id="{idn}"', f'id="bw{idn[1:] if idn.startswith("b-") else "-"+idn}"')
    BW = BW.replace('class="bpup"', 'class="bwpup"')
    bwash = f'<g id="bwash" opacity="0" transform="{tfr(*BWASH, 0, BS)}"><g id="bwashi"><g filter="url(#f3d)">{BW}</g></g></g>'
    streak = '<g id="zstreak" opacity="0">' + "".join(f'<path d="M{x0},{y} H{x1}" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>' for x0, x1, y in ((240, 760, 1300), (300, 700, 1340), (260, 640, 1380))) + '</g>'
    soapf = f'<g id="soapf" transform="{tfr(*SOAP0)}">{soap_svg()}</g>'
    swtf = f'<g id="swtf" opacity="0" transform="{tfr(*SWEAT0)}">{sweater_svg()}</g>'
    capf = f'<g id="capf" opacity="0" transform="{tfr(*CAP0)}">{cap_svg()}</g>'
    bigb = f'<g id="bigb" opacity="0" transform="{tfr(0,0)}">{bubble(52)}</g>'
    popring = f'<g id="popring" opacity="0" transform="{tfr(*HAT_W)}"><circle r="60" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="10 14"/></g>'
    splash = f'<g id="splash" opacity="0" transform="translate(742,1700) scale(.3)">{splash_svg()}</g><g id="splash2" opacity="0" transform="translate(0,0)">{splash_svg()}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}</defs>
<g id="zoomw" transform="translate(-108,-384) scale(1.2)">
{sky()}
{hut()}
{mist_layer()}
{line()}
{mithu}
{pump()}
{crate()}
{shadowG}
{streak}
{golu}
{handle_svg()}
{soapf}
{bunny}
{bwash}
{splash}
{swtf}{capf}
{bbs}
{bigb}{popring}
{spk}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#dcecf8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:150px;width:780px;top:350px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:62px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.word .pill{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:10px 34px 16px}
.pills{display:flex;gap:18px;justify-content:center}.pills .p{background:rgba(255,255,255,.95);border-radius:40px;padding:14px 10px 18px;width:300px;opacity:0;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.pills .ph{font-size:70px;font-weight:800;line-height:1.15}.pills .pe{font-size:52px;font-weight:800;line-height:1.05}
.badge{position:absolute;top:282px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#d81b60;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
