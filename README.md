# Taiwan Live

A live map of Taiwan: TSMC sites, PLA activity reported by the Ministry of National Defense, and (coming) trains, MRT and news.

This is step 1 of the build: the map, TSMC pins and the sortie panel. It's a static page served by GitHub Pages.

## Data

- `data/tsmc.json`: TSMC fab and packaging sites (approximate locations).
- `data/sorties.json`: daily MND reports. Each entry looks like
  `{"date": "2026-12-12", "aircraft": 0, "ships": 0, "crossed_median": 0, "official_ships": 0}`.

## Live trains map (data in `trains/data/`)

All layers share one map on the home page (TSMC, PLA activity, trains), each with its own toggle. Every train in Taiwan moves: Taiwan Railway, THSR, and the Taipei, New Taipei, Taoyuan, Taichung and Kaohsiung metros. Hover or tap a train for its route and next stop, tap a station for departures, and replay the day at up to 600×.

- TRA and THSR trains are placed from the official daily timetable (`trains/data/tt/`, one file per day; `tra.json`/`thsr.json` are the fallback).
- Metro trains run on TDX published frequencies and station-to-station times, so their positions are estimates.
- **Live delays:** click *Live delays…* and enter a free TDX key (tdx.transportdata.tw). TRA trains then shift by their reported delay, refreshed every 2 minutes. The key stays in your browser.
- Track geometry © OpenStreetMap contributors and TDX. Sources for every file are in `trains/data/SOURCES.md`.

Timetables currently cover 2026-12-10 to 2026-12-23 and need refreshing after that.

## Roadmap

1. Map, TSMC pins and sortie panel ✓
2. Live trains map ✓
3. Daily timetable refresh with GitHub Actions
4. News pinned to places

## Map layers

Toggle buttons on the top right: Railway, High speed, Metro, TSMC, PLA activity. Trains are solid-color dots. Zoom in close and each train becomes a 3D model matched to its type (high-speed, tilting express, EMU3000, loco-hauled express, commuter EMU, metro, light rail). The 3D models use three.js from a CDN.

## Extra layers (second row of toggles, all off by default, each loads only when switched on)

| Layer | Source | How it gets to the page |
|---|---|---|
| Earthquakes | USGS (M3+, last 30 days) | Direct from the browser |
| Air quality, Weather | Open-Meteo (model/current data for 22 cities) | Direct from the browser |
| Rain radar | RainViewer tiles | Direct from the browser |
| YouBike | YouBike official station JSON | Direct from the browser (about 6 MB) |
| Aircraft | adsb.lol community feed | `live-data` workflow writes `aircraft.json` to the `live-data` branch every ~10 min |
| Power grid | Taipower open data | Same workflow, `taipower.json` |
| Stores (static) | OpenStreetMap via Overpass | One-off `stores-snapshot` workflow writes `data/stores.json` |

Not included: CWA earthquakes/rainfall/typhoons and MOENV air quality (need an API key), WRA reservoirs and river gauges (the server resets connections from GitHub and blocks browsers), bus positions, freeway CCTV and ship AIS (need a TDX key or an AIS key).
