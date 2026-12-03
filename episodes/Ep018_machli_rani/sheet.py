import sys; sys.path.insert(0,'.'); import props18 as P
t=open('/home/claude/golu_pipeline/gen_episode_template.py').read()
F3D=t[t.index('<filter id="f3d"'):t.index('</filter>')+9]
def fq(x,y,s,variant=""):
    g=P.fish_queen()
    if variant=="happy": g=g.replace('<g id="fq-happy" opacity="0"','<g id="fq-happy" opacity="1"').replace('<g id="fq-eyes">','<g id="fq-eyes" opacity="0">')
    if variant=="o": g=g.replace('<g id="fq-o" opacity="0"','<g id="fq-o" opacity="1"').replace('<path id="fq-smile"','<path id="fq-smile" opacity="0"')
    if variant=="wink": g=g.replace('<g id="fq-eyeR">','<g id="fq-eyeR" opacity="0">').replace('id="fq-wink" d="M42,-10 q8,-9 16,0" stroke="#3a1a2a" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"','id="fq-wink" d="M42,-10 q8,-9 16,0" stroke="#3a1a2a" stroke-width="5" fill="none" stroke-linecap="round" opacity="1"').replace('<g id="fq-grin" opacity="0"','<g id="fq-grin" opacity="1"').replace('<path id="fq-smile"','<path id="fq-smile" opacity="0"')
    return f'<g transform="translate({x},{y}) scale({s})"><g filter="url(#f3d)">{g}</g></g>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1100" viewBox="0 0 1080 1100"><defs>{F3D}{P.DEFS}</defs>
<rect width="1080" height="1100" fill="url(#gWater)"/>
{fq(200,200,1.6)}{fq(540,200,1.6,"happy")}{fq(880,200,1.6,"o")}{fq(200,520,1.6,"wink")}
<g transform="translate(520,520) scale(1.5)">{P.baby("gBabyY")}</g><g transform="translate(700,520) scale(1.5)">{P.baby("gBabyB")}</g><g transform="translate(880,520) scale(1.5)">{P.baby("gBabyL")}</g>
{P.lily(180,820,1,True,1)}{P.lily(420,830,.8,False,2)}<g transform="translate(600,800)">{P.petal("p",1.6)}</g>
{P.splash("s",850,880,1.2).replace('opacity="0"','opacity="1"',1)}{P.bubbles("b",700,1000).replace('opacity="0"','opacity="1"',1)}{P.ripple("r",300,1020).replace('opacity="0"','opacity="1"',1)}
</svg>'''
open('/home/claude/ep18/sheet/sheet.svg','w').write(svg)
