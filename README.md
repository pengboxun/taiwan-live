# Taiwan Live

A live map of Taiwan: TSMC sites, PLA activity reported by the Ministry of National Defense, and (coming) trains, MRT and news.

This is step 1 of the build: the map, TSMC pins and the sortie panel. It's a static page served by GitHub Pages.

## Data

- `data/tsmc.json`: TSMC fab and packaging sites (approximate locations).
- `data/sorties.json`: daily MND reports. Each entry looks like
  `{"date": "2026-12-12", "aircraft": 0, "ships": 0, "crossed_median": 0, "official_ships": 0}`.

## Roadmap

1. Map, TSMC pins and sortie panel (this)
2. TRA trains with hover details (TDX API)
3. THSR and one MRT line
4. News pinned to places
