"""Ep35 props: NEW मेंढक Frog + NEW कछुआ Turtle (silent, glossy soft-3D, no outlines), small lily-pad (Mithu's hat #28),
golden-hour pond palette. Faces front (frog) / right (turtle)."""

def rg(id_, stops, cx="35%", cy="30%", r="75%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'
def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

DEFS = "".join([
    rg("gFrog", [(0, "#d9ffa8"), (.5, "#7fd65a"), (1, "#3c9a3a")], "38%", "30%", "75%"),
    rg("gFrogBelly", [(0, "#fffbe0"), (1, "#e9f5b8")], "45%", "35%", "70%"),
    rg("gShell", [(0, "#a6ecc0"), (.55, "#43b07e"), (1, "#24744f")], "38%", "25%", "80%"),
    rg("gPlate", [(0, "#c9f7d6"), (1, "#7fd3a0")], "40%", "30%", "75%"),
    rg("gTHead", [(0, "#f1ffd0"), (.6, "#bfe58c"), (1, "#86c25a")], "38%", "30%", "75%"),
    lg("gSkyG", [(0, "#9ec3ea"), (.55, "#f6d6c2"), (1, "#ffe9c7")]),
    lg("gWaterG", [(0, "#a9d6e2"), (.3, "#7cc0d6"), (.7, "#4a9cbf"), (1, "#2f7fa6")]),
    lg("gBankG", [(0, "#c9d98f"), (1, "#97b866")]),
    lg("gStoneG", [(0, "#f6e6cc"), (1, "#dcc4a2")]),
    rg("gHillG1", [(0, "#e2d2ee"), (1, "#bba6d6")], "40%", "20%", "80%"),
    rg("gHillG2", [(0, "#d9c6e6"), (1, "#b59fd0")], "60%", "20%", "80%"),
    rg("gSunG2", [(0, "#fffbe6"), (.5, "#ffd98a"), (1, "#ffad5a")], "40%", "38%", "65%"),
    rg("gHaloG", [(0, "#fff0c8"), (.45, "#ffe7b488"), (1, "#ffe7b400")], "50%", "50%", "50%"),
])

def _eyes(x, y, r):
    return "".join(f'<ellipse cx="{sx*x}" cy="{y}" rx="{r}" ry="{r*1.2:.1f}" fill="#2a1d3a"/><circle cx="{sx*x+r*.35:.1f}" cy="{y-r*.45:.1f}" r="{r*.4:.1f}" fill="#fff"/>'
                   f'<circle cx="{sx*x-r*.3:.1f}" cy="{y+r*.38:.1f}" r="{r*.17:.1f}" fill="#fff"/>' for sx in (-1, 1))

def frog():
    """origin = bottom centre (sits on the lily pad). Height ~200. Rig: #fr-eyes/#fr-happy, #fr-smile/#fr-o, #fr-sac (throat puff)."""
    toes = "".join(f'<ellipse cx="{sx*70 + d}" cy="-6" rx="9" ry="7" fill="#7fd65a"/>' for sx in (-1, 1) for d in (-14, 0, 14))
    return ('<g>'
            '<ellipse cx="0" cy="-74" rx="120" ry="78" fill="url(#gFrog)"/>'
            '<circle cx="-60" cy="-142" r="48" fill="url(#gFrog)"/><circle cx="60" cy="-142" r="48" fill="url(#gFrog)"/>'
            '<g id="fr-eyes"><circle cx="-60" cy="-146" r="32" fill="#fff"/><circle cx="60" cy="-146" r="32" fill="#fff"/>'
            + _eyes(60, -144, 17) + '</g>'
            '<g id="fr-happy" opacity="0"><path d="M-82,-140 q22,-26 44,0 M38,-140 q22,-26 44,0" stroke="#2a1d3a" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
            '<ellipse cx="0" cy="-34" rx="80" ry="40" fill="url(#gFrogBelly)"/>'
            '<g id="fr-sac" transform="translate(0,-40) scale(0)"><ellipse cx="0" cy="0" rx="46" ry="30" fill="#fff4b8"/><ellipse cx="-12" cy="-10" rx="14" ry="7" fill="#fff" opacity=".7"/></g>'
            '<ellipse cx="-86" cy="-70" rx="20" ry="12" fill="#ff9eb1" opacity=".8"/><ellipse cx="86" cy="-70" rx="20" ry="12" fill="#ff9eb1" opacity=".8"/>'
            '<circle cx="-10" cy="-100" r="4" fill="#2f6e2a"/><circle cx="10" cy="-100" r="4" fill="#2f6e2a"/>'
            '<path id="fr-smile" d="M-58,-84 q58,40 116,0" stroke="#2f6e2a" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<g id="fr-o" opacity="0"><ellipse cx="0" cy="-74" rx="18" ry="14" fill="#7a2140"/></g>'
            '<ellipse cx="-70" cy="-10" rx="34" ry="14" fill="#5cbf48"/><ellipse cx="70" cy="-10" rx="34" ry="14" fill="#5cbf48"/>' + toes +
            '<ellipse cx="-40" cy="-118" rx="30" ry="12" fill="#fff" opacity=".45" transform="rotate(-20 -40 -118)"/>'
            '<ellipse cx="-78" cy="-172" rx="14" ry="7" fill="#fff" opacity=".6"/><ellipse cx="44" cy="-172" rx="14" ry="7" fill="#fff" opacity=".6"/>'
            '</g>')

def turtle():
    """origin = waterline centre; shell dome above y<0, faces RIGHT. Rig: #tu-headz (attr scale 0→1, pops out of the shell), #tu-eyes/#tu-happy."""
    plates = "".join(f'<path d="M{x-26},{y} l13,-22 h26 l13,22 l-13,22 h-26z" fill="url(#gPlate)" opacity=".85"/>'
                     for x, y in ((0, -84), (-58, -50), (58, -50), (-104, -22), (104, -22), (0, -30)))
    head = ('<g transform="translate(150,-38)"><g id="tu-headz" transform="scale(0)">'
            '<ellipse cx="-20" cy="18" rx="30" ry="24" fill="url(#gTHead)"/>'
            '<ellipse cx="18" cy="-6" rx="50" ry="42" fill="url(#gTHead)"/>'
            '<g id="tu-eyes"><ellipse cx="10" cy="-14" rx="9" ry="11" fill="#2a1d3a"/><circle cx="13" cy="-18" r="3.6" fill="#fff"/>'
            '<ellipse cx="40" cy="-14" rx="8" ry="10" fill="#2a1d3a"/><circle cx="43" cy="-18" r="3.2" fill="#fff"/></g>'
            '<g id="tu-happy" opacity="0"><path d="M2,-12 q8,-10 16,0 M32,-12 q8,-10 16,0" stroke="#2a1d3a" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
            '<ellipse cx="0" cy="8" rx="9" ry="5" fill="#ff9eb1" opacity=".8"/><ellipse cx="54" cy="4" rx="7" ry="4" fill="#ff9eb1" opacity=".8"/>'
            '<path d="M22,10 q12,10 26,0" stroke="#4a6a2a" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="4" cy="-34" rx="16" ry="7" fill="#fff" opacity=".55"/>'
            '</g></g>')
    flip = ('<g id="tu-flip"><ellipse cx="96" cy="6" rx="34" ry="13" fill="url(#gTHead)" transform="rotate(20 96 6)"/></g>'
            '<ellipse cx="-104" cy="6" rx="30" ry="12" fill="url(#gTHead)" transform="rotate(-20 -104 6)"/>')
    return ('<g>' + head + flip +
            '<path d="M-152,4 C-150,-140 150,-140 152,4Z" fill="url(#gShell)"/>' + plates +
            '<path d="M-156,2 Q0,18 156,2" stroke="#e9d98a" stroke-width="14" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-50" cy="-96" rx="44" ry="14" fill="#fff" opacity=".4" transform="rotate(-16 -50 -96)"/>'
            '</g>')

def lilypad(sc=1.0):
    """small lily pad (flat disc with a notch) — Mithu's hat #28. origin = centre."""
    return (f'<g transform="scale({sc})"><path d="M0,0 L46,-10 A52,18 0 1,0 46,10 Z" fill="url(#gPad)"/>'
            '<path d="M0,0 L-40,-6 M0,0 L-36,9 M0,0 L-8,-15 M0,0 L-10,14" stroke="#c4ec8e" stroke-width="3" fill="none" opacity=".7"/>'
            '<ellipse cx="-14" cy="-6" rx="14" ry="4" fill="#fff" opacity=".45"/></g>')
