import sys; from playwright.sync_api import sync_playwright; from PIL import Image; import io
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ts=[float(x) for x in sys.argv[4:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={"width":1080,"height":1920}); pg.on("console",lambda m:print("C",m.text)); pg.on("pageerror",lambda e:print("ERR",e))
    pg.goto("file:///home/claude/golu_pipeline/ep/index.html"); pg.wait_for_timeout(800); ims=[]
    for t in ts:
        pg.evaluate(f"void window.__timelines.main.seek({t},false)"); ims.append(Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((w,w*16//9)))
    b.close()
r=-(-len(ims)//cols); S=Image.new("RGB",(cols*w,r*(w*16//9)))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*(w*16//9)))
S.save(out,quality=88)
