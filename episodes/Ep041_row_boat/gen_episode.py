"""Golu & Dost Ep 41 — गोलू की कविता #11: नाव चलाओ! साथ-साथ | Row, Row, Row Your Boat (soft-3D glossy).
One wide boat on a scrolling winter river (bank tiles + water tiles). Bunny rows fast, Golu slow -> the boat only bobs; together it glides.
At "life is but a dream" ONLY water + bank dissolve: the boat is a painted cardboard box on a blue bedsheet in Golu's playroom (Ep36 room).
Motion (scroll, bob, oars, rowing arms) = Python functions of time written as attr-transform sets at 30 fps, 4 ms early.
usage: python3 gen_episode.py <project dir>   (needs timing.json here and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5; FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props18 as P18, props35 as P35
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]; CUE = dict(T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda l: CUE[l] + D[l]
def f(v): return f"{v:.3f}"

# ---------------- cast
exec(open(f"{HERE}/golu_rig_ep20.py").read())          # Golu v2 (+ bow knot); Ep20 clothes stay hidden: scarf only
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
KIDS = ns["KIDS"]; ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka[ka.index('<g id="kA">'):ka.rindex('</g>')]; kb = kb[kb.index('<g id="kB">'):kb.rindex('</g>')]
MITHU = open(f"{HERE}/mithu_src.txt").read(); BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
BUNNY = BUNNY[:BUNNY.index('<g id="b-stars">')] + '</g></g>'
lg = P35.lg
def vest(w, t, b, k=1.0):
    """life jacket: two puffy red panels, white bands, yellow buckle straps (w = half width, t/b = top/bottom y)"""
    h = b - t; o = ""
    for s in (-1, 1):
        o += (f'<path d="M{s*w*.16:.0f},{t+h*.12:.0f} Q{s*w*.3:.0f},{t-h*.06:.0f} {s*w*.62:.0f},{t:.0f} Q{s*w*1.02:.0f},{t+h*.3:.0f} {s*w*.98:.0f},{t+h*.62:.0f} Q{s*w*.94:.0f},{b:.0f} {s*w*.6:.0f},{b:.0f} L{s*w*.06:.0f},{b:.0f} L{s*w*.06:.0f},{t+h*.3:.0f}Z" fill="url(#gVest)"/>'
              f'<path d="M{s*w*.09:.0f},{t+h*.5:.0f} L{s*w*.97:.0f},{t+h*.46:.0f}" stroke="#fff" stroke-width="{h*.11*k:.0f}" opacity=".95"/>'
              f'<ellipse cx="{s*w*.5-w*.1:.0f}" cy="{t+h*.2:.0f}" rx="{w*.16:.0f}" ry="{h*.07:.0f}" fill="#fff" opacity=".4"/>')
    for y in (.36, .7):
        o += f'<path d="M{-w*.3:.0f},{t+h*y:.0f} H{w*.3:.0f}" stroke="#3a4a6a" stroke-width="{h*.06:.0f}"/><rect x="{-w*.11:.0f}" y="{t+h*y-h*.06:.0f}" width="{w*.22:.0f}" height="{h*.12:.0f}" rx="{h*.03:.0f}" fill="#ffd23f"/>'
    return f'<g class="vest">{o}</g>'
def ins(s, mark, add): assert s.count(mark) == 1, mark; return s.replace(mark, add + mark)
for k in ('<path d="M118,-150 q50,-6 56,-52" stroke="#7d97df" stroke-width="13" fill="none" stroke-linecap="round"/>', '<circle cx="176" cy="-206" r="11" fill="#5f7fd6"/>'):
    assert k in GOLU; GOLU = GOLU.replace(k, '')     # tail: hidden, he is seated (it looked like a second oar handle)
GOLU = ins(GOLU, '<g id="g-sweat"', vest(138, -268, -50))
BUNNY = ins(BUNNY, '<g id="b-armL">', vest(74, -166, -30))
ka = ins(ka, '<g id="kA-armL">', vest(84, -258, -110)); kb = ins(kb, '<g id="kB-armL">', vest(78, -258, -110))
MITHU = ins(MITHU, '<g id="m-wing">', f'<g transform="translate(8,0)">{vest(54, -142, -30)}</g>')
# rowing arms are driven by attr transforms only
assert 'id="g-armR"' in GOLU and 'id="b-armR"' in BUNNY

def bucket(s=1.0, handle=True):     # red toy bucket, open side DOWN (as a hat); origin = rim centre
    return (f'<g transform="scale({s})">' + ('<path d="M-50,0 Q0,66 50,0" stroke="#ffd23f" stroke-width="7" fill="none" stroke-linecap="round"/>' if handle else '') +
            '<path d="M-58,2 L-42,-74 Q0,-92 42,-74 L58,2 Q0,18 -58,2Z" fill="url(#gBuck)"/><ellipse cx="0" cy="-77" rx="41" ry="11" fill="#ff8d82"/>'
            '<path d="M-61,0 Q0,18 61,0" stroke="#ffb3aa" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<path d="M0,-58 l7,14 15,2 -11,11 3,15 -14,-7 -14,7 3,-15 -11,-11 15,-2Z" fill="#ffd23f"/><ellipse cx="-30" cy="-42" rx="7" ry="22" fill="#fff" opacity=".45" transform="rotate(10 -30 -42)"/></g>')
HATS = 1.12
MITHU = ins(MITHU, '<g id="m-beak">', f'<g id="m-hat" opacity="0"><g transform="translate(12,-222) rotate(-12)">{bucket(HATS, False)}</g></g>')

defs = ns["defs"] + F3D + P18.DEFS + P35.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"), rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"), rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"), rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gVest", [(0, "#ff9a86"), (.5, "#ff5242"), (1, "#d22a22")], "38%", "25%", "85%"), rg("gBuck", [(0, "#ff9a8a"), (.5, "#f9423a"), (1, "#bf1f1c")], "32%", "35%", "80%"),
    rg("gSwt", [(0, "#9be8a8"), (1, "#25864a")]), rg("gCap", [(0, "#ffb3cc"), (1, "#d9406f")]), rg("gPom", [(0, "#fff"), (1, "#f4b6cb")]), rg("gMitY", [(0, "#fff1a8"), (1, "#e59a10")]), rg("gSock", [(0, "#ff8a8a"), (1, "#b82c2c")]), rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")]),
    rg("gDuck", [(0, "#fffbd0"), (.5, "#ffe15a"), (1, "#f0b01c")], "38%", "28%", "78%"), rg("gTree", [(0, "#b6e88a"), (.55, "#6cc257"), (1, "#3d9443")], "38%", "28%", "78%"),
    rg("gSun", [(0, "#fffbe0"), (.6, "#ffe27a"), (1, "#ffc93c")], "40%", "35%", "70%"), rg("gSunPatch", [(0, "#fff6d0aa"), (1, "#fff6d000")], "50%", "50%", "50%"),
    lg("gWall", [(0, "#fff6e4"), (.7, "#ffeccf"), (1, "#f8ddb8")]), lg("gWin", [(0, "#a9cdee"), (.6, "#d6e8f8"), (1, "#f3f7ff")]), lg("gFloor", [(0, "#f0c08c"), (1, "#dca06a")]),
    lg("gCurt", [(0, "#ffffff"), (1, "#e3dcff")]), lg("gCup", [(0, "#7fd6c8"), (1, "#3fa79b")]),
    lg("gCard", [(0, "#e8bd86"), (.5, "#d6a468"), (1, "#bd8649")]), lg("gCardIn", [(0, "#a97640"), (1, "#8f6132")]),
    lg("gPaint", [(0, "#ff9f86"), (.5, "#ff7563"), (1, "#e2503f")]), '<linearGradient id="gWatF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd0e6" stop-opacity=".4"/><stop offset=".2" stop-color="#45bbd8" stop-opacity=".62"/><stop offset=".42" stop-color="#2fa5c8"/><stop offset="1" stop-color="#1c7fa3"/></linearGradient>',
    lg("gSheet", [(0, "#a8d8ff"), (.5, "#74b9f2"), (1, "#4f97dc")]),
    '<clipPath id="clipWin"><rect x="912" y="764" width="168" height="298" rx="14"/></clipPath>', '<clipPath id="clipF"><rect x="-200" y="900" width="1500" height="748"/></clipPath>',
])
def opt(x): return x
exec(open(f"{HERE}/room36.py").read())
exec(open(f"{HERE}/h_sparkle.py").read())

# ---------------- layout
G = 1440                                   # gunwale y
BX, BY, BS = 172, G + 32, .62              # Bunny (stern)
GX, GY, GS = 492, G + 66, .74              # Golu
AX, AY, KS = 792, G + 72, .56              # Pari
CX, CY = 936, G + 66                       # Chintu
MX, MY, MS = 800, 1128, .62                # Mithu on the mast bar
WF = 1576                                  # front waterline
HAT_P = (MX + 12 * MS, MY - 222 * MS)
FLOAT_P = (724, 1672)                      # bucket floats here before the splash
TW = 1400                                  # scrolling tile width

# ---------------- motion
import bisect
def smooth(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
t_sync, t_f0, t_f1, t_dr, t_back = T["sync"], T["fast0"], T["fast1"], T["dream"], T["back"]
def speed(t):
    if t >= t_back + .3: return 0
    v = 150 * smooth(t_sync + .3, t_sync + 1.6, t) + 620 * smooth(t_f0, t_f0 + .7, t) - 620 * smooth(t_f1 - .3, t_f1 + .5, t)
    return v * (1 - smooth(t_dr - .1, t_dr + .6, t))
NF = int(round(DUR * FPS)); XS = [0.0]
for i in range(1, NF + 1): XS.append(XS[-1] + speed(i / FPS) / FPS)
def X(t): return 0.0 if t > T["room"] + .1 else XS[min(NF, max(0, int(round(t * FPS))))]
V1 = CUE["v1"]
def phase_sync(t):     # one stroke per second on the grid; per beat in the fast ride
    p = t - V1
    a, b = 21.0 if False else math.ceil(t_f0 * 2) / 2, math.floor(t_f1 * 2) / 2
    p += max(0, min(t, b) - a)
    return p
def ph(t, who):
    w = 2.6 if who == "B" else .5
    if t > t_back: t2 = t - DUR; return w * t2 + (.1 if who == "B" else .35)
    if t < T["clash"]: return w * t + (.1 if who == "B" else .35)
    return phase_sync(t)
def amp(t):
    """oar swing amount: out of step -> rest (clash..sync) -> in step -> rest in the room -> out of step again"""
    if t < T["clash"]: return 1
    if t > t_back: return smooth(t_back, t_back + .3, t)
    if t < t_sync + 1.5: return smooth(t_sync + .05, t_sync + .35, t)
    if CUE["b2"] - .1 < t < t_f0 + .1: return 1 - .85 * smooth(CUE["b2"] - .1, CUE["b2"] + .2, t) + .85 * smooth(T["nod"] + .3, t_f0 + .1, t)
    return 1 - smooth(t_dr, t_dr + .5, t)
def stroke(t, who):
    p = 2 * math.pi * ph(t, who); a = amp(t)
    return a * math.cos(p), a * math.sin(p)          # c: blade right(+)/left(-); s>0 = pulling (blade deep)
ARM = {"G": ((128, -226), (30, 108), GX, GY, GS, 13), "B": ((60, -148), (26, 70), BX, BY, BS, 18)}
def oar(t, who):
    (px, py), (dx, dy), ox, oy, s, A = ARM[who]; c, sn = stroke(t, who)
    beta = A * c + (2 if who == "B" else 0); r = math.radians(beta)
    hx = ox + s * (px + dx * math.cos(r) - dy * math.sin(r)); hy = oy + s * (py + dx * math.sin(r) + dy * math.cos(r))
    ang = -(31 if who == "G" else 25) * c - 4
    ln = .95 + .11 * sn
    return beta, f"translate({hx:.1f},{hy:.1f}) rotate({ang:.1f}) scale(1,{ln:.3f})"
def bob(t):
    still = smooth(t_dr + .1, t_dr + .7, t) * (1 - smooth(t_back, t_back + .3, t)); k = 1 - still
    fast = smooth(t_f0, t_f0 + .6, t) - smooth(t_f1 - .2, t_f1 + .4, t)
    conf = (1 - smooth(T["clash"] + .5, t_sync, t)) if t < t_back else smooth(t_back, t_back + .3, t)
    tt = t if t <= t_back else t - DUR
    y = k * (5 * math.sin(math.pi * tt) + conf * 6 * math.sin(2 * math.pi * 1.3 * tt) + fast * 6 * math.sin(4 * math.pi * tt))
    x = k * (conf * 13 * math.sin(2 * math.pi * .9 * tt) + fast * 14 + (10 * math.sin(math.pi * (t - CUE["v3"])) if CUE["v3"] < t < CUE["v4"] else 0))
    r = k * (1.0 * math.sin(math.pi * tt + .6) + conf * 1.0 * math.sin(2 * math.pi * .9 * tt) - fast * 1.2)
    if T["clash"] < t < T["clash"] + .9: u = (t - T["clash"]) / .9; y -= 24 * math.sin(math.pi * min(1, u * 1.6)) * (1 - u)
    return f"translate({x:.1f},{y:.1f}) rotate({r:.2f} 540 1560)"

J = []
exec(open(f"{HERE}/h_tl.py").read())
_l, _b = look, blook      # QA: keep the pupils on the eyes
def look(x, t, y=0): _l(max(-13, min(13, x)), t, max(-16, min(11, y)))
def blook(x, t, y=0): _b(max(-12, min(12, x * .6)), t, max(-8, min(8, y * .5)))
def fr(sel, fn):
    last = None
    for i in range(NF):
        t = i / FPS; v = fn(t)
        if v == last: continue
        if i == 0: tl(f'gsap.set("{sel}",{{attr:{{transform:"{v}"}}}});')
        tl(f'S("{sel}","{v}",{max(0, t - .004):.4f});'); last = v

WORDS = [("wHook", "नाव चलाओ!", "Row the boat!", "#e8435e"), ("wFast", "तेज़", "Fast", "#e65100"), ("wSlow", "धीरे", "Slow", "#00695c"), ("wSpl", "छपाक!", "Splash!", "#0277bd"),
    ("wOar", "चप्पू", "Oar", "#8d4b1f"), ("wTog", "साथ-साथ", "Together", "#6a1fc2"), ("wQ", "तेज़?", "Faster?", "#e65100"), ("wFT", "साथ-साथ, तेज़!", "Fast, together!", "#e65100"),
    ("wBox", "डिब्बे की नाव!", "A box boat!", "#8d4b1f"), ("wSafe", "बड़ों के साथ + लाइफ़ जैकेट", "With grown-ups + life jacket", "#c62828"), ("wAg", "फिर से?", "Again?", "#6a1fc2")]
LYR = [("v1", "चप्पू चलाओ, नाव चलाओ!", "Row the oars, row the boat!", "#1565c0"), ("v2", "धीरे-धीरे पानी में!", "Slowly, slowly on the water!", "#00695c"),
    ("v3", "हँसते-गाते, हँसते-गाते!", "Laughing, singing, laughing, singing!", "#c2185b"), ("v4", "सपनों की कहानी में!", "In a story made of dreams!", "#6a1fc2"),
    ("e1", "चलाओ, चलाओ, नाव चलाओ", "Row, row, row your boat,", "#1565c0"), ("e2", "नदी में धीरे-धीरे", "Gently down the stream!", "#00695c"),
    ("e3", "हँसते-गाते, हँसते-गाते", "Merrily, merrily, merrily, merrily,", "#c2185b"), ("e4", "ये तो बस एक सपना है!", "Life is but a dream!", "#6a1fc2")]
RECAP = [("rc1", "धीरे", "Slow", "#00695c"), ("rc2", "तेज़", "Fast", "#e65100"), ("rc3", "साथ-साथ", "Together", "#6a1fc2")]
def overlays():
    w = '<div class="badge">गोलू की कविता #11 · Golu\'s Rhymes</div>'
    for i, hi, en, c in WORDS:
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    for i, hi, en, c in LYR:
        a, b = ((hi, "hi"), (en, "en")) if i[0] == "v" else ((en, "hi"), (hi, "en"))
        w += f'<div class="word lyr" id="l{i}"><div class="card"><div class="{a[1]}" style="color:{c}">{a[0]}</div><div class="{b[1]}" style="color:#33507a">{b[0]}</div></div></div>'
    return w + '<div id="recap">' + "".join(f'<div class="pill" id="{i}"><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c in RECAP) + '</div>'

# ---------------- art
def hull():
    P = "M62,1372 Q52,1440 96,1560 Q108,1604 160,1606 L940,1606 Q990,1604 1004,1560 Q1050,1440 1044,1356 Q1010,1440 930,1444 L170,1444 Q92,1438 62,1372Z"
    tape = '<g transform="rotate(-7 300 1520)"><rect x="236" y="1494" width="140" height="44" rx="4" fill="#e9cf9c"/><path d="M236,1494 l0,44 M376,1494 l0,44" stroke="#cfae74" stroke-width="4" stroke-dasharray="6 5"/><rect x="236" y="1500" width="140" height="9" fill="#fff" opacity=".35"/></g>'
    arrows = "".join(f'<path d="M{x},1578 V1512 M{x-19},1532 L{x},1508 L{x+19},1532" stroke="#7a4a1e" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in (846, 898)) + '<path d="M826,1592 H918" stroke="#7a4a1e" stroke-width="8" stroke-linecap="round"/>'
    star = '<path d="M552,1484 l12,26 28,4 -20,20 5,28 -25,-13 -25,13 5,-28 -20,-20 28,-4Z" fill="#ffd23f" stroke="#ffd23f" stroke-width="8" stroke-linejoin="round"/>'
    waves = '<path d="M112,1574 q22,-20 44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>'
    flute = "".join(f'<path d="M{x},1452 V1598" stroke="#b98246" stroke-width="3" opacity=".35"/>' for x in range(130, 985, 28))
    return (f'<clipPath id="clipH"><path d="{P}"/></clipPath><path d="{P}" fill="url(#gCard)"/>'
            f'<g clip-path="url(#clipH)">{flute}<g id="paint"><rect x="40" y="1340" width="1020" height="270" fill="url(#gPaint)" opacity=".93"/><rect x="40" y="1466" width="1020" height="10" fill="#fff" opacity=".5"/></g>{waves}{star}{arrows}{tape}'
            f'<path d="M100,1462 Q540,1474 980,1458" stroke="#fff" stroke-width="10" opacity=".28" fill="none"/></g>'
            f'<path d="M62,1372 Q92,1438 170,1444 L930,1444 Q1010,1440 1044,1356" stroke="#fff3dd" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M62,1372 Q92,1438 170,1444 L930,1444 Q1010,1440 1044,1356" stroke="#d9b27a" stroke-width="4" fill="none" stroke-linecap="round" transform="translate(0,9)" opacity=".7"/>')
def flaps():       # cardboard flaps: only seen once the paint magic is gone
    return ('<g id="flaps" opacity="0"><path d="M100,1446 L54,1530 L150,1548 L186,1448Z" fill="#dfb27a"/><path d="M100,1446 L54,1530 L150,1548" stroke="#b98246" stroke-width="5" fill="none"/>'
            '<path d="M984,1440 L1040,1524 L946,1546 L914,1446Z" fill="#dfb27a"/><path d="M984,1440 L1040,1524 L946,1546" stroke="#b98246" stroke-width="5" fill="none"/></g>')
def oar_svg(who):
    grip = ('<ellipse cx="0" cy="0" rx="25" ry="23" fill="url(#gLeg)"/><ellipse cx="-7" cy="-8" rx="9" ry="6" fill="#fff" opacity=".35"/>' if who == "G"
            else '<ellipse cx="0" cy="0" rx="17" ry="16" fill="url(#gBun)"/>')
    c = "#ffd23f" if who == "G" else "#ff8fb8"
    u = 50 if who == "G" else 24
    return (f'<rect x="-9" y="{-u}" width="18" height="{170+u}" rx="9" fill="url(#gWood)"/><rect x="-4" y="{6-u}" width="5" height="{158+u}" rx="2" fill="#ffe0b8" opacity=".6"/>'
            f'<path d="M-9,150 C-36,166 -36,240 -24,256 Q0,268 24,256 C36,240 36,166 9,150Z" fill="{c}"/><path d="M0,166 V240" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".6"/>{grip}')
def stitched(col): return (P18.baby(col) + '<path d="M-24,-10 q-6,10 0,20 M-8,-22 q14,-4 26,4 M-10,21 q14,5 26,-3" stroke="#fff" stroke-width="3.5" stroke-dasharray="6 5" fill="none" stroke-linecap="round"/>')
FISH = [("gBabyY", 420), ("gBabyB", 775), ("gBabyL", 945)]
def duck():
    return ('<g><ellipse cx="0" cy="10" rx="70" ry="9" fill="#3f7f9f" opacity=".3"/><path d="M-62,-22 Q-92,-46 -84,-60 Q-60,-52 -44,-40Z" fill="url(#gDuck)"/><ellipse cx="-8" cy="-22" rx="62" ry="36" fill="url(#gDuck)"/>'
            '<ellipse cx="-18" cy="-26" rx="32" ry="18" fill="#f6c231" opacity=".75"/><circle cx="36" cy="-72" r="36" fill="url(#gDuck)"/><path d="M62,-76 Q96,-74 94,-62 Q76,-54 60,-60Z" fill="#ff8a2a"/>'
            '<ellipse cx="42" cy="-80" rx="7" ry="9" fill="#2a1a2e"/><circle cx="45" cy="-84" r="3" fill="#fff"/><ellipse cx="30" cy="-62" rx="8" ry="5" fill="#ff9eb1" opacity=".8"/></g>')
def tree(x, y, s): return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-13" y="-110" width="26" height="112" rx="10" fill="url(#gWood)"/><circle cx="0" cy="-190" r="92" fill="url(#gTree)"/><circle cx="-66" cy="-140" r="58" fill="url(#gTree)"/><circle cx="66" cy="-142" r="60" fill="url(#gTree)"/><ellipse cx="-30" cy="-232" rx="34" ry="16" fill="#fff" opacity=".3"/></g>')
def reed(x, h): return (f'<path d="M{x},1140 q4,{-h*.6:.0f} -6,{-h}" stroke="#6f9f4a" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="{x-6}" cy="{1140-h+14}" rx="7" ry="18" fill="#9a6a3e"/>')
def bank_tile():
    o = f'<rect x="0" y="1052" width="{TW+2}" height="74" fill="url(#gBank)"/><path d="M0,1056 H{TW+2}" stroke="#d8f0b0" stroke-width="10" opacity=".8"/>'
    o += tree(150, 1070, 1.0) + tree(690, 1066, .8) + tree(1090, 1072, 1.15)
    o += "".join(reed(x, h) for x, h in ((330, 90), (356, 120), (384, 96), (900, 100), (926, 126), (1290, 92), (1318, 116)))
    o += "".join(f'<g transform="translate({x},{y})">' + "".join(f'<circle cx="{11*math.cos(a*1.257):.1f}" cy="{11*math.sin(a*1.257):.1f}" r="8" fill="{c}"/>' for a in range(5)) + '<circle r="6" fill="#ffd447"/></g>' for x, y, c in ((60, 1092, "#ff8fb8"), (250, 1098, "#fff"), (520, 1090, "#ffb04a"), (800, 1098, "#ff8fb8"), (1010, 1092, "#fff"), (1220, 1098, "#b98cf0")))
    return o
def dashes(y0, y1, n, col, seed, w=5):
    o = ""
    for i in range(n):
        x = (i * 197 + seed * 61) % TW; y = y0 + (i * 83 + seed * 29) % (y1 - y0); L = 34 + (i * 31) % 50
        for xx in (x, x - TW): o += f'<path d="M{xx},{y} q{L/2},-9 {L},0" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    return o
def two(inner): return inner + f'<g transform="translate({TW},0)">{inner}</g>'
def sheet():      # blue bedsheet on the floor
    folds = "".join(f'<path d="M{x},{y} q{w/2},{-h} {w},0" stroke="{c}" stroke-width="{k}" fill="none" stroke-linecap="round" opacity="{o}"/>' for x, y, w, h, c, k, o in
        ((40, 1664, 260, 26, "#cfeaff", 12, .8), (360, 1690, 330, 24, "#cfeaff", 12, .7), (760, 1662, 280, 28, "#cfeaff", 12, .8), (120, 1730, 340, 30, "#3f86cc", 10, .35), (560, 1752, 380, 28, "#3f86cc", 10, .35), (250, 1800, 300, 22, "#cfeaff", 10, .6)))
    return f'<path d="M-40,1604 Q120,1572 300,1600 T660,1592 T1120,1600 L1120,1800 Q960,1856 800,1826 T460,1842 T120,1832 L-40,1846Z" fill="url(#gSheet)"/>{folds}<path d="M1120,1800 Q960,1856 800,1826 T460,1842 T120,1832 L-40,1846" stroke="#e9f6ff" stroke-width="12" fill="none" opacity=".9"/>'
def spray(i, x):   # fast-ride spray
    return f'<g id="spr{i}" opacity="0">' + "".join(f'<circle cx="{x+dx}" cy="{1590+dy}" r="{r}" fill="#d9f7ff"/>' for dx, dy, r in ((0, 0, 13), (-30, -26, 10), (24, -34, 8), (-58, -6, 8), (-12, -58, 6))) + '</g>'

# ---------------- build
def kcheer(t, hold=.8):
    for k, a, o1, o2 in (("A", 98, "-62 -230", "62 -230"), ("B", 115, "-60 -232", "60 -232")):
        for sd, o, s in (("L", o1, 1), ("R", o2, -1)):
            tl(f'tl.to("#k{k}-arm{sd}",{{rotation:{a*s},svgOrigin:"{o}",duration:.2,ease:"back.out(2)"}},{f(t)}); tl.to("#k{k}-arm{sd}",{{rotation:0,svgOrigin:"{o}",duration:.28,ease:"power2.inOut"}},{f(t+hold)});')
    for k, d in (("#hA", 0), ("#hB", .06)): tl(f'tl.fromTo("{k}",{{y:0}},{{y:-18,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t+d)});')
def fish_hop(i, t, h=150, d=.5):
    c, x = FISH[i]; s = f"#fi{i}"
    tl(f'tl.set("{s}",{{opacity:1}},{f(t-.02)}); tl.fromTo("{s}",{{y:90}},{{y:{-h},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("{s}",{{y:90,duration:{d/2},ease:"power2.in"}},{f(t+d/2)}); tl.set("{s}",{{opacity:0}},{f(t+d)});')
    tl(f'tl.fromTo("{s}r",{{rotation:-32}},{{rotation:32,transformOrigin:"50% 50%",duration:{d},ease:"none",immediateRender:false}},{f(t)});')
    splash_fx(i, t + d - .04)
def splash_fx(n, t):
    tl(f'tl.set("#spl{n}",{{opacity:1}},{f(t)}); tl.fromTo("#spl{n}i",{{y:45}},{{y:0,duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#spl{n}",{{opacity:0,duration:.25,ease:"power2.in"}},{f(t+.3)});')
def cam(t, s, d=.4, ease="power2.inOut"): tl(f'tl.to("#cam",{{scale:{s},duration:{d},ease:"{ease}"}},{f(t)});')
def blush_eyes(t0, t1):    # kids close their eyes
    tl(f'tl.to(".kpup",{{scaleY:.12,transformOrigin:"50% 50%",duration:.12}},{f(t0)}); tl.to(".kpup",{{scaleY:1,transformOrigin:"50% 50%",duration:.12}},{f(t1)});')
def build():
    tl('const S=(s,v,t)=>tl.set(s,{attr:{transform:v}},t);')
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set("#cam",{transformOrigin:"48% 72%"});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:0}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0); tl.to("#mbob",{{y:-6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#kA-head",{{rotation:4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0); tl.to("#kB-head",{{rotation:-4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#clouds",{{x:0}},{{x:-90,duration:{T["room"]},ease:"none"}},0); tl.set("#clouds",{{x:0}},{f(T["room"]+.3)});')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t < DUR - 1.5: tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # computed motion
    fr("#hills", lambda t: f"translate({-(X(t)*.18) % TW - TW:.1f},0)"); fr("#bank", lambda t: f"translate({-(X(t)*.55) % TW - TW:.1f},0)")
    fr("#watB", lambda t: f"translate({-(X(t)*.8) % TW - TW:.1f},0)"); fr("#watF", lambda t: f"translate({-(X(t)*1.25) % TW - TW:.1f},0)")
    fr("#boat", bob)
    for w, a, o in (("G", "#g-armR", "128 -226"), ("B", "#b-armR", "60 -148")):
        fr(f"#oar{w}", lambda t: oar(t, w)[1]); fr(a, lambda t: f"rotate({oar(t, w)[0]:.1f} {o})")
    # ===== HOOK: frame 1
    tl('gsap.set("#wHook",{opacity:1,scale:1}); gsap.set("#g-brow",{opacity:0}); gsap.set("#g-worry",{opacity:1}); gsap.set("#g-smile",{opacity:0}); gsap.set("#g-frown",{opacity:1}); gsap.set("#gwrap .pup",{x:-12,y:8}); gsap.set(".bpup",{x:11,y:6}); gsap.set(".mpup",{x:-4,y:5}); tl.set("#wHook",{opacity:1,scale:1},0);'); word_out("wHook", END("h1") + .05)
    tl('tl.set("#g-brow",{opacity:0},0); tl.set("#g-worry",{opacity:1},0); tl.set("#gwrap .pup",{x:-12,y:8},0); tl.set(".bpup",{x:11,y:6},0); tl.set(".mpup",{x:-4,y:5},0);')
    for j in range(4): splash_fx(3, .12 + .52 * j)
    look(16, .9, 10); look(-4, 1.6, 4)
    tl(f'tl.set("#g-brow",{{opacity:1}},{f(END("h1"))}); tl.set("#g-worry",{{opacity:0}},{f(END("h1"))}); tl.set("#g-frown",{{opacity:0}},{f(END("h1")+.1)}); tl.set("#g-smile",{{opacity:1}},{f(END("h1")+.1)});')
    # fast / slow
    card("wFast", CUE["b1"], END("b1") + .08); look(-26, CUE["b1"], 4); blook(0, CUE["b1"], 0)
    tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:-12,duration:.1,yoyo:true,repeat:13,ease:"sine.inOut",immediateRender:false}},{f(CUE["b1"])});')
    for j in range(3): splash_fx(3, CUE["b1"] + .15 + .42 * j)
    card("wSlow", CUE["g1"], END("g1") - .05); look(0, CUE["g1"], 2); blook(22, CUE["g1"], -4)
    tl(f'tl.to("#g-trunk",{{rotation:-16,svgOrigin:"0 -352",duration:.7,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["g1"])});')
    splash_fx(4, CUE["g1"] + 1.0)
    # clash -> bucket hat
    c = T["clash"]; splash_fx(5, c); splash_fx(3, c + .05); splash_fx(4, c + .08)
    ears = lambda t, a: tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:{-a},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:{a},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t+.04)});')
    ears(c + .05, 16); trunk(-34, c + .05, .15); trunk(0, c + .8, .3); g_hop(c + .04, 22); b_hop(c + .06, 26)
    fly("#flyB", c + .06, FLOAT_P, HAT_P, 180, 348, .8, MS * HATS / 1.0, .66, mid=(716, 830))
    tl(f'tl.set("#flyB0",{{opacity:0}},{f(c+.06)}); tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(0, T["hat"]); look(24, c + .3, -26); blook(26, c + .3, -22); mlook(10, c + .2, -14); mlook(10, T["hat"] + .3, 4)
    card("wSpl", CUE["m1"] - .1, END("m1") + .1); mtalk("m1"); m_wing(CUE["m1"], 3); happy(T["hat"] + .1, END("m1")); bhappy(T["hat"] + .1, END("m1"))
    # together
    card("wOar", CUE["g2"], END("g2") + .08); look(-24, CUE["g2"], 4); blook(22, CUE["g2"], 0); trunk(18, CUE["g2"] + .1, .25); trunk(0, END("g2") + .1, .3)
    tl(f'tl.fromTo("#oarGi",{{scaleX:1}},{{scaleX:1.5,transformOrigin:"50% 50%",duration:.18,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g2"]+.1)});')
    tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:9,duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(END("g2")-.35)});')
    card("wTog", CUE["k1"], CUE["v1"] - .02); kcheer(CUE["k1"] + .05, .7); happy(CUE["k1"], CUE["v1"]); bhappy(CUE["k1"], CUE["v1"]); sparkle_at(1, CUE["k1"] + .1)
    # verses
    seq = [l[0] for l in LYR]
    for n, l in enumerate(seq):
        nxt = CUE[seq[n + 1]] if n < 7 and seq[n + 1] != "e1" else (END(l) + .12 if l == "v4" else T["dream"] + .3)
        card("l" + l, CUE[l] - .06, nxt - .06)
        g_sw = 10 if n % 2 else -10; look(g_sw, CUE[l], 0); blook(-g_sw, CUE[l], 0)
        if l not in ("e4",): tl(f'tl.fromTo("#g-trunk",{{rotation:0}},{{rotation:-14,svgOrigin:"0 -352",duration:.5,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE[l]+.4)});')
    # v2: the duck passes on the bank; everyone looks, Pari points (hand stays inside the boat)
    d0 = CUE["v2"] - .4; tl(f'tl.set("#duck",{{opacity:1}},{f(d0)}); tl.fromTo("#duck",{{x:1200}},{{x:-160,duration:4.6,ease:"none",immediateRender:false}},{f(d0)}); tl.set("#duck",{{opacity:0}},{f(d0+4.6)});')
    tl(f'tl.fromTo("#ducki",{{y:0}},{{y:-7,duration:.25,yoyo:true,repeat:17,ease:"sine.inOut",immediateRender:false}},{f(d0)});')
    tl(f'tl.to("#kA-armR",{{rotation:-98,svgOrigin:"62 -230",duration:.22,ease:"back.out(2)"}},{f(CUE["v2"])}); tl.to("#kA-armR",{{rotation:0,svgOrigin:"62 -230",duration:.3}},{f(CUE["v2"]+1.3)});')
    look(22, CUE["v2"] + .1, 24); blook(24, CUE["v2"] + .1, 18); mlook(10, CUE["v2"], 14)
    happy(CUE["v3"], CUE["v3"] + 1.9); bhappy(CUE["v3"], CUE["v3"] + 1.9)
    for j, i in enumerate((0, 1, 2)): fish_hop(i, CUE["v4"] + .25 + j * .5, 110)
    look(0, CUE["v4"] + .1, 20)
    # Bunny asks, waits, nod -> FAST
    card("wQ", CUE["b2"] - .05, CUE["g3"] - .05); blook(26, CUE["b2"], -6); look(-26, CUE["b2"], 4); barmL = lambda r, t: tl(f'tl.to("#b-armL",{{rotation:{r},svgOrigin:"-60 -148",duration:.2,ease:"back.out(2)"}},{f(t)});')
    barmL(105, CUE["b2"]); b_hop(CUE["b2"], 24); barmL(80, CUE["b2"]+.3); barmL(108, CUE["b2"]+.5); barmL(0, CUE["g3"] + .2); g_nod(T["nod"]); g_nod(T["nod"] + .32); look(-10, CUE["g3"], 2)
    card("wFT", CUE["g3"] + .1, T["fast1"]); cam(CUE["g3"] + .2, 1.05, .6); cam(T["fast1"] - .2, 1.0, .5)
    for j in range(8):
        t = math.ceil(t_f0 * 2) / 2 + .2 + j * .42
        if t < t_f1 - .2:
            for i in (0, 1, 2): tl(f'tl.fromTo("#spr{i}",{{opacity:.95,x:20,y:12}},{{opacity:0,x:-90,y:-46,duration:.36,ease:"power1.out",immediateRender:false}},{f(t+i*.1)});')
    tl(f'tl.set(".speed",{{opacity:.55}},{f(t_f0+.6)}); tl.fromTo(".speed",{{x:700}},{{x:-900,duration:.5,repeat:{max(1,int((t_f1-t_f0-.7)/.5)-1)},stagger:.13,ease:"none",immediateRender:false}},{f(t_f0+.6)}); tl.to(".speed",{{opacity:0,duration:.2}},{f(t_f1-.3)});')
    for a in (t_f0 + .7, t_f0 + 1.5, t_f0 + 2.3): ears(a, 18)
    kcheer(CUE["k2"], 1.6); happy(CUE["k2"], CUE["e1"] - .3); bhappy(CUE["k2"], CUE["e1"] - .3)
    tl(f'tl.fromTo("#m-wing",{{rotation:0}},{{rotation:-34,svgOrigin:"-24 -140",duration:.1,yoyo:true,repeat:15,immediateRender:false}},{f(t_f0+.7)});')
    # e2 petals, e3 four hops
    tl(f'tl.set(".petal",{{opacity:.95}},{f(CUE["e2"]-.2)}); tl.fromTo(".petal",{{y:-60,x:0,rotation:0}},{{y:760,x:-120,rotation:200,duration:2.6,stagger:.16,ease:"sine.in",immediateRender:false}},{f(CUE["e2"]-.2)}); tl.to(".petal",{{opacity:0,duration:.3}},{f(CUE["e2"]+2.2)});')
    look(6, CUE["e2"], -22); blook(6, CUE["e2"], -20)
    for j, i in enumerate((0, 1, 2, 0)): fish_hop(i, CUE["e3"] + .06 + .49 * j, 150, .46)
    look(0, CUE["e3"], 18); blook(14, CUE["e3"], 14)
    # e4: dream — eyes close, shimmer, ONLY water + bank dissolve
    dr, rm = T["dream"], T["room"]
    happy(CUE["e4"] + .5, rm + .35); bhappy(CUE["e4"] + .5, rm + .4); blush_eyes(CUE["e4"] + .5, rm + .35)
    for k in range(2, 8): sparkle_at(k, dr - .5 + (k - 2) * .14)
    tl(f'tl.to("#river",{{opacity:0,duration:.6,ease:"sine.inOut"}},{f(dr)}); tl.to("#front",{{opacity:0,duration:.6,ease:"sine.inOut"}},{f(dr)}); tl.to("#sheet",{{opacity:1,duration:.45,ease:"sine.inOut"}},{f(dr)}); tl.to("#paint",{{opacity:.0,duration:.6}},{f(dr+.1)}); tl.to("#flaps",{{opacity:1,duration:.4}},{f(dr+.3)});')
    # surprise take
    g4 = CUE["g4"]; ears(rm + .4, 20); trunk(-38, rm + .4, .16); trunk(0, g4 + .7, .3); g_hop(rm + .42, 22); b_hop(rm + .5, 24)
    look(0, rm + .36, 26); look(22, g4 + .5, 16); look(-18, g4 + 1.0, 16); blook(0, rm + .42, 24); blook(20, g4 + .8, 0); mlook(-10, rm + .4, 14)
    card("wBox", g4 + .35, END("m2") + .1); kcheer(g4 + 1.2, .8); mtalk("m2"); m_wing(CUE["m2"], 4); happy(CUE["m2"], END("m2")); bhappy(CUE["m2"], END("m2"))
    for k in range(3): tl(f'tl.fromTo("#toy{k}",{{y:0}},{{y:-26,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["m2"]+.2+k*.2)});')
    # safety
    g5 = CUE["g5"]; card("wSafe", g5 + .05, END("k5") + .15); look(0, g5, 0); blook(20, g5, 0); g_nod(g5 + 1.2)
    tl(f'tl.to("#g-armL",{{rotation:-66,svgOrigin:"-128 -226",duration:.2,ease:"back.out(2)"}},{f(g5+.8)}); tl.to("#g-armL",{{rotation:-48,svgOrigin:"-128 -226",duration:.13,yoyo:true,repeat:5}},{f(g5+1.0)}); tl.to("#g-armL",{{rotation:0,svgOrigin:"-128 -226",duration:.25}},{f(END("k5"))});')
    tl(f'tl.to(".vest",{{opacity:.72,duration:.15,yoyo:true,repeat:5}},{f(g5+.9)});')
    # recap
    for j, (i, *_x) in enumerate(RECAP):
        t = CUE["r1"] + [0, .64, 1.19][j]
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.fromTo("#{i}",{{scale:1}},{{scale:1.13,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["r2"]+[.05,.45,.78][j])}); tl.to("#{i}",{{opacity:0,scale:.6,duration:.18}},{f(END("r2")+.1)});')
    happy(CUE["r2"], END("r2")); bhappy(CUE["r2"], END("r2"))
    # again? -> river pops back
    card("wAg", CUE["x1"], CUE["x2"] + .02); look(0, CUE["x1"], 6); blook(0, CUE["x1"], 4); mlook(0, CUE["x1"], 6); trunk(-24, CUE["x1"], .25); trunk(0, T["back"], .3)
    tl(f'tl.fromTo("#wAg .hi",{{scale:1}},{{scale:1.08,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(T["pause"]+.05)});')
    kcheer(CUE["x2"], .7); happy(CUE["x2"], T["back"] + .5); bhappy(CUE["x2"], T["back"] + .5)
    b = T["back"]
    tl(f'tl.to("#river",{{opacity:1,duration:.3}},{f(b)}); tl.to("#front",{{opacity:1,duration:.3}},{f(b)}); tl.to("#sheet",{{opacity:0,duration:.3}},{f(b)}); tl.to("#paint",{{opacity:1,duration:.3}},{f(b)}); tl.to("#flaps",{{opacity:0,duration:.2}},{f(b)});')
    sparkle_at(2, b); sparkle_at(5, b + .1); sparkle_at(7, b + .05)
    tl(f'tl.to("#m-all",{{rotation:16,svgOrigin:"0 0",duration:.16,yoyo:true,repeat:1}},{f(b)}); tl.set("#m-hat",{{opacity:0}},{f(b+.16)});')
    fly("#flyB", b + .16, HAT_P, FLOAT_P, 348, 180, MS * HATS, .8, .56, mid=(716, 830)); tl(f'tl.set("#flyB0",{{opacity:1}},{f(b+.72)});')
    word_in("wHook", DUR - .75); tl(f'tl.to("#gwrap .pup",{{x:-12,y:8,duration:.2}},{f(DUR-.3)}); tl.to(".bpup",{{x:11,y:6,duration:.2}},{f(DUR-.3)}); tl.to(".mpup",{{x:-4,y:5,duration:.2}},{f(DUR-.3)});')
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(DUR-.4)}); tl.set("#g-worry",{{opacity:1}},{f(DUR-.4)}); tl.set("#g-smile",{{opacity:0}},{f(DUR-.4)}); tl.set("#g-frown",{{opacity:1}},{f(DUR-.4)});')
    t = 3.4
    while t < DUR - 1.2:
        for s, o in ((("#gwrap .pup"), 0), (".mpup", 1.9), (".bpup", 1.3), ("#kA .kpup", .8), ("#kB .kpup", 2.2)):
            if s.startswith("#k") and CUE["e4"] < t + o < rm + .6: continue
            tl(f'tl.to("{s}",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+o)});')
        t += 3.2
    def lipsync(Lv, mouth, rest, origin, scales, lag=0):
        Lv = list(Lv)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            if v == prev: continue
            tt = round((i + lag) / lips["fps"], 3)
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = v
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1]); lipsync(lips["bunny"], "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])
    lipsync(lips["kids"], "#kA .kmouth", "#kA .ksmile", "0 -306", [0, .5, .8, 1.05]); lipsync(lips["kids"], "#kB .kmouth", "#kB .ksmile", "0 -302", [0, .5, .8, 1.05], 2)

def html():
    build()
    walls, cupboard = room(); walls = walls.replace('<g id="flags">', '<g id="flags" transform="translate(0,62)">')
    boat_back = ('<path d="M92,1392 L1012,1380 L960,1470 L130,1470Z" fill="url(#gCardIn)"/>'
        f'<rect x="{MX-11}" y="{MY-6}" width="22" height="330" rx="9" fill="url(#gWood)"/><rect x="{MX-78}" y="{MY}" width="156" height="18" rx="9" fill="url(#gWood)"/><circle cx="{MX-78}" cy="{MY+9}" r="13" fill="#ffd23f"/><circle cx="{MX+78}" cy="{MY+9}" r="13" fill="#ffd23f"/>'
        f'<path d="M{MX+50},{MY+16} l62,22 l-62,24z" fill="#ffb04a" stroke="#ffb04a" stroke-width="6" stroke-linejoin="round"/>')
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MX},{MY}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    kid = lambda i, x, y, art: f'<g transform="translate({x},{y}) scale({KS})"><g id="{i}"><g filter="url(#f3d)">{art}</g></g></g>'
    golu = f'<g transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
    bunny = f'<g transform="translate({BX},{BY}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    boat = (f'<g id="boat">{boat_back}{mithu}<clipPath id="clipB"><path d="M-300,0 H1400 V1470 H-300Z"/></clipPath><g clip-path="url(#clipB)">{kid("hB", CX, CY, kb)}{kid("hA", AX, AY, ka)}{golu}{bunny}</g>'
            f'<g id="hull" filter="url(#f3d)">{hull()}</g>{flaps()}'
            f'<g id="oarB"><g id="oarBi">{oar_svg("B")}</g></g><g id="oarG"><g id="oarGi">{oar_svg("G")}</g></g></g>')
    fish = "".join(f'<g transform="translate({x},1640) scale(1.25)"><g id="fi{i}" opacity="0"><g id="fi{i}r">{stitched(c)}</g></g></g>' for i, (c, x) in enumerate(FISH))
    toys = "".join(f'<g transform="translate({x},{y}) scale(1.3) rotate({r})"><g id="toy{i}">{stitched(FISH[i][0])}</g></g>' for i, (x, y, r) in enumerate(((330, 1712, -8), (640, 1744, 6), (872, 1712, -5))))
    spl = "".join(P18.splash(f"spl{i}", x, 1612, s).replace("#c9f2ff\" opacity=\".85","#eafbff\" opacity=\"1") for i, (x, s) in enumerate(((FISH[0][1], .6), (FISH[1][1], .6), (FISH[2][1], .6), (262, .7), (610, .7), (430, 1.5))))
    pet = "".join(f'<g transform="translate({x},{y})"><g class="petal" opacity="0"><g transform="scale(.62)">{P18.petal(f"pt{i}").replace(chr(34)+"pt"+str(i)+chr(34), chr(34)+"ptx"+str(i)+chr(34))}</g></g></g>' for i, (x, y) in enumerate(((170, 700), (340, 660), (470, 720), (640, 670), (940, 700), (1040, 660), (270, 760), (990, 780))))
    speed_l = "".join(f'<path class="speed" d="M{x},{y} h{w}" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0"/>' for x, y, w in ((300, 1172, 220), (500, 1216, 180), (200, 1668, 260), (520, 1706, 220)))
    cl = cloud("cl0", 300, 500, .6) + cloud("cl1", 820, 720, .5) + cloud("cl2", 120, 800, .42)
    sky = f'<rect y="-60" width="1080" height="1300" fill="url(#gSkyP)"/>{P18.sun(232, 900)}<g id="clouds">{cl}</g>'
    hills = ''.join(f'<ellipse cx="{x}" cy="1080" rx="{r}" ry="{h}" fill="url(#{g})"/>' for x, r, h, g in ((200, 330, 130, "gHillP2"), (700, 380, 160, "gHillP2"), (1200, 330, 130, "gHillP2"), (450, 300, 90, "gHillP1"), (1000, 320, 100, "gHillP1")))
    river = (f'<g id="river">{sky}<g id="hills"><g filter="url(#fblurH)">{two(hills)}<g transform="translate({2*TW},0)">{hills}</g></g></g>'
             f'<g id="bank">{two(bank_tile())}<g transform="translate({2*TW},0)">{bank_tile()}</g></g>'
             f'<rect x="-40" y="1122" width="1160" height="800" fill="url(#gWater)"/><path d="M-40,1124 H1120" stroke="#e8fbff" stroke-width="7" opacity=".8"/>'
             f'<g id="watB" opacity=".75">{two(dashes(1150, 1560, 22, "#eafcff", 1))}<g transform="translate({2*TW},0)">{dashes(1150, 1560, 22, "#eafcff", 1)}</g></g></g>')
    edge = lambda: "".join(f'q35,-16 70,0 ' for _ in range(60))
    front = (f'<g id="front"><g id="watF"><path d="M0,{WF} {edge()} V1960 H0Z" fill="url(#gWatF)"/><path d="M0,{WF} {edge()}" stroke="#eafcff" stroke-width="8" fill="none" opacity=".9"/>'
             f'<g opacity=".7">{two(dashes(1610, 1900, 16, "#d6f7ff", 5, 7))}<g transform="translate({2*TW},0)">{dashes(1610, 1900, 16, "#d6f7ff", 5, 7)}</g></g>'
             + "".join(P18.lily(x + k * TW, y, s, fl, 40 + 10 * k + j) for k in range(3) for j, (x, y, s, fl) in enumerate(((130, 1800, 1.0, True), (860, 1850, .9, False), (1210, 1760, .8, True)))) +
             f'</g><g id="flyB0" transform="{tfr(*FLOAT_P, 180, .8)}">{bucket()}</g></g>')
    roomg = f'<g id="room">{walls}{cupboard}</g>'
    sh = f'<g id="sheet" opacity="0">{sheet()}{toys}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-5%" y="-10%" width="110%" height="120%"><feGaussianBlur stdDeviation="4"/></filter></defs>
{roomg}{river}{speed_l}
{boat}
{sh}
{front}
<g transform="translate(0,1726)"><g id="duck" opacity="0"><g id="ducki"><g transform="scale(1.25)">{duck()}</g></g></g></g>
<g clip-path="url(#clipF)">{fish}</g>{spl}{spray(0, 330)}{spray(1, 700)}{spray(2, 1010)}
{pet}
{sparkle("sp0", HAT_P[0], HAT_P[1]-30, 1.0)}{sparkle("sp1", 420, 1010, 1.1)}{sparkle("sp2", 200, 1120, 1.0)}{sparkle("sp3", 330, 960, 1.1)}{sparkle("sp4", 640, 930, 1.1)}{sparkle("sp5", 960, 1080, 1.1)}{sparkle("sp6", 250, 1660, 1.1)}{sparkle("sp7", 760, 1690, 1.1)}
<g id="flyB" opacity="0" transform="{tfr(*FLOAT_P, 180, .8)}">{bucket()}</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cdeaf9}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#stage,#cam,#world,#ovl{position:absolute;inset:0}
.word{position:absolute;left:40px;width:1000px;top:400px;text-align:center;line-height:1.1;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,250,240,.93);border-radius:48px;padding:8px 40px 14px;box-shadow:0 8px 0 rgba(20,20,60,.14)}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.16)}
.word .en{font-size:74px;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill;margin-top:2px}
.lyr .hi{font-size:96px}.lyr .en{font-size:52px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#recap{position:absolute;top:404px;left:60px;width:960px;display:flex;justify-content:space-between}
.pill{width:308px;background:rgba(255,250,240,.96);border-radius:40px;text-align:center;padding:12px 8px 14px;box-shadow:0 8px 0 rgba(20,20,60,.16);white-space:nowrap}
.pill .phi{font-size:64px;font-weight:800;line-height:1.2}.pill .pen{font-size:56px;font-weight:800;color:#1565c0;line-height:1.05}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 860 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam">{svg}</div><div id="ovl">{overlays()}</div></div>
</div>
<script>
{fit}
const tl = gsap.timeline({{paused:true}});
{chr(10).join(J)}
tl.set({{}},{{}},{DUR});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''
h = html(); open(f"{PROJ}/index.html", "w").write(h); print("ok", len(J), len(h), "DUR", DUR, "hat", HAT_P)
