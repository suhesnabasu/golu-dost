from PIL import Image, ImageDraw, ImageFont, ImageFilter
HI="baloo-2-devanagari-800-normal.ttf"; EN="baloo-2-latin-800-normal.ttf"
head=Image.open("/home/claude/golu_pipeline/golu_head.png").convert("RGBA")
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
def text(d,xy,t,font,fill,stroke=0,sf=None,anchor="la"):
    d.text(xy,t,font=font,fill=fill,stroke_width=stroke,stroke_fill=sf,anchor=anchor)
def round_head(size, ring=0, ringc=(255,255,255,255), ring2=None):
    S=size+2*ring; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    if ring2: d.ellipse([0,0,S-1,S-1],fill=ring2)
    if ring: d.ellipse([ring//3,ring//3,S-1-ring//3,S-1-ring//3],fill=ringc)
    h=head.resize((size,size),Image.LANCZOS); m=Image.new("L",(size,size),0); ImageDraw.Draw(m).ellipse([0,0,size-1,size-1],fill=255)
    im.paste(h,(ring,ring),m); return im
def shadow(im,off=8,blur=10,alpha=90):
    sh=Image.new("RGBA",(im.width+40,im.height+40),(0,0,0,0)); a=im.split()[3].point(lambda v:v*alpha//255)
    blk=Image.new("RGBA",im.size,(20,40,90,255)); blk.putalpha(a); sh.paste(blk,(20,20+off),blk); sh=sh.filter(ImageFilter.GaussianBlur(blur)); sh.alpha_composite(im,(20,20)); return sh

# 1) square logo 1024
L=Image.new("RGBA",(1024,1024),(0,0,0,0)); d=ImageDraw.Draw(L)
L.alpha_composite(shadow(round_head(560,28,(255,255,255,255),(255,140,40,255))),(1024//2-308,40))
d.rounded_rectangle([40,640,984,940],radius=100,fill=(255,255,255,255),outline=(255,140,40,255),width=14)
text(d,(512,760),"गोलू और दोस्त",F(HI,128),(216,27,58),anchor="mm")
text(d,(512,872),"Golu & Dost",F(EN,104),(21,101,192),anchor="mm")
L.save("golu_logo_1024.png")

# 2) watermark (horizontal), 520x150, used at ~75% opacity
W=Image.new("RGBA",(560,160),(0,0,0,0)); d=ImageDraw.Draw(W)
d.rounded_rectangle([40,22,550,138],radius=58,fill=(255,255,255,235))
W.alpha_composite(round_head(132,6,(255,140,40,255)),(0,7))
text(d,(165,68),"गोलू और दोस्त",F(HI,50),(216,27,58),anchor="lm")
text(d,(167,112),"Golu & Dost ©",F(EN,34),(21,101,192),anchor="lm")
W.save("golu_watermark.png")
Wa=W.copy(); Wa.putalpha(W.split()[3].point(lambda v:int(v*.8))); Wa.save("golu_watermark_80.png")

# 3) follow pills (bell drawn), FB/IG version and YouTube (no subscribe wording, kids policy)
def bell(d,cx,cy,s,c):
    d.pieslice([cx-s,cy-s,cx+s,cy+s*1.1],180,360,fill=c); d.rectangle([cx-s,cy,cx+s,cy+s*0.55],fill=c)
    d.rounded_rectangle([cx-s*1.25,cy+s*0.45,cx+s*1.25,cy+s*0.75],radius=int(s*0.15),fill=c); d.ellipse([cx-s*0.3,cy+s*0.7,cx+s*0.3,cy+s*1.15],fill=c)
def pill(top_hi, top_en, name, color):
    P=Image.new("RGBA",(900,190),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle([0,10,890,180],radius=85,fill=color)
    d.ellipse([18,28,152,162],fill=(255,255,255,255)); bell(d,85,88,34,color)
    text(d,(180,72),top_hi,F(HI,52),(255,255,255),anchor="lm")
    text(d,(182,128),top_en,F(EN,36),(255,240,200),anchor="lm")
    P.alpha_composite(round_head(120,5,(255,255,255,255)),(752,25)); P.save(name)
pill("फ़ॉलो करें और रोज़ देखें","Follow for a new cartoon daily!","golu_follow_meta.png",(216,27,58,255))
pill("रोज़ नई कहानी","New cartoon daily  @golu_dost1","golu_daily_youtube.png",(229,57,53,255))
