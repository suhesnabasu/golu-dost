import sys; from playwright.sync_api import sync_playwright; from PIL import Image; import io
out=sys.argv[1]; box=tuple(int(x) for x in sys.argv[2].split(',')); w=int(sys.argv[3]); ts=[float(x) for x in sys.argv[4:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={"width":1080,"height":1920}); pg.on("pageerror",lambda e:print("ERR",e))
    pg.goto("file:///home/claude/ep_proj/index.html"); pg.wait_for_timeout(800); ims=[]
    for t in ts:
        pg.evaluate(f"void window.__timelines.main.seek({t},false)"); im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB").crop(box); ims.append(im.resize((w,int(w*im.height/im.width))))
    b.close()
h=ims[0].height; cols=min(4,len(ims)); r=-(-len(ims)//cols); S=Image.new("RGB",(cols*w,r*h))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out,quality=88)
