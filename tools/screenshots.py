import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,"-m","http.server","8765","-d","/workspace/maitre-r-site"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
pages=["index","cabinet","domaines","honoraires","contact","mentions-legales"]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for name,w,h,mob in [("desktop",1440,900,False),("mobile",390,844,True)]:
        ctx=b.new_context(viewport={"width":w,"height":h},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob)
        for pg_ in pages:
            pg=ctx.new_page(); errs=[]
            pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("requestfailed",lambda r:errs.append(r.url))
            pg.goto(f"http://localhost:8765/{pg_}.html",wait_until="networkidle")
            ow=pg.evaluate("document.documentElement.scrollWidth-window.innerWidth")
            pg.screenshot(path=f"/workspace/maitre-r-site/screenshots-preview/{pg_}-{name}.png",full_page=True)
            print(name,pg_,"overflowX",ow,errs)
            pg.close()
    b.close()
finally: srv.terminate()
