"""Ski-Radar: holt frische Wetterdaten von Open-Meteo und baut index.html neu.
Aufruf:  python3 update.py   (einmal pro Woche, z. B. Donnerstagabend)"""
import json, os, re, sys, urllib.request, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from areas import AREAS
q = {
 "latitude": ",".join(str(a[3]) for a in AREAS),
 "longitude": ",".join(str(a[4]) for a in AREAS),
 "elevation": ",".join(str(round(a[5] + (a[6]-a[5])*0.6)) for a in AREAS),  # 60 % zwischen Tal und Berg
 "current": "snow_depth",
 "daily": "snowfall_sum,rain_sum,temperature_2m_max,temperature_2m_min,sunshine_duration,wind_speed_10m_max,weather_code",
 "past_days": 3, "forecast_days": 14, "timezone": "Europe/Berlin"}
url = "https://api.open-meteo.com/v1/forecast?" + urllib.parse.urlencode(q)
d = json.load(urllib.request.urlopen(url, timeout=60))
D = lambda x: x["daily"]
out = {"t": D(d[0])["time"], "ts": d[0]["current"]["time"], "r": [[
  x["current"]["snow_depth"], D(x)["snowfall_sum"], D(x)["rain_sum"], D(x)["temperature_2m_max"], D(x)["temperature_2m_min"],
  [round(s/360)/10 for s in D(x)["sunshine_duration"]], D(x)["wind_speed_10m_max"], D(x)["weather_code"]] for x in d]}
json.dump(out, open(os.path.join(here, "raw.json"), "w"))
# Schneefall-Prognose von 4 Modellen
ms = ["icon_seamless", "ecmwf_ifs025", "gfs_seamless", "meteofrance_seamless"]
q2 = {k: q[k] for k in ("latitude", "longitude", "elevation", "timezone")}
q2.update({"daily": "snowfall_sum", "models": ",".join(ms), "forecast_days": 14})
d2 = json.load(urllib.request.urlopen("https://api.open-meteo.com/v1/forecast?" + urllib.parse.urlencode(q2), timeout=60))
rnd = lambda v: None if v is None else round(v, 1)
json.dump({"t": d2[0]["daily"]["time"], "m": [[[rnd(v) for v in x["daily"].get("snowfall_sum_" + m, [])] for m in ms] for x in d2]},
          open(os.path.join(here, "models.json"), "w"))
# Wechselkurs CHF -> EUR (EZB-Referenzkurs); bei Fehler bleibt der alte Wert
try:
    x = urllib.request.urlopen("https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml", timeout=30).read().decode()
    chf = float(re.search(r"currency=.CHF. rate=.([0-9.]+)", x).group(1))
    day = re.search(r"time=.([0-9-]{10})", x).group(1)
    json.dump({"CHF": round(1 / chf, 4), "datum": day, "quelle": "EZB-Referenzkurs"}, open(os.path.join(here, "fx.json"), "w"))
    print("Kurs: 1 CHF =", round(1 / chf, 4), "EUR")
except Exception as e:
    print("Wechselkurs nicht aktualisiert:", e)
# Hinweis: Pistenberichte (extra.py) werden noch von Hand gepflegt.
print("Wetterdaten geholt:", out["ts"])
import build  # baut index.html
