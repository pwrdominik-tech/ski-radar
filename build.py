import json, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from areas import AREAS
from extra import EXTRA
r = lambda f: open(os.path.join(here, f), encoding="utf-8").read()
w = json.loads(r("raw.json"))
areas = [dict(name=a[0], c=a[1], region=a[2], lat=a[3], lon=a[4], valley=a[5], top=a[6], price=a[7], cur=a[8], shop=a[9], town=e[0], hf=e[1], rep=e[2]) for a, e in zip(AREAS, EXTRA)]
html = r("template.html")
for k, v in {"/*LEAFLETCSS*/": r("leaflet.css"), "/*LEAFLETJS*/": r("leaflet.js"), "/*AREAS*/": json.dumps(areas, ensure_ascii=False),
             "/*WEATHER*/": json.dumps(w), "/*GEO*/": r("geo.json"), "/*MODELS*/": r("models.json").strip(), "/*FAHRTEN*/": r("fahrten.json").strip(), "/*FX*/": r("fx.json").strip(), "/*REPDATE*/": "3. Dezember 2026", "/*REPISO*/": "2026-12-03"}.items():
    html = html.replace(k, v, 1)
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(html)
print("index.html geschrieben", len(html))
