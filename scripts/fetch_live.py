#!/usr/bin/env python3
"""Fetch live open data that browsers can't read directly (no CORS) and write it to out/.
Runs in GitHub Actions. Every source is optional: a failure is recorded in out/status.json."""
import json, os, sys, time, urllib.request

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "taiwan-live-data-fetch/1.0 (+https://github.com/pengboxun/taiwan-live)"}
status = {"generated": int(time.time()), "sources": {}}

def get(name, url, fname=None, timeout=40, post=None):
    t0 = time.time()
    try:
        req = urllib.request.Request(url, data=post, headers=UA)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
        text = body.decode("utf-8-sig", "replace")
        json.loads(text)  # must be JSON
        with open(os.path.join(OUT, fname or name + ".json"), "w", encoding="utf-8") as f:
            f.write(text)
        status["sources"][name] = {"ok": True, "bytes": len(body), "s": round(time.time() - t0, 1)}
        return json.loads(text)
    except Exception as e:
        status["sources"][name] = {"ok": False, "error": str(e)[:200], "url": url}
        return None

# Taipower real-time generation
get("taipower", "https://service.taipower.com.tw/data/opendata/apply/file/d006001/001.json")
# WRA reservoirs and rivers (candidate endpoints; failures are recorded)
get("wra_reservoir_now", "https://opendata.wra.gov.tw/Service/OpenData.aspx?format=json&id=1602CA19-B224-4CC3-AA31-11B9DB3BD04F")
get("wra_reservoir_info", "https://opendata.wra.gov.tw/Service/OpenData.aspx?format=json&id=708CF5B7-7D17-44DE-B2D0-87F5EBC4E3C0")
get("wra_river_now", "https://opendata.wra.gov.tw/Service/OpenData.aspx?format=json&id=2D09DB8B-6A1B-485E-88B5-923A462F475C")
get("wra_river_stations", "https://opendata.wra.gov.tw/Service/OpenData.aspx?format=json&id=E1CA3F82-E0F4-4A8B-AF67-5B7DB78D3F94")
get("fhy_reservoir", "https://fhy.wra.gov.tw/WraApi/v1/Reservoir/RealTimeInfo")
get("fhy_reservoir_station", "https://fhy.wra.gov.tw/WraApi/v1/Reservoir/Station")
# Aircraft (adsb.lol community feed), three overlapping 250 nm circles
ac = {}
for i, (la, lo) in enumerate([(25.0, 121.5), (22.8, 120.6), (24.0, 119.3)]):
    d = get("adsb_%d" % i, "https://api.adsb.lol/v2/point/%s/%s/250" % (la, lo))
    for a in (d or {}).get("ac", []):
        if a.get("lat") is not None and a.get("lon") is not None:
            ac[a.get("hex")] = {k: a.get(k) for k in ("hex", "flight", "r", "t", "lat", "lon", "alt_baro", "gs", "track", "squawk")}
for i in range(3):
    try: os.remove(os.path.join(OUT, "adsb_%d.json" % i))
    except OSError: pass
with open(os.path.join(OUT, "aircraft.json"), "w") as f:
    json.dump({"now": int(time.time()), "ac": list(ac.values())}, f, separators=(",", ":"))
status["aircraft_count"] = len(ac)

with open(os.path.join(OUT, "status.json"), "w") as f:
    json.dump(status, f, indent=1)
print(json.dumps(status, indent=1))
