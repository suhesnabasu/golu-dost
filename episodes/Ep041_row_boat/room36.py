def room():
    planks = "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#c88a52" opacity=".4"/>' for y in range(1560, 1920, 70))
    seams = "".join(f'<rect x="{(i*263 + (y//70)*131) % 1080}" y="{y}" width="4" height="70" fill="#c88a52" opacity=".35"/>' for y in range(1500, 1920, 70) for i in range(4))
    sun = ('<g id="sunface"><circle cx="1000" cy="830" r="44" fill="url(#gSun)"/>'
           '<circle cx="987" cy="824" r="4.5" fill="#7a4a1a"/><circle cx="1013" cy="824" r="4.5" fill="#7a4a1a"/>'
           '<path d="M986,840 q14,12 28,0" stroke="#7a4a1a" stroke-width="4" fill="none" stroke-linecap="round"/>'
           '<circle cx="978" cy="836" r="6" fill="#ffb0a0" opacity=".7"/><circle cx="1022" cy="836" r="6" fill="#ffb0a0" opacity=".7"/></g>')
    clouds = '<g fill="#ffffff" opacity=".9"><ellipse cx="950" cy="960" rx="44" ry="16"/><ellipse cx="975" cy="948" rx="26" ry="16"/></g>'
    win = ('<g><rect x="896" y="748" width="184" height="330" rx="24" fill="url(#gWood)"/><rect x="912" y="764" width="168" height="298" rx="14" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)">{sun}{clouds}</g>'
           '<path d="M890,740 Q930,850 912,1080 L884,1080 Z" fill="url(#gCurt)"/><rect x="880" y="730" width="200" height="20" rx="10" fill="#7b5cd6"/></g>')
    patch = '<ellipse cx="760" cy="1700" rx="300" ry="90" fill="url(#gSunPatch)" style="mix-blend-mode:screen"/>'
    flags = "".join(f'<path d="M{x},596 l30,0 l-15,40z" fill="{c}"/>' for x, c in zip(range(250, 860, 56), ["#ff5a4e", "#ffc51c", "#4a8fe0", "#47c46a", "#ff8fb3", "#ff8a3d"] * 2))
    bunting = f'<g id="flags"><path d="M232,590 Q550,620 868,590" stroke="#a8693a" stroke-width="4" fill="none"/>{flags}</g>'
    lamp = ('<g transform="translate(560,770)">'
            '<rect x="-7" y="-60" width="14" height="40" fill="#a8693a"/><path d="M-50,30 L50,30 L30,-26 L-30,-26Z" fill="#ffe7a8"/>'
            '<ellipse cx="0" cy="34" rx="30" ry="9" fill="#f6e7c4"/></g>')
    cupboard = ('<g><rect x="30" y="1010" width="236" height="500" rx="22" fill="url(#gCup)"/><rect x="30" y="1000" width="236" height="26" rx="12" fill="#2f8a80"/>'
                '<rect x="52" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/><rect x="154" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/>'
                '<circle cx="128" cy="1146" r="8" fill="#ffd23f"/><circle cx="168" cy="1146" r="8" fill="#ffd23f"/>'
                '<rect x="52" y="1262" width="192" height="200" rx="14" fill="#2a7a70"/><rect x="60" y="1270" width="176" height="20" rx="8" fill="#226b62"/>'
                '<rect x="46" y="1452" width="204" height="18" rx="8" fill="#f3e2c0"/>'
                '<rect x="44" y="1030" width="20" height="440" rx="10" fill="#ffffff" opacity=".18"/></g>')
    rug = ('<g><ellipse cx="520" cy="1830" rx="520" ry="86" fill="#3fa79b"/><ellipse cx="520" cy="1826" rx="490" ry="74" fill="#5fc4b8"/>'
           '<ellipse cx="520" cy="1826" rx="400" ry="56" fill="none" stroke="#9fe3da" stroke-width="8" stroke-dasharray="20 14"/></g>')
    walls = (f'<rect width="1080" height="1500" fill="url(#gWall)"/>'
             '<g opacity=".16">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ff9f6b"/>' for x in range(40, 1080, 110) for y in range(120, 1480, 110)) + '</g>'
             f'{win}{lamp}{bunting}'
             '<rect x="0" y="1488" width="1080" height="22" fill="#f3c9a0"/>'
             f'<rect x="0" y="1508" width="1080" height="412" fill="url(#gFloor)"/>{planks}{seams}{rug}{patch}')
    return walls, cupboard
