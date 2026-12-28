"""Golu & Dost Ep 57 — गोलू की कविता #16: बारिश, जाओ ना! | Rain Rain Go Away (traditional PD rhyme, our own Hindi verse + melody).
Set: Golu's courtyard आँगन (Ep46/50/55) on a grey winter-shower morning, seen from under a NEW wooden VERANDA canopy (छज्जा) across
the top of the frame — the cast stay dry; rain falls behind them in the open courtyard. NEW silent prop-character बादल भैया (sleepy grey
cloud). Rain stops -> FOG rolls in (thick behind the cast, light low bands in front) -> Golu fans with his ears (gag) -> Bunny asks
"मेरी बारी?", waits, sings "कोहरा-कोहरा, जाओ ना!" -> sun clears the fog, one puff stays on Mithu = hat #50 -> rainbow -> recap -> ball -> loop.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-sweat" opacity="0"', 'id="g-cap" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
assert 'id="g-worry" opacity="0"' in GOLU and '<g id="g-brow">' in GOLU
GOLU = GOLU.replace('id="g-worry" opacity="0"', 'id="g-worry" opacity="1"').replace('<g id="g-brow">', '<g id="g-brow" opacity="0">')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
# rain drop that lands on the pom-pom of Golu's cap (never near his eyes — on the trunk it read as a tear)
POM = '<circle cx="0" cy="-624" r="34" fill="url(#gPom)"/>'
assert POM in GOLU
DROPG = ('<g id="g-drop"><g transform="translate(10,-660) scale(1.7) translate(-10,660)"><path d="M10,-700 q-22,32 0,44 q22,-12 0,-44Z" fill="#9fdcff" stroke="#3f8fd8" stroke-width="5"/>'
         '<ellipse cx="4" cy="-672" rx="5" ry="8" fill="#fff"/>'
         '<g id="g-splash" opacity="0"><path d="M-40,-660 l-18,-14 M40,-660 l18,-14 M-24,-672 l-8,-20 M24,-672 l8,-20" stroke="#7fc4f0" stroke-width="6" stroke-linecap="round"/></g></g></g>')
GOLU = GOLU.replace(POM, POM + DROPG, 1)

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
    rg("gCrown", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "25%", "85%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffd27a"), (1, "#ffb347")], "40%", "38%", "65%"),
    rg("gGlowS", [(0, "#fff3c4"), (.45, "#fff3c488"), (1, "#fff3c400")], "50%", "50%", "50%"),
    rg("gHillA", [(0, "#d6cdea"), (1, "#b3a7d6")], "40%", "20%", "80%"),
    rg("gTree", [(0, "#a8dc8a"), (.6, "#6dbb5e"), (1, "#3f8f45")], "40%", "30%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gRCloud", [(0, "#ffffff"), (.55, "#e6ebf5"), (1, "#bcc6da")], "40%", "30%", "80%"),
    rg("gFogP", [(0, "#ffffff"), (.6, "#f4f7fc"), (1, "#dde5f2")], "40%", "30%", "80%"),
    rg("gFog", [(0, "#ffffff"), (.6, "#ffffffcc"), (1, "#ffffff00")], "50%", "50%", "50%"),
    lg("gSkyD", [(0, "#8fc8f2"), (.55, "#cfe6f8"), (1, "#fff1d8")]),
    lg("gSkyR", [(0, "#7a87a8"), (.6, "#9aa6c0"), (1, "#c3c9d9")]),
    lg("gWallC", [(0, "#fff3de"), (1, "#f4d7ae")]),
    lg("gEave", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gFloor", [(0, "#f6dcb4"), (1, "#e0b483")]),
    lg("gDoor", [(0, "#5aa6e8"), (1, "#2f6fb8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gWinC", [(0, "#cfe9ff"), (1, "#9fcff3")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
    lg("gCanU", [(0, "#a8693a"), (1, "#c98a4e")]),
    lg("gTileC", [(0, "#c7563f"), (1, "#e2735a")]),
])

