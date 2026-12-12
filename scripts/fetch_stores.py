#!/usr/bin/env python3
"""Download convenience-store locations from OpenStreetMap (Overpass) into data/stores.json.
Static snapshot: community-mapped, so counts are incomplete. Run from GitHub Actions."""
import json, sys, time, urllib.parse, urllib.request

BRANDS = {
    "7-Eleven": r"7-?eleven|統一超商|7-?11",
    "FamilyMart": r"family ?mart|全家",
    "Hi-Life": r"hi-?life|萊爾富",
}
BBOXES = ["21.8,119.2,25.4,122.1", "24.2,118.1,24.7,118.7", "26.0,119.8,26.4,120.6"]
MIRRORS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter",
           "https://overpass.private.coffee/api/interpreter"]

def query(q):
    last = None
    for url in MIRRORS:
        for attempt in range(2):
            try:
                req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(),
                                             headers={"User-Agent": "taiwan-live-data-fetch/1.0"})
                with urllib.request.urlopen(req, timeout=180) as r:
                    return json.load(r)
            except Exception as e:
                last = e
                print("retry", url, e, file=sys.stderr)
                time.sleep(5)
    raise last

out, summary = {}, {}
for name, rx in BRANDS.items():
    pts = set()
    for bb in BBOXES:
        q = ('[out:json][timeout:150];(nwr["shop"="convenience"]["brand"~"%s",i](%s);'
             'nwr["shop"="convenience"]["name"~"%s",i](%s););out center qt;') % (rx, bb, rx, bb)
        for el in query(q).get("elements", []):
            la = el.get("lat") if "lat" in el else (el.get("center") or {}).get("lat")
            lo = el.get("lon") if "lon" in el else (el.get("center") or {}).get("lon")
            if la is not None and lo is not None:
                pts.add((round(la, 4), round(lo, 4)))
    out[name] = sorted(pts)
    summary[name] = len(pts)
    print(name, len(pts))

with open("data/stores.json", "w", encoding="utf-8") as f:
    json.dump({"source": "OpenStreetMap contributors (ODbL), via Overpass API",
               "fetched": time.strftime("%Y-%m-%d", time.gmtime()),
               "note": "Static snapshot of community-mapped stores. Not live and not complete.",
               "counts": summary,
               "stores": {k: [[a, b] for a, b in v] for k, v in out.items()}}, f, separators=(",", ":"))
