"""Ep18 props: Fish Queen मछली रानी (NEW hero prop-character, no voice), 3 baby fish, lotus/lily pads, Mithu's lotus-petal hat,
village-pond set pieces (peepal tree, ghat railing, steps). Glossy soft-3D, no outlines, radial gradients."""

def rg(id_, stops, cx="35%", cy="30%", r="75%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'
def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

DEFS = "".join([
    rg("gFish", [(0, "#ffc2c9"), (.45, "#ff7f8e"), (1, "#e8435e")], "38%", "32%", "75%"),
    rg("gFin", [(0, "#ffd6dc"), (1, "#ff8fa0")], "40%", "30%", "80%"),
    rg("gCrown", [(0, "#fff3b0"), (.5, "#ffd447"), (1, "#e0a400")], "38%", "30%", "75%"),
    rg("gBabyY", [(0, "#fff4b8"), (.5, "#ffd24a"), (1, "#f0a91c")], "38%", "32%", "75%"),
    rg("gBabyB", [(0, "#c8f1ff"), (.5, "#5cc4f2"), (1, "#2a8fd0")], "38%", "32%", "75%"),
    rg("gBabyL", [(0, "#efdcff"), (.5, "#b98cf0"), (1, "#8a5ad6")], "38%", "32%", "75%"),
    rg("gPad", [(0, "#a6e36b"), (.6, "#6cc24a"), (1, "#3f9a35")], "40%", "35%", "75%"),
    rg("gLotus", [(0, "#fff0f6"), (.5, "#ffb8d2"), (1, "#ff7fae")], "45%", "25%", "80%"),
    rg("gPeepal", [(0, "#8fdc7a"), (.55, "#4caf50"), (1, "#2e7d32")], "38%", "30%", "75%"),
    rg("gPeepal2", [(0, "#7fcf6e"), (.6, "#3f9f46"), (1, "#28702d")], "38%", "30%", "75%"),
    rg("gSunP", [(0, "#fffbe0"), (.5, "#ffe27a"), (1, "#ffc23a")], "38%", "32%", "75%"),
    rg("gSunHalo", [(0, "#fff3c4cc"), (.5, "#fff3c444"), (1, "#fff3c400")], "50%", "50%", "50%"),
    rg("gHillP1", [(0, "#a6d98f"), (1, "#6fae6a")], "40%", "20%", "80%"),
    rg("gHillP2", [(0, "#b8cde8"), (1, "#8aa6cc")], "60%", "20%", "80%"),
    rg("gBubble", [(0, "#ffffff"), (.6, "#d9f6ff"), (1, "#9adff0")], "35%", "30%", "70%"),
    lg("gSkyP", [(0, "#9fd3f2"), (.55, "#cdeaf9"), (1, "#eef8ff")]),
    lg("gWater", [(0, "#7ad6e6"), (.25, "#5cc8dc"), (.65, "#2a9bbf"), (1, "#1c7fa3")]),
    lg("gBank", [(0, "#9fd47a"), (1, "#6fae55")]),
    lg("gStone", [(0, "#f1e4d0"), (1, "#d4bfa3")]),
    lg("gStone2", [(0, "#e6d4bb"), (1, "#c7af90")]),
    lg("gWood", [(0, "#d39a62"), (1, "#a26a3a")]),
    lg("gMist", [(0, "#ffffff00"), (.5, "#ffffffaa"), (1, "#ffffff00")]),
])

def crown():
    return ('<g transform="translate(18,-58)"><g id="fq-crown">'
            '<path d="M-26,8 L-30,-22 L-14,-6 L0,-30 L14,-6 L30,-22 L26,8Z" fill="url(#gCrown)" stroke="#e0a400" stroke-width="4" stroke-linejoin="round"/>'
            '<circle cx="0" cy="-30" r="5" fill="#fff3b0"/><circle cx="-30" cy="-22" r="4" fill="#fff3b0"/><circle cx="30" cy="-22" r="4" fill="#fff3b0"/>'
            '<circle cx="0" cy="-2" r="6" fill="#4fc3f7"/><circle cx="-2" cy="-4" r="2" fill="#fff"/></g></g>')

def fish_queen():
    """Faces RIGHT. Origin = body centre. Body rx70 ry52. Rig: #fq-tail (svgOrigin -62 0), #fq-finT, #fq-eyes/#fq-happy/#fq-wink,
    #fq-smile/#fq-o (shy O-mouth)/#fq-grin."""
    return ('<g id="fq-body">'
            '<g id="fq-tail"><path d="M-58,0 Q-100,-46 -122,-40 Q-104,0 -122,40 Q-100,46 -58,0Z" fill="url(#gFin)"/>'
            '<path d="M-74,-6 L-108,-28 M-74,6 L-108,28 M-76,0 L-112,0" stroke="#ff7f95" stroke-width="4" stroke-linecap="round" opacity=".6"/></g>'
            '<g id="fq-finT"><path d="M-30,-44 Q-6,-82 30,-50Z" fill="url(#gFin)"/></g>'
            '<path d="M-10,44 Q0,72 22,46Z" fill="url(#gFin)"/>'
            '<ellipse cx="0" cy="0" rx="72" ry="54" fill="url(#gFish)"/>'
            '<ellipse cx="10" cy="22" rx="48" ry="24" fill="#ffd0d6" opacity=".8"/>'
            '<path d="M-36,-30 q-12,30 0,60 M-20,-36 q-12,36 0,72" stroke="#ffb3c0" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<ellipse cx="-14" cy="-30" rx="22" ry="10" fill="#fff" opacity=".75" transform="rotate(-18 -14 -30)"/>'
            '<g id="fq-sidefin"><path d="M-2,8 Q-30,28 -18,44 Q4,34 10,12Z" fill="url(#gFin)"/></g>'
            '<g id="fq-eyes"><ellipse cx="22" cy="-10" rx="13" ry="16" fill="#3a1a2a"/><circle cx="26" cy="-16" r="5" fill="#fff"/><circle cx="19" cy="-4" r="2.5" fill="#fff"/>'
            '<g id="fq-eyeR"><ellipse cx="50" cy="-10" rx="11" ry="14" fill="#3a1a2a"/><circle cx="53" cy="-15" r="4.5" fill="#fff"/><circle cx="47" cy="-5" r="2" fill="#fff"/></g></g>'
            '<path id="fq-wink" d="M42,-10 q8,-9 16,0" stroke="#3a1a2a" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"/>'
            '<g id="fq-happy" opacity="0" stroke="#3a1a2a" stroke-width="5" fill="none" stroke-linecap="round"><path d="M12,-8 q10,-11 20,0"/><path d="M42,-8 q8,-9 16,0"/></g>'
            '<ellipse cx="16" cy="12" rx="9" ry="5" fill="#ff8fa3" opacity=".8"/><ellipse cx="60" cy="10" rx="6" ry="4" fill="#ff8fa3" opacity=".8"/>'
            '<path id="fq-smile" d="M32,14 q8,8 16,0" stroke="#8a1f3a" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            '<g id="fq-o" opacity="0"><ellipse cx="40" cy="16" rx="6" ry="7" fill="#8a1f3a"/></g>'
            '<g id="fq-grin" opacity="0"><path d="M30,12 q10,14 20,0Z" fill="#8a1f3a"/></g>'
            + crown() + '</g>')

def baby(col):
    return ('<path d="M-26,0 Q-46,-20 -54,-16 Q-46,0 -54,16 Q-46,20 -26,0Z" fill="url(#gFin)"/>'
            f'<ellipse cx="0" cy="0" rx="32" ry="25" fill="url(#{col})"/>'
            '<ellipse cx="-6" cy="-13" rx="10" ry="5" fill="#fff" opacity=".75" transform="rotate(-18 -6 -13)"/>'
            '<ellipse cx="10" cy="-4" rx="6.5" ry="8" fill="#2a1a2e"/><circle cx="12" cy="-7" r="2.6" fill="#fff"/>'
            '<ellipse cx="24" cy="-4" rx="5.5" ry="7" fill="#2a1a2e"/><circle cx="26" cy="-7" r="2.2" fill="#fff"/>'
            '<path d="M14,8 q5,5 10,0" stroke="#5a2030" stroke-width="3" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="6" cy="6" rx="4" ry="2.5" fill="#ff8fa3" opacity=".8"/>')

def lily(x, y, s=1, flower=False, i=0):
    out = (f'<g transform="translate({x},{y}) scale({s})"><g class="lily" id="lily{i}">'
           '<ellipse cx="0" cy="8" rx="78" ry="20" fill="#1c6f8f" opacity=".35"/>'
           '<path d="M0,0 L66,-14 A76,26 0 1,0 66,14 Z" fill="url(#gPad)"/>'
           '<path d="M0,0 L-60,-8 M0,0 L-56,12 M0,0 L-10,-24 M0,0 L-14,22" stroke="#8fd26a" stroke-width="3" fill="none" opacity=".6"/>')
    if flower:
        out += ('<g transform="translate(-8,-10)">'
                + "".join(f'<path d="M0,0 Q{dx-14},-40 {dx},-64 Q{dx+14},-40 0,0Z" fill="url(#gLotus)" transform="rotate({r})"/>' for dx, r in ((0, -40), (0, 40), (0, -18), (0, 18), (0, 0)))
                + '<circle cx="0" cy="-14" r="10" fill="#ffd447"/></g>')
    return out + '</g></g>'

def petal(id_="petal", sc=1.0):
    return (f'<g id="{id_}"><g transform="scale({sc})"><path d="M0,26 Q-26,-6 0,-40 Q26,-6 0,26Z" fill="url(#gLotus)"/>'
            '<path d="M0,20 Q-4,-6 0,-30" stroke="#ff8fb8" stroke-width="3" fill="none" opacity=".7"/>'
            '<ellipse cx="-7" cy="-12" rx="5" ry="10" fill="#fff" opacity=".7"/></g></g>')

def bubbles(id_, x, y):
    return (f'<g id="{id_}" opacity="0">' + "".join(
        f'<circle class="bub" cx="{x+dx}" cy="{y+dy}" r="{r}" fill="url(#gBubble)" opacity=".9"/>'
        for dx, dy, r in ((-20, 0, 12), (8, -26, 9), (26, -8, 7), (-6, -50, 6))) + '</g>')

def splash(id_, x, y, s=1.0):
    drops = [(-70, -60, 12), (-40, -100, 10), (0, -120, 13), (40, -100, 10), (70, -60, 12), (-100, -20, 8), (100, -20, 8)]
    def X(v): return f"{x + v*s:.0f}"
    def Y(v): return f"{y + v*s:.0f}"
    out = f'<g id="{id_}" opacity="0"><g class="spl" id="{id_}i">'
    out += (f'<path d="M{X(-80)},{Y(0)} Q{X(-70)},{Y(-50)} {X(-50)},{Y(-30)} Q{X(-30)},{Y(-80)} {X(-10)},{Y(-40)} Q{X(0)},{Y(-90)} {X(10)},{Y(-40)} '
            f'Q{X(30)},{Y(-80)} {X(50)},{Y(-30)} Q{X(70)},{Y(-50)} {X(80)},{Y(0)}Z" fill="#c9f2ff" opacity=".85"/>')
    out += "".join(f'<ellipse cx="{X(dx)}" cy="{Y(dy)}" rx="{r*.8*s:.0f}" ry="{r*s:.0f}" fill="#bff0ff"/><circle cx="{X(dx-3)}" cy="{Y(dy-4)}" r="{r*.3*s:.0f}" fill="#fff"/>' for dx, dy, r in drops)
    return out + '</g></g>'

def ripple(id_, x, y, rx=90, ry=20):
    return (f'<g id="{id_}" opacity="0"><ellipse id="{id_}a" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>'
            f'<ellipse id="{id_}b" cx="{x}" cy="{y}" rx="{rx*.55:.0f}" ry="{ry*.55:.0f}" fill="none" stroke="#fff" stroke-width="4" opacity=".55"/></g>')

def peepal(x, y):
    """trunk base at (x,y); heart-shaped peepal leaves on a round glossy canopy; branch to the right for Mithu."""
    leaves = "".join(f'<path d="M{lx},{ly} q-14,-16 0,-30 q14,14 0,30z" fill="#3a9a40" opacity=".6" transform="rotate({(i*47)%90-45} {lx} {ly})"/>'
                     for i, (lx, ly) in enumerate([(x+40, y-640), (x+150, y-700), (x-40, y-560), (x+230, y-600), (x+110, y-520), (x-20, y-720)]))
    return (f'<g id="peepal"><path d="M{x-34},{y} Q{x-20},{y-260} {x-6},{y-420} L{x+30},{y-420} Q{x+40},{y-200} {x+44},{y}Z" fill="url(#gWood)"/>'
            f'<path d="M{x+18},{y-300} Q{x+120},{y-330} {x+250},{y-310}" stroke="#a26a3a" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x+18},{y-300} Q{x+120},{y-330} {x+250},{y-310}" stroke="#d39a62" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>'
            f'<g filter="url(#f3d)"><circle cx="{x+20}" cy="{y-600}" r="190" fill="url(#gPeepal2)"/><circle cx="{x+170}" cy="{y-640}" r="150" fill="url(#gPeepal)"/>'
            f'<circle cx="{x-90}" cy="{y-520}" r="130" fill="url(#gPeepal)"/><circle cx="{x+60}" cy="{y-760}" r="140" fill="url(#gPeepal)"/></g>'
            f'{leaves}</g>')

def railing(y_top=1468, y_bot=1560):
    posts = "".join(f'<rect x="{x-13}" y="{y_top-14}" width="26" height="{y_bot-y_top+24}" rx="10" fill="url(#gWood)"/>'
                    f'<ellipse cx="{x}" cy="{y_top-14}" rx="15" ry="7" fill="#e0ad78"/>' for x in range(40, 1081, 200))
    return (f'<g id="rail"><rect x="-10" y="{y_top}" width="1100" height="20" rx="9" fill="url(#gWood)"/>'
            f'<rect x="-10" y="{y_top+3}" width="1100" height="5" rx="3" fill="#ecc08e" opacity=".6"/>'
            f'<rect x="-10" y="{y_top+46}" width="1100" height="16" rx="8" fill="url(#gWood)"/>{posts}</g>')

def sun(x, y):
    return (f'<g id="sun"><circle cx="{x}" cy="{y}" r="190" fill="url(#gSunHalo)"/><circle cx="{x}" cy="{y}" r="78" fill="url(#gSunP)"/>'
            f'<g stroke="#8a5a1a" stroke-width="6" fill="none" stroke-linecap="round"><path d="M{x-34},{y-4} q12,-12 24,0"/><path d="M{x+10},{y-4} q12,-12 24,0"/>'
            f'<path d="M{x-18},{y+22} q18,16 36,0"/></g><ellipse cx="{x-44}" cy="{y+16}" rx="13" ry="8" fill="#ffb3a7" opacity=".7"/><ellipse cx="{x+44}" cy="{y+16}" rx="13" ry="8" fill="#ffb3a7" opacity=".7"/></g>')
