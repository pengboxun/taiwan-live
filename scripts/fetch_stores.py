#!/usr/bin/env python3
"""Download convenience-store locations from OpenStreetMap (Overpass) into data/stores.json.
Static snapshot: community-mapped, so counts are incomplete. Run from GitHub Actions."""
import json, re, sys, time, urllib.parse, urllib.request

BRANDS = {
    "7-Eleven": re.compile(r"7-?eleven|統一超商|7-?11", re.I),
    "FamilyMart": re.compile(r"family ?mart|全家", re.I),
    "Hi-Life": re.compile(r"hi-?life|萊爾富", re.I),
}
# One query per tile keeps each Overpass request small.
TILES = ["21.8,119.2,22.7,122.1", "22.7,119.2,23.4,122.1", "23.4,119.2,24.0,122.1", "24.0,119.2,24.5,122.1",
         "24.5,119.2,25.0,122.1", "25.0,119.2,25.45,122.1", "26.0,119.8,26.4,120.6"]
MIRRORS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter",
           "https://overpass.private.coffee/api/interpreter"]

def query(q):
    for rnd in range(3):
        for url in MIRRORS:
            try:
                req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(),
                                             headers={"User-Agent": "taiwan-live-data-fetch/1.0"})
                with urllib.request.urlopen(req, timeout=200) as r:
                    text = r.read().decode("utf-8", "replace")
                d = json.loads(text)
                if "elements" not in d or "timed out" in str(d.get("remark", "")):
                    raise ValueError("incomplete: " + str(d.get("remark", ""))[:100])
                return d
            except Exception as e:
                print("retry", url, str(e)[:150], file=sys.stderr, flush=True)
                time.sleep(10)
    return None

stores = {b: set() for b in BRANDS}
failed = []
for bb in TILES:
    d = query('[out:json][timeout:150];nwr["shop"="convenience"](%s);out center tags qt;' % bb)
    if d is None:
        failed.append(bb); continue
    n = 0
    for el in d["elements"]:
        t = el.get("tags", {})
        text = " ".join(t.get(k, "") for k in ("brand", "name", "brand:en", "name:en", "name:zh", "operator"))
        for b, rx in BRANDS.items():
            if rx.search(text):
                la = el.get("lat") if "lat" in el else (el.get("center") or {}).get("lat")
                lo = el.get("lon") if "lon" in el else (el.get("center") or {}).get("lon")
                if la is not None and lo is not None:
                    stores[b].add((round(la, 4), round(lo, 4))); n += 1
                break
    print(bb, len(d["elements"]), "convenience;", n, "matched", flush=True)
    time.sleep(8)

if failed:
    print("failed tiles:", failed, file=sys.stderr)
if sum(len(v) for v in stores.values()) == 0:
    sys.exit("no stores fetched")
with open("data/stores.json", "w", encoding="utf-8") as f:
    json.dump({"source": "OpenStreetMap contributors (ODbL), via Overpass API",
               "fetched": time.strftime("%Y-%m-%d", time.gmtime()),
               "note": "Static snapshot of community-mapped stores. Not live and not complete."
                       + (" Some map tiles failed to download." if failed else ""),
               "stores": {k: [list(p) for p in sorted(v)] for k, v in stores.items()}}, f, separators=(",", ":"))
print({k: len(v) for k, v in stores.items()})
