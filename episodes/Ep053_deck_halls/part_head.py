"""Golu & Dost Ep 53 (based on Ep 51) — गोलू सीखो #3: गिनती 1 से 10 🎄 | Counting 1 to 10 (Christmas Eve tree).
NEW SET: Golu's LIVING ROOM on Christmas Eve evening — night window with moon + stars, marigold toran, peach walls, red rug,
tall wooden shelf (Mithu's perch, left), small potted pine (terracotta pot, red cloth) centre-right, ornament BOX on a low chowki
under Golu's trunk. Golu tosses ornaments 1-6 from the box with his trunk, Bunny asks "मेरी बारी? मैं लगाऊँ?", waits, then zips
7-8-9 on; the gold STAR (10) floats from Golu's trunk to the top and the fairy lights glow. Recap reuses the number takes.
Hook/loop: trunk in the box; gold tinsel springs out onto Mithu's head (hat #44) and bows back into the box at the end.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
OCC = {}
for k, v in T["CUES"]: OCC.setdefault(k, []).append(v)
CUE = {k: v[0] for k, v in OCC.items()}
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid, i=0: OCC[lid][i] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
BCOL = [("#ff7a90", "#ff3b5c", "#c4183a"), ("#7fb8ff", "#2f8cff", "#1659c2"), ("#c79bff", "#a05cff", "#6e2fd0"),
        ("#ffb877", "#ff8a1f", "#d0600a"), ("#ffa8d4", "#ff6fb5", "#d23d86"), ("#6fe8dc", "#14c8b8", "#0a8f84"),
        ("#ff9af0", "#e040c8", "#a01890"), ("#ff7a90", "#ff3b5c", "#c4183a"), ("#fff3a8", "#ffd23f", "#c77a12")]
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
    rg("gWallR", [(0, "#ffe3b8"), (.6, "#ffd09a"), (1, "#f0aa72")], "55%", "45%", "75%"),
    rg("gMoon", [(0, "#fffbe6"), (.6, "#ffe9a0"), (1, "#f5cf62")], "40%", "35%", "70%"),
    rg("gMoonH", [(0, "#ffe9a055"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gPine1", [(0, "#8ef0a2"), (.45, "#5ed37a"), (1, "#2fa956")], "38%", "25%", "85%"),
    rg("gPine2", [(0, "#6fe08a"), (.5, "#2fa956"), (1, "#167a3e")], "38%", "25%", "85%"),
    rg("gPot", [(0, "#f6a27a"), (.5, "#d9653b"), (1, "#a8442a")], "35%", "25%", "85%"),
    rg("gCloth", [(0, "#ff7a8a"), (.55, "#e8455a"), (1, "#b52a40")], "35%", "25%", "85%"),
    rg("gGold", [(0, "#fff7cc"), (.4, "#ffd23f"), (.8, "#f5a623"), (1, "#c77a12")], "35%", "28%", "80%"),
    rg("gGlowT", [(0, "#ffd27a88"), (.5, "#ffd27a33"), (1, "#ffd27a00")], "50%", "50%", "50%"),
    rg("gBox", [(0, "#ff8a9a"), (.5, "#e8455a"), (1, "#a82a3e")], "35%", "25%", "85%"),
    rg("gBoxIn", [(0, "#7a2236"), (1, "#4a1222")], "50%", "40%", "70%"),
    rg("gMari", [(0, "#ffd36b"), (.6, "#ff9f1c"), (1, "#e07a00")], "40%", "35%", "70%"),
    rg("gMari2", [(0, "#fff0a0"), (.6, "#ffc300"), (1, "#e09a00")], "40%", "35%", "70%"),
    rg("gLeafM", [(0, "#8fe07a"), (1, "#2f9a3a")], "40%", "30%", "80%"),
    rg("gHalo", [(0, "#fff3c4"), (.4, "#ffe08a88"), (1, "#ffe08a00")], "50%", "50%", "50%"),
] + [rg(f"gB{i}", [(0, a), (.55, b), (1, c)], "34%", "28%", "80%") for i, (a, b, c) in enumerate(BCOL)] + [
    lg("gNight", [(0, "#0b1a4a"), (.55, "#1c3f94"), (1, "#3a6fd0")]),
    lg("gFloor", [(0, "#d99060"), (1, "#b8743e")]),
    lg("gWood", [(0, "#e2a868"), (1, "#a8693a")]),
    lg("gWoodD", [(0, "#c98a4e"), (1, "#8a5a30")]),
    lg("gSkirt", [(0, "#e8a06a"), (1, "#d0844e")]),
    lg("gTinsel", [(0, "#fff3a0"), (.5, "#ffd23f"), (1, "#e0a010")], 1, 0),
])

