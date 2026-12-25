"""Golu & Dost Ep 54 — गोलू की पहेली #11: गरम या ठंडा? | Hot or Cold? (look-and-guess riddle)
Set: Golu's KITCHEN (Ep43) on CHRISTMAS EVENING (night window, moon, stars, string-lights, warm lamp glow).
One RIDDLE SPOT on the table under Golu's trunk tip: milk (steam) -> ice cream (frost + sinking mist) -> roti (Bunny's turn, steam)
-> water with ice (viewer). Clue rule: steam rises = hot, sparkles + mist falling = cold. Mithu's hat #47 = woolly tea-cosy.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/golu_pipeline")
import props22 as P
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast (same edits as Ep43: rest-mouth wrapper, scarf tail + yellow bow-knot)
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
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

# ---- NEW: Mithu's hat #47 = knitted woolly TEA-COSY (dome, knit stripes, stitched band, pom-pom)
def cosy_svg(s=1.0):
    rows = "".join(f'<path d="M{-40+i*3},{-12-i*13} Q0,{-20-i*13} {40-i*3},{-12-i*13}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                   for i, c in enumerate(["#fff3e0", "#ffd54f", "#fff3e0", "#ffd54f"]))
    knit = "".join(f'<path d="M{x},-6 l4,-7 l4,7" stroke="#b71c1c" stroke-width="2.5" fill="none" opacity=".55"/>' for x in range(-40, 40, 9))
    return (f'<g transform="scale({s})"><path d="M-48,0 C-52,-58 -30,-76 0,-76 C30,-76 52,-58 48,0 Z" fill="url(#gCosy)"/>{rows}'
            '<rect x="-50" y="-10" width="100" height="16" rx="7" fill="#fff3e0"/>' + knit +
            '<circle cx="0" cy="-80" r="13" fill="url(#gPomC)"/><circle cx="-4" cy="-84" r="4" fill="#fff" opacity=".8"/>'
            '<ellipse cx="-22" cy="-48" rx="9" ry="16" fill="#fff" opacity=".28" transform="rotate(20 -22 -48)"/></g>')
MITHU = open(f"{HERE}/mithu_src.txt").read()
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-236) rotate(-6)">{cosy_svg(1.15)}</g></g>'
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
    rg("gMoon", [(0, "#fffdf0"), (.6, "#fff3b8"), (1, "#ffe07a")], "40%", "35%", "70%"),
    rg("gLamp", [(0, "#fff1c8"), (.5, "#ffe2a055"), (1, "#ffe2a000")], "50%", "50%", "50%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gStool", [(0, "#ff9fc4"), (.6, "#ff6fa5"), (1, "#d8437c")], "40%", "30%", "75%"),
    rg("gOven", [(0, "#ffb0a2"), (.55, "#ff6f5c"), (1, "#d8432f")], "35%", "25%", "85%"),
    rg("gCosy", [(0, "#ff8a80"), (.55, "#e53935"), (1, "#b71c1c")], "36%", "28%", "80%"),
    rg("gPomC", [(0, "#ffffff"), (.6, "#fff3e0"), (1, "#f0d8b8")], "38%", "30%", "75%"),
    rg("gCup", [(0, "#ffffff"), (.6, "#f3f6ff"), (1, "#c9d3ea")], "35%", "28%", "85%"),
    rg("gMilk", [(0, "#fffdf6"), (1, "#f3ead6")], "45%", "35%", "70%"),
    rg("gScoopP", [(0, "#ffd6e7"), (.6, "#ff9cc2"), (1, "#e86a9c")], "38%", "30%", "75%"),
    rg("gScoopV", [(0, "#fffdf2"), (.6, "#fff2c8"), (1, "#f1d690")], "38%", "30%", "75%"),
    rg("gBowl", [(0, "#b3e5fc"), (.6, "#4fc3f7"), (1, "#0288d1")], "36%", "28%", "85%"),
    rg("gRoti", [(0, "#ffe8b0"), (.6, "#f5c66e"), (1, "#d99a3e")], "40%", "35%", "75%"),
    rg("gPlate", [(0, "#ffffff"), (.5, "#e3e8f0"), (1, "#9aa6b8")], "40%", "30%", "85%"),
    lg("gGlass", [(0, "#e8f7ffcc"), (1, "#bfe6fbcc")], 1, 0),
    lg("gWater", [(0, "#8fd3ff"), (1, "#3aa3e8")]),
    rg("gIce", [(0, "#ffffff"), (.6, "#e6f7ff"), (1, "#b3e0f7")], "35%", "30%", "80%"),
    lg("gWall", [(0, "#fff1dc"), (.7, "#ffe9cc"), (1, "#ffdcae")]),
    lg("gNight", [(0, "#1f2f7a"), (.6, "#4058b8"), (1, "#7a8fd8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gTable", [(0, "#e8b27a"), (1, "#b9773f")]),
    lg("gCounter", [(0, "#4fc0b4"), (1, "#2fb5a8")]),
    rg("gJar", [(0, "#ffffff"), (.5, "#d8f1ff"), (1, "#9fcde8")], "35%", "30%", "75%"),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fsteam" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="0" stdDeviation="2.2" flood-color="#5b6aa8" flood-opacity=".85"/></filter>'
    '<filter id="fsoft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>',
])

# ---- layout (scene coords; world zoom 1.32: screen = 1.32*(scene - (150,600)))
GX, GY, GS = 540, 1830, .78
BUN = (244, 1804); BS = .56
MI = (250, 1280); MS = .7
SPOT = (706, 1722)                              # riddle spot on the table (table top 1724)
COSY = (346, 1268)                              # tea-cosy resting on the sill
HAT_W = (MI[0] + 14 * MS, MI[1] - 236 * MS)
def SC(x, y): return (1.32 * (x - 150), 1.32 * (y - 600))

WORDS = [
    ("wQ", "गरम या ठंडा?", "Hot or cold?", "#6a1fc2", "#1565c0"),
    ("wLook", "छूना नहीं, देखो!", "Don't touch — look!", "#c62828", "#1565c0"),
    ("wSteam", "भाप", "Steam", "#e65100", "#1565c0"),
    ("wYou1", "तुम बताओ!", "You tell!", "#c2185b", "#1565c0"),
    ("wHot1", "गरम!", "Hot!", "#e53935", "#e65100"),
    ("wIce", "आइसक्रीम", "Ice cream", "#c2185b", "#1565c0"),
    ("wYou2", "तुम बताओ!", "You tell!", "#c2185b", "#1565c0"),
    ("wCold1", "ठंडी!", "Cold!", "#0277bd", "#1565c0"),
    ("wBrr", "ब्ररर!", "Brrr!", "#3949ab", "#1565c0"),
    ("wHat", "मेरी टोपी!", "Warm hat!", "#2e7d32", "#c62828"),
    ("wTurn", "मेरी बारी?", "My turn?", "#00838f", "#1565c0"),
    ("wFirst", "पहले देखो!", "Look first!", "#6a1fc2", "#1565c0"),
    ("wSo", "भाप है — तो गरम!", "Steam — so it's hot!", "#e65100", "#1565c0"),
    ("wWell", "शाबाश, बनी!", "Well done, Bunny!", "#2e7d32", "#e53935"),
    ("wIce2", "बर्फ़", "Ice", "#0277bd", "#1565c0"),
    ("wYou3", "तुम बताओ!", "You tell!", "#c2185b", "#1565c0"),
    ("wCold2", "ठंडा!", "Cold!", "#0277bd", "#1565c0"),
    ("wRule", "छूना नहीं — बड़ों से पूछो!", "Don't touch — ask a grown-up!", "#c62828", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#d81b60"),
]
STEAM_ICON = ('<svg width="64" height="70" viewBox="-32 -66 64 70" style="vertical-align:-10px;margin-right:10px">'
              + "".join(f'<path d="M{x},0 q-10,-14 0,-28 q10,-14 0,-28" stroke="#ff7043" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (-16, 0, 16)) + '</svg>')
SNOW_ICON = ('<svg width="64" height="64" viewBox="-32 -32 64 64" style="vertical-align:-10px;margin-right:10px">'
             + "".join(f'<path d="M0,0 L0,-28 M0,-16 l-8,-8 M0,-16 l8,-8" stroke="#29b6f6" stroke-width="6" stroke-linecap="round" fill="none" transform="rotate({a})"/>' for a in range(0, 360, 60)) + '</svg>')
def overlays():
    w = '<div class="badge">गोलू की पहेली #11 · Golu\'s Riddles</div>'
    for i, hi, en, hc, ec in WORDS:
        ic = SNOW_ICON if i in ("wIce", "wIce2", "wCold1", "wCold2") else (STEAM_ICON if i in ("wSteam", "wHot1") else "")
        w += f'<div class="word" id="{i}"><div class="pill"><div class="hi" style="color:{hc}">{ic}{hi}</div><div class="en" style="color:{ec}">{en}</div></div></div>'
    w += ('<div class="recap" id="wRec">'
          f'<div class="rp" id="rp0"><div class="ph" style="color:#e53935">{STEAM_ICON}भाप — गरम</div><div class="pe">Steam — Hot</div></div>'
          f'<div class="rp" id="rp1"><div class="ph" style="color:#0277bd">{SNOW_ICON}बर्फ़ — ठंडा</div><div class="pe">Ice — Cold</div></div></div>')
    return w

J = []
def tl(s): J.append(s)
def word_in(i, t):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1): word_in(i, t0); word_out(i, t1 - .18)
def pulse(i, t): tl(f'tl.fromTo("#{i} .pill",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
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
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def garm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#g-armL", "-138 -170") if side == "L" else ("#g-armR", "138 -170")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_nod(t): tl(f'tl.fromTo("#g-head",{{y:0}},{{y:14,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def ear_flap(t, a=16):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:{-a},duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:{a},duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t+.07)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, mid=None):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 120)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle(t, x, y):
    tl(f'tl.set("#spk",{{attr:{{transform:"translate({x},{y})"}}}},{f(t)}); tl.fromTo("#spk",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(t)});')
def shiver(sel, t, d=.9, a=5, n=None):
    n = n or int(d / .06)
    tl(f'tl.fromTo("{sel}",{{x:{-a}}},{{x:{a},duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("{sel}",{{x:0,duration:.08}},{f(t+n*.06)});')

# ---- riddle items (local origin = bottom centre on the table)
def wisps(prefix, n=3, col="#ffffff", base=-70, w=12):
    return "".join(f'<path id="{prefix}{k}" d="M{x},{base} q-12,-16 0,-32 q12,-16 0,-32" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="0" filter="url(#fsteam)"/>'
                   for k, x in enumerate([-24, 0, 24][:n]))
def mist(prefix, y0=-40, n=3):
    return "".join(f'<ellipse id="{prefix}{k}" cx="{x}" cy="{y0}" rx="{rx*1.7:.0f}" ry="15" fill="#d9f1ff" opacity="0" filter="url(#fsoft)"/>' for k, (x, rx) in enumerate([(-30, 22), (0, 28), (32, 20)][:n]))
def frost(prefix, pts):
    return "".join(f'<path id="{prefix}{k}" d="M0,-10 L3,-3 L10,0 L3,3 L0,10 L-3,3 L-10,0 L-3,-3Z" fill="#ffffff" transform="translate({x},{y}) scale({s*2:.2f})" opacity="0" filter="url(#fsteam)"/>' for k, (x, y, s) in enumerate(pts))
def milk_svg():
    return ('<g filter="url(#f3d)"><path d="M-46,-86 L-40,-8 Q0,6 40,-8 L46,-86Z" fill="url(#gCup)"/>'
            '<path d="M44,-70 C82,-74 84,-26 40,-28" stroke="#dfe6f6" stroke-width="13" fill="none" stroke-linecap="round"/>'
            '<path d="M-44,-60 L44,-60 L43,-46 L-43,-46Z" fill="#4fa3ff"/></g>'
            '<ellipse cx="0" cy="-86" rx="46" ry="11" fill="#dfe6f6"/><ellipse cx="0" cy="-86" rx="40" ry="8" fill="url(#gMilk)"/>'
            '<ellipse cx="-24" cy="-36" rx="7" ry="18" fill="#fff" opacity=".6"/>' + wisps("st0", base=-98))
def icecream_svg():
    return ('<g filter="url(#f3d)"><path d="M-50,-58 Q0,-48 50,-58 L38,-6 Q0,4 -38,-6Z" fill="url(#gBowl)"/>'
            '<circle cx="-18" cy="-80" r="30" fill="url(#gScoopP)"/><circle cx="20" cy="-78" r="28" fill="url(#gScoopV)"/><circle cx="0" cy="-106" r="24" fill="url(#gScoopP)"/></g>'
            '<path d="M-50,-58 Q0,-48 50,-58" stroke="#e1f5fe" stroke-width="6" fill="none"/>'
            '<rect x="30" y="-132" width="10" height="56" rx="5" fill="#cfd8dc" transform="rotate(24 35 -104)"/>'
            '<circle cx="-8" cy="-116" r="5" fill="#d32f2f"/><ellipse cx="-28" cy="-92" rx="8" ry="5" fill="#fff" opacity=".7"/>'
            + frost("fz1", [(-44, -100, 1.0), (40, -120, .8), (52, -70, .7), (-56, -40, .6), (6, -140, .7)]) + mist("cm1", -10))
def roti_svg():
    spots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.55:.1f}" fill="#b86f24" opacity=".55"/>' for x, y, r in [(-30, -22, 6), (8, -30, 5), (30, -18, 7), (-6, -14, 4), (18, -38, 3)])
    return ('<g filter="url(#f3d)"><ellipse cx="0" cy="-8" rx="70" ry="16" fill="url(#gPlate)"/></g><ellipse cx="0" cy="-12" rx="58" ry="10" fill="#eef2f8"/>'
            '<g filter="url(#f3d)"><path d="M-56,-14 Q-58,-44 0,-50 Q58,-44 56,-14 Q0,-2 -56,-14Z" fill="url(#gRoti)"/></g>'
            f'{spots}<path d="M-40,-36 Q0,-46 40,-36" stroke="#fff3cf" stroke-width="5" fill="none" opacity=".7" stroke-linecap="round"/>' + wisps("st2", base=-56))
def water_svg():
    cubes = "".join(f'<g transform="translate({x},{y}) rotate({r})"><rect x="-13" y="-13" width="26" height="26" rx="6" fill="url(#gIce)" opacity=".95"/><path d="M-8,-8 l8,-2" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>' for x, y, r in [(-14, -92, 12), (14, -98, -14), (2, -72, 30)])
    drips = "".join(f'<path d="M{x},{y} q-5,8 0,12 q5,-4 0,-12Z" fill="#b3e5fc"/>' for x, y in [(-34, -70), (30, -50), (-24, -30), (36, -96)])
    return ('<path d="M-40,-126 L-34,-6 Q0,2 34,-6 L40,-126Z" fill="url(#gGlass)" stroke="#e3f6ff" stroke-width="4"/>'
            '<path d="M-38,-100 L-34,-8 Q0,0 34,-8 L38,-100 Q0,-92 -38,-100Z" fill="url(#gWater)" opacity=".85"/>'
            f'{cubes}<ellipse cx="0" cy="-126" rx="40" ry="8" fill="none" stroke="#e3f6ff" stroke-width="4"/>'
            '<path d="M-28,-112 L-24,-20" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
            f'{drips}' + frost("fz3", [(-48, -110, .9), (46, -120, .8), (52, -60, .65), (-52, -54, .6)]) + mist("cm3", -6))
ITEMS = [milk_svg, icecream_svg, roti_svg, water_svg]
ITS = [1.0, 1.0, .85, .82]

def items():
    out = f'<g transform="translate({SPOT[0]},{SPOT[1]})"><ellipse cx="0" cy="2" rx="62" ry="8" fill="#7a4a24" opacity=".25"/>'
    out += ('<g id="ring" opacity="0"><ellipse cx="0" cy="-64" rx="96" ry="96" fill="none" stroke="#ffffff" stroke-width="8" stroke-dasharray="18 12"/></g>')
    for k, fn in enumerate(ITEMS):
        s0 = 1 if k == 0 else 0
        dx = 18 if k == 2 else 0
        out += f'<g transform="translate({dx},0)"><g id="it{k}" transform="scale({s0})"><g transform="scale({ITS[k]})">{fn()}</g></g></g>'
    return out + '</g>'

def pop_in(k, t):
    tl(f'tl.fromTo("#it{k}",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.35,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def pop_out(k, t):
    tl(f'tl.fromTo("#it{k}",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(0)"}},duration:.18,ease:"power2.in",immediateRender:false}},{f(t)});')
def ring(t0, t1):
    tl(f'tl.fromTo("#ring",{{opacity:0}},{{opacity:1,duration:.2,immediateRender:false}},{f(t0)}); tl.to("#ring",{{opacity:0,duration:.2}},{f(t1)});')
    tl(f'tl.fromTo("#ring",{{rotation:0}},{{rotation:40,svgOrigin:"0 -64",duration:{t1-t0:.2f},ease:"none",immediateRender:false}},{f(t0)});')

def cycle(sel, t0, t1, P, phase, dy, op=.85, sx=1.0):
    """looping rise/sink: y 0->dy, opacity 0->op->0, period P, from t0 to t1 (partial first cycle, never negative positions)"""
    s = t0 + phase - P
    while s < t1:
        a, m, b = s, s + P / 2, s + P
        if b <= t0: s += P; continue
        if a >= t0:
            tl(f'tl.fromTo("{sel}",{{y:0,opacity:0,scaleX:1}},{{y:{dy/2:.1f},opacity:{op},scaleX:{sx},duration:{P/2:.3f},ease:"sine.out",immediateRender:false}},{f(a)});')
        elif m > t0:
            u = (t0 - a) / (P / 2)
            tl(f'tl.fromTo("{sel}",{{y:{dy/2*u:.1f},opacity:{op*u:.2f}}},{{y:{dy/2:.1f},opacity:{op},duration:{m-t0:.3f},ease:"none",immediateRender:false}},{f(t0)});')
            if t0 == 0: tl(f'gsap.set("{sel}",{{y:{dy/2*u:.1f},opacity:{op*u:.2f}}});')
        if m >= t0:
            tl(f'tl.fromTo("{sel}",{{y:{dy/2:.1f},opacity:{op}}},{{y:{dy:.1f},opacity:0,scaleX:1,duration:{P/2:.3f},ease:"sine.in",immediateRender:false}},{f(m)});')
        else:
            u = (t0 - m) / (P / 2)
            tl(f'tl.fromTo("{sel}",{{y:{dy/2 + dy/2*u:.1f},opacity:{op*(1-u):.2f}}},{{y:{dy:.1f},opacity:0,duration:{b-t0:.3f},ease:"none",immediateRender:false}},{f(t0)});')
            if t0 == 0: tl(f'gsap.set("{sel}",{{y:{dy/2 + dy/2*u:.1f},opacity:{op*(1-u):.2f}}});')
        s += P
def steam(prefix, t0, t1):
    for k in range(3): cycle(f"#{prefix}{k}", t0, t1, 1.5, k * .5, -60, .9, 1.2)
def coldmist(prefix, t0, t1):
    for k in range(3): cycle(f"#{prefix}{k}", t0, t1, 1.8, k * .6, 40, .9, 1.4)
def twinkle(prefix, n, t0, t1):
    for k in range(n):
        tt = t0 + k * .17
        reps = max(1, int((t1 - tt) / .5) - 1)
        tl(f'tl.fromTo("#{prefix}{k}",{{opacity:0}},{{opacity:1,duration:.25,yoyo:true,repeat:{reps},ease:"sine.inOut",immediateRender:false}},{f(tt)});')

def build():
    C = CUE
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set("#spk",{opacity:0}); gsap.set(".rp",{opacity:0,scale:.3});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-20}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#gwrap .pup",{x:8,y:11}); gsap.set(".mpup",{x:4,y:4}); gsap.set(".bpup",{x:10,y:6});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.97,scaleX:1.012,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0);')
    for k in range(5): tl(f'tl.fromTo("#star{k}",{{opacity:1}},{{opacity:.35,duration:{.7+k*.13:.2f},yoyo:true,repeat:{int(DUR/(.7+k*.13))},ease:"sine.inOut",immediateRender:false}},{k*.2:.2f});')
    tl(f'tl.to("#lampglow",{{opacity:.6,duration:2,yoyo:true,repeat:{int(DUR/2)-1},ease:"sine.inOut"}},0);')
    for t in [4.8 + k * 3.4 for k in range(int(DUR / 3.4))]:
        if t < DUR - 1.5: ear_flap(t, 10)

    # item windows (in -> out)
    W = {0: [(0, T["sw1"] + .2), (T["milk"], DUR)], 1: [(T["sw1"], T["sw2"] + .2)], 2: [(T["sw2"], T["sw3"] + .2)], 3: [(T["sw3"], T["rec"] + .2)]}
    for a, b in W[0]: steam("st0", a, b)
    for a, b in W[2]: steam("st2", a, b)
    for a, b in W[1]: coldmist("cm1", a, b); twinkle("fz1", 5, a, b)
    for a, b in W[3]: coldmist("cm3", a, b); twinkle("fz3", 4, a, b)

    # ===== HOOK: frame 1 = Golu leans in to LOOK, trunk tip a hand-width above the steam; the steam tickles -> trunk curls
    tl('gsap.set("#wQ",{opacity:1,scale:1});')
    tl('gsap.set("#lean",{rotation:3,svgOrigin:"0 0"});')
    tk = T["tickle"]
    trunk(-60, tk, .16, "back.out(3)"); ear_flap(tk + .02, 18)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-60}},{{rotation:-52,svgOrigin:"0 -352",duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(tk+.2)});')
    tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(tk+.1)});')
    look(0, tk + .1, -8); happy(C["g1"] + .7, END("g1") + .3); g_hop(END("g1") - .35, 16)
    blook(12, tk + .2, 4); mlook(5, tk + .2, 6); b_hop(tk + .15, 20)
    trunk(-44, END("g1"), .3, "power2.inOut")
    word_out("wQ", C["g2"] - .05)
    # g2 "छूना नहीं! पहले देखो!" — trunk wags no, then big eyes at the cup
    g = C["g2"]; card("wLook", g, END("g2") + .3)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-44}},{{rotation:-62,svgOrigin:"0 -352",duration:.16,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(g+.05)});')
    trunk(-44, g + .7, .2); look(8, g + .75, 11); ears(g + .7, 8, .2); ears(END("g2"), 0, .3)
    # ===== ROUND 1 — milk (steam)
    g = C["g3"]; trunk(-20, g + .1, .3, "power2.out"); look(8, g, 11); card("wSteam", g + .4, END("m0") + .2)
    mtalk("m0"); mlook(5, C["m0"], 5)
    trunk(-44, C["g3b"], .25, "power2.inOut"); look(0, C["g3b"], 2)
    p = T["p1"]; card("wYou1", p, C["k2"] + .05); ring(p, C["k2"])
    card("wHot1", C["k2"], END("k2e") + .3); sparkle(C["k2"], *SPOT_UP)
    happy(C["k2"], END("k2e")); pulse("wHot1", C["k2e"])
    tl(f'tl.fromTo("#m-wing",{{rotation:0}},{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(C["k2"])});')
    # swap -> ice cream
    s = T["sw1"]; pop_out(0, s); pop_in(1, s + .15); look(6, s + .2, 11); card("wIce", s + .15, END("g4") - .2)
    g = C["g4"]; ears(g + .2, 10, .2); ears(END("g4"), 0, .3)
    p = T["p2"]; card("wYou2", p, C["k3"] + .05); ring(p, C["k3"]); look(0, p, 0)
    card("wCold1", C["k3"], END("k3e") + .25); sparkle(C["k3"], *SPOT_UP)
    # g5 shiver "ब्ररर!" — Golu shivers, Mithu shivers too
    g = C["g5"]; card("wBrr", g, END("g5") + .1); shiver("#rgolu", g, D["g5"] * .8, 5); ear_flap(g, 12); ear_flap(g + .4, 12)
    garm("L", -30, g, .2); garm("R", 30, g + .05, .2); garm("L", 0, END("g5"), .3, "power2.inOut"); garm("R", 0, END("g5") + .05, .3, "power2.inOut")
    shiver("#mlean", g + .25, .7, 4); mlook(5, g, 2)
    # tea-cosy hat: Mithu hops, the cosy flies on a low LEFT arc onto his crown
    h = T["hat"]
    tl(f'tl.fromTo("#mlean",{{y:0}},{{y:-30,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(h)});')
    tl(f'tl.set("#cosyS",{{opacity:0}},{f(h)});')
    fly("#cosyF", h, COSY, HAT_W, 0, -6, 1.0, 1.15 * MS, .42, mid=(380, 1050))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(h+.42)});'); sparkle(h + .42, *HAT_W)
    card("wHat", C["m2e"], END("m2e") + .2); mtalk("m2e"); look(-13, h + .2, -12); blook(-8, h + .2, -6)
    happy(C["m2e"], END("m2e") + .2)
    # ===== ROUND 3 — Bunny's turn (roti)
    s = T["sw2"]; pop_out(1, s); pop_in(2, s + .15); look(6, s + .2, 11); blook(12, s + .2, 6)
    r = T["reach"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(r-.45+j*.2)});')
    tl(f'tl.to("#rbunny",{{rotation:14,svgOrigin:"0 0",duration:.25,ease:"power2.out"}},{f(r)}); tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.22,ease:"back.out(2)"}},{f(r+.45)});')
    barm("R", -70, r, .22); barm("R", -108, C["b1"], .22)
    tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(C["b1"]+.3)});')
    card("wTurn", C["b1"], END("b1") + .15); look(-12, C["b1"], -4)
    g = C["g6"]; g_nod(g + .1); g_nod(g + .5); barm("R", 0, g + .4, .25, "power2.inOut"); card("wFirst", g + .2, END("g6") + .2)
    lk = T["look"]; blook(12, lk, 8); tl(f'tl.to("#rbunny",{{rotation:5,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(lk)});')
    b = C["b2"]; card("wSo", b + .1, END("b2") - .05)
    tl(f'tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.25,ease:"power2.inOut"}},{f(b + D["b2"]*.6)});')
    barm("L", 0, b, .2); barm("R", 0, b, .2)
    g = C["g7"]; card("wWell", g, END("k7") + .2); bhappy(g, END("k7") + .2); b_hop(g + .15, 36); sparkle(g + .1, BUN[0] + 20, BUN[1] - 220)
    g_nod(g + .1); happy(g + .1, END("k7"))
    # ===== ROUND 4 — viewer (water with ice)
    s = T["sw3"]; pop_out(2, s); pop_in(3, s + .15); look(6, s + .2, 11); blook(12, s + .2, 6)
    g = C["g8"]; tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(g)}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(END("g8"))});')
    look(0, g, 0); card("wIce2", C["m4"] - .1, END("m4") + .15); mtalk("m4")
    p = T["p3"]; card("wYou3", p, C["k4"] + .05); ring(p, C["k4"]); look(0, p, 0)
    card("wCold2", C["k4"], END("k4e") + .25); sparkle(C["k4"], *SPOT_UP); bhappy(C["k4"], END("k4e")); b_hop(C["k4"] + .1, 24)
    # ===== RECAP — two pills, trunk/eyes show steam / ice
    rc = T["rec"]; pop_out(3, rc)
    tl(f'tl.fromTo("#rp0",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(C["r1"]+.4)});')
    tl(f'tl.fromTo("#rp1",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(C["r1b"])});')
    tl(f'tl.fromTo("#rp0",{{scale:1}},{{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(C["r2"])}); tl.fromTo("#rp1",{{scale:1}},{{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(C["r2"]+D["r2"]*.5)});')
    tl(f'tl.to("#wRec",{{opacity:0,duration:.2}},{f(END("r2")+.1)});')
    happy(C["r2"], END("r2")); g_hop(C["r1"] + .3, 14); g_hop(C["r1b"] + .1, 14)
    # milk returns = the hot example for the rule (and the loop)
    m = T["milk"]; pop_in(0, m)
    g = C["g9"]; card("wRule", g, END("k5") + .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-44}},{{rotation:-66,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(g+1.0)});')
    trunk(-44, g + 1.75, .2); look(-13, g + 2.1, -16); blook(-12, g + 2.1, -8); tl(f'tl.to("#lean",{{rotation:-4,svgOrigin:"0 0",duration:.3}},{f(g+2.1)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(END("k5"))});')
    g_nod(g + 2.3); g_nod(END("k5") - .3)
    # Mithu bows, the cosy flies back to the sill
    bk = T["back"]
    tl(f'tl.to("#mlean",{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bk-.1)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bk+.12)});')
    fly("#cosyF", bk + .12, HAT_W, COSY, -6, 0, 1.15 * MS, 1.0, .42, mid=(380, 1050))
    tl(f'tl.set("#cosyS",{{opacity:1}},{f(bk+.54)});')
    # ===== BYE + LOOP
    by = C["g10"]; word_in("wBye", by); word_out("wBye", DUR - .5)
    happy(by + .05, END("k6")); g_hop(by + .1, 20); g_hop(by + .55, 14)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(by+.9)});')
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    lp = T["loop"]
    trunk(-20, lp, .4, "power2.inOut"); look(8, lp, 11); blook(10, lp, 6); mlook(4, lp, 4)
    tl(f'tl.to("#lean",{{rotation:3,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(lp)});')
    word_in("wQ", DUR - .45)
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
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
SPOT_UP = (SPOT[0] + 70, SPOT[1] - 60)

def kitchen():
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{"#e3f1ee" if (x//60 + y//60) % 2 else "#cfe6e2"}"/>' for x in range(0, 1080, 60) for y in range(1290, 1400, 60))
    floor = "".join(f'<rect x="{x}" y="{y}" width="118" height="78" fill="{"#f6c9a0" if (x//120 + y//80) % 2 else "#e9a877"}"/>' for x in range(0, 1080, 120) for y in range(1500, 2160, 80))
    moon = ('<g><circle cx="282" cy="962" r="60" fill="#fff6c8" opacity=".25"/><circle cx="282" cy="962" r="40" fill="url(#gMoon)"/>'
            '<path d="M268,958 q6,-6 12,0 M290,958 q6,-6 12,0" stroke="#8a6a12" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M272,974 q12,9 24,0" stroke="#8a6a12" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<circle cx="262" cy="970" r="5" fill="#ffb3a0" opacity=".7"/><circle cx="306" cy="970" r="5" fill="#ffb3a0" opacity=".7"/></g>')
    stars = "".join(f'<path id="star{k}" d="M0,-12 L3,-3 L12,0 L3,3 L0,12 L-3,3 L-12,0 L-3,-3Z" fill="#fff8d0" transform="translate({x},{y}) scale({s})"/>'
                    for k, (x, y, s) in enumerate([(120, 940, 1.0), (180, 1020, .7), (330, 900, .8), (130, 1100, .6), (320, 1080, .9)]))
    win = ('<g transform="translate(0,40)"><rect x="56" y="866" width="320" height="372" rx="26" fill="url(#gWood)"/><rect x="74" y="884" width="284" height="336" rx="16" fill="url(#gNight)"/>'
           f'<g clip-path="url(#clipWin)">{stars}{moon}'
           '<g filter="url(#fblur)"><ellipse cx="130" cy="1200" rx="110" ry="36" fill="#3a4f9a"/><ellipse cx="300" cy="1206" rx="120" ry="36" fill="#5a4f9a"/></g>'
           '<g fill="#ffe7a0"><rect x="96" y="1160" width="8" height="10" rx="2"/><rect x="300" y="1168" width="8" height="10" rx="2"/></g></g>'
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
    pts = [(x, 560 + 70 * math.sin(math.pi * ((x % 360) / 360))) for x in range(0, 1081, 45)]
    wire = "M" + " L".join(f"{x},{y:.0f}" for x, y in pts); cols = ["#ffd23f", "#ff6fa5", "#4fb3ff", "#5fd66f"]
    bulbs = "".join(f'<g class="{"bulbA" if i%2 else "bulbB"}"><circle cx="{x}" cy="{y+18:.0f}" r="24" fill="{cols[i%4]}" opacity=".22"/><circle cx="{x}" cy="{y+16:.0f}" r="12" fill="{cols[i%4]}"/><circle cx="{x-4}" cy="{y+11:.0f}" r="4" fill="#fff" opacity=".8"/></g>' for i, (x, y) in enumerate(pts))
    lights = f'<path d="{wire}" stroke="#4a6a5a" stroke-width="5" fill="none"/>{bulbs}'
    lamp = '<g id="lampglow" opacity=".9" style="mix-blend-mode:screen"><ellipse cx="620" cy="1060" rx="420" ry="300" fill="url(#gLamp)"/></g>'
    dusk = '<rect width="1080" height="2160" fill="#3a3a8a" opacity=".07"/>'
    return (f'<rect width="1080" height="1520" fill="url(#gWall)"/><g opacity=".35">{dots}</g>{tiles}{win}{shelf}{jars}{counter}'
            f'<rect x="0" y="1500" width="1080" height="660" fill="#f6c9a0"/>{floor}'
            f'<rect x="0" y="1500" width="1080" height="14" fill="#b07a55" opacity=".5"/>{dusk}{lights}{lamp}')

def oven():
    knob = lambda y: f'<circle cx="1016" cy="{y}" r="15" fill="#fff6ee"/><rect x="1013" y="{y-12}" width="6" height="12" rx="3" fill="#d8432f"/>'
    cab = ('<g><rect x="790" y="1560" width="290" height="360" rx="14" fill="url(#gTable)"/><rect x="806" y="1590" width="124" height="300" rx="12" fill="#f2c08a"/><rect x="944" y="1590" width="124" height="300" rx="12" fill="#f2c08a"/>'
           '<circle cx="912" cy="1740" r="9" fill="#a8693a"/><circle cx="962" cy="1740" r="9" fill="#a8693a"/><rect x="784" y="1552" width="302" height="18" rx="8" fill="#c98a4e"/></g>')
    body = ('<g filter="url(#f3d)"><rect x="812" y="1360" width="246" height="196" rx="28" fill="url(#gOven)"/></g>'
            '<rect x="828" y="1388" width="164" height="150" rx="14" fill="#ffd2c8"/><rect x="842" y="1402" width="136" height="104" rx="10" fill="#4a2e4a" opacity=".85"/>'
            '<path d="M852,1414 l30,0 M852,1424 l18,0" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/><rect x="850" y="1514" width="120" height="12" rx="6" fill="#c9c9d6"/>'
            f'{knob(1410)}{knob(1460)}<ellipse cx="880" cy="1376" rx="46" ry="8" fill="#fff" opacity=".35"/>')
    return f'<g transform="translate(-40,0)">{cab}{body}</g>'

def table():
    return ('<g><rect x="330" y="1724" width="450" height="30" rx="12" fill="url(#gTable)"/><rect x="330" y="1750" width="450" height="12" rx="6" fill="#8f5528" opacity=".5"/>'
            '<rect x="356" y="1758" width="24" height="170" rx="10" fill="#a8693a"/><rect x="730" y="1758" width="24" height="170" rx="10" fill="#a8693a"/>'
            '<ellipse cx="555" cy="1724" rx="230" ry="8" fill="#ffe3bd" opacity=".5"/></g>')

def html():
    build()
    spk = ('<g id="spk" transform="translate(0,0)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({84*math.cos(a):.0f},{84*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    golu = f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>'
    stool = (f'<g><ellipse cx="{BUN[0]}" cy="{BUN[1]+62}" rx="90" ry="14" fill="#3a2e4a" opacity=".22"/><rect x="{BUN[0]-58}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/><rect x="{BUN[0]+40}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/>'
             f'<g filter="url(#f3d)"><ellipse cx="{BUN[0]}" cy="{BUN[1]+4}" rx="82" ry="22" fill="url(#gStool)"/></g></g>')
    bunny = f'<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    cosyS = f'<g id="cosyS" transform="{tfr(*COSY, 0, 1.0)}"><g filter="url(#f3d)">{cosy_svg(1.0)}</g></g>'
    cosyF = f'<g id="cosyF" opacity="0" transform="{tfr(*COSY, 0, 1.0)}">{cosy_svg(1.0)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipWin"><rect x="74" y="924" width="284" height="336" rx="16"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#e9a877"/>
<g id="shiftall" transform="translate(-198,-792) scale(1.32)">
{kitchen()}
{oven()}
{cosyS}
{mithu}
{golu}
{table()}
{items()}
{stool}
{bunny}
{cosyF}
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
.word .en{font-size:66px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.word .pill{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:10px 34px 16px}
.recap{position:absolute;left:150px;width:780px;top:330px;display:flex;flex-direction:column;align-items:center;gap:18px}
.rp{background:rgba(255,255,255,.95);border-radius:40px;padding:10px 30px 14px;width:640px;text-align:center;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.rp .ph{font-size:76px;font-weight:800;line-height:1.1;-webkit-text-stroke:10px #fff;paint-order:stroke fill}.rp .pe{font-size:50px;font-weight:800;color:#1565c0;line-height:1.05}
.badge{position:absolute;top:274px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
