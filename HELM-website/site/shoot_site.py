import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).parent; dist = root / "dist"; out = root / "shots" / "site"; out.mkdir(parents=True, exist_ok=True)
pages = sys.argv[1:] or [p.stem for p in sorted(dist.glob("*.html"))]
with sync_playwright() as p:
    b = p.chromium.launch()
    for name in pages:
        url = f"http://localhost:8765/{name}.html"
        for label, vp, dsf, mob in [("d", (1440, 900), 1, False), ("m", (390, 844), 2, True)]:
            pg = b.new_page(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf, is_mobile=mob, has_touch=mob)
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "hero" not in m.text else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("requestfailed", lambda r: errs.append("failed " + r.url.split('/')[-1]) if not r.url.endswith(("hero.jpg", "hero-mobile.jpg")) else None)
            pg.goto(url); pg.wait_for_timeout(2600)
            ov = pg.evaluate("[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1 && getComputedStyle(e).position!=='fixed' && !e.closest('.compare-wrap')}).slice(0,5).map(e=>e.className||e.tagName)")
            pg.screenshot(path=str(out / f"{name}-{label}.png"), full_page=True)
            h = pg.evaluate("document.documentElement.scrollHeight")
            print(f"{name:24} {label} height={h} overflow={ov} errors={errs}")
            pg.close()
    b.close()
