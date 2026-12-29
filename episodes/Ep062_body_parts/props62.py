"""Ep62 props (glossy soft-3D, no outlines). toycam(), mitten(), polaroid parts, DEFS."""
import math
def _rg(id_, stops, cx="40%", cy="30%", r="80%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'
def _lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

DEFS = "".join([
    _rg("gCamB", [(0, "#d6f5ff"), (.5, "#7fd3f0"), (1, "#3a9cc8")], "35%", "28%", "80%"),
    _rg("gCamT", [(0, "#ffd6e6"), (.5, "#ff8fb8"), (1, "#d9507f")], "35%", "28%", "80%"),
    _rg("gLens", [(0, "#cfe8ff"), (.35, "#4a6aa8"), (.8, "#1e2a5a"), (1, "#0e1638")], "38%", "35%", "70%"),
    _rg("gBulb", [(0, "#ffffff"), (.6, "#fff6c0"), (1, "#ffd23f")], "40%", "35%", "70%"),
    _rg("gMit", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#e59a10")], "36%", "28%", "78%"),
    _lg("gPhotoBg", [(0, "#a9cdf0"), (.6, "#f6dcc8"), (1, "#ffe9c8")]),
    _rg("gHay", [(0, "#fff0a8"), (.5, "#f2c95a"), (1, "#c9922e")], "40%", "25%", "85%"),
])

def toycam():
    """round pastel toy camera, origin = bottom centre, faces RIGHT (lens on the front). ~92 wide x 70 tall."""
    return ('<ellipse cx="0" cy="3" rx="50" ry="7" fill="#3a2a1a" opacity=".25"/>'
            '<rect x="-46" y="-62" width="92" height="62" rx="20" fill="url(#gCamB)"/>'
            '<rect x="-46" y="-30" width="92" height="12" fill="#ffffff" opacity=".35"/>'
            '<rect x="-34" y="-76" width="30" height="18" rx="7" fill="url(#gCamT)"/>'          # shutter button
            '<g id="cambtn"><rect x="-30" y="-84" width="22" height="12" rx="6" fill="#ff5a8a"/></g>'
            '<rect x="10" y="-74" width="26" height="16" rx="6" fill="#fff6e0"/>'                 # flash window
            '<g id="cambulb" opacity="0"><circle cx="23" cy="-66" r="30" fill="url(#gBulb)" opacity=".9"/></g>'
            '<circle cx="8" cy="-31" r="24" fill="#ffffff"/><circle cx="8" cy="-31" r="19" fill="url(#gLens)"/>'
            '<circle cx="1" cy="-38" r="6" fill="#fff" opacity=".85"/><circle cx="14" cy="-25" r="3" fill="#fff" opacity=".6"/>'
            '<ellipse cx="-28" cy="-48" rx="12" ry="7" fill="#fff" opacity=".45" transform="rotate(-20 -28 -48)"/>')

def mitten(s=1.0):
    """Golu's yellow knitted mitten, origin = cuff centre, fingers up. ~70 wide x 96 tall at s=1."""
    return (f'<g transform="scale({s})">'
            '<ellipse cx="-30" cy="-46" rx="14" ry="22" fill="url(#gMit)" transform="rotate(-28 -30 -46)"/>'   # thumb
            '<ellipse cx="4" cy="-56" rx="34" ry="40" fill="url(#gMit)"/>'
            '<path d="M-22,-70 q26,-10 52,0 M-24,-50 q28,-10 56,0" stroke="#e59a10" stroke-width="4" fill="none" opacity=".45" stroke-linecap="round"/>'
            '<ellipse cx="-8" cy="-74" rx="11" ry="15" fill="#fff6c8" opacity=".55"/>'
            '<rect x="-30" y="-20" width="66" height="24" rx="11" fill="#ff8fb0"/>'
            + "".join(f'<path d="M{x},-17 v18" stroke="#ffd0de" stroke-width="5" stroke-linecap="round"/>' for x in range(-22, 34, 10)) +
            '</g>')
