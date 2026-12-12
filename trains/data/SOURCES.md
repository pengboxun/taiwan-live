
## Timetable (agent: timetable) — data/tra.json, data/thsr.json

Service date: 2026-12-16 (Wednesday). Raw-day timetables, not synthesized; no trains added or removed.

### TRA (data/tra.json, 907 trains)
- Timetable: TRA official Open Data (ODS) daily timetable JSON for 2026-12-16 (ODS UpdateTime 2026-12-07 17:09:54), originally from
  https://ods.railway.gov.tw/tra-ods-web/ods/download/dataResource/railway_schedule/JSON/list, as committed in
  https://raw.githubusercontent.com/siriushsu/taiwan-rail-live/HEAD/data/tra_schedule.json (14-day union 2026-12-10..12-23; `dates["2026-12-16"]` index list used). That file keeps every ODS TimeInfo row (0 stops dropped per its source_notes), with times in seconds and past-midnight +86400 already applied.
- Station name -> TDX StationID: https://raw.githubusercontent.com/siriushsu/taiwan-rail-live/HEAD/data/tra_station_info.json (TDX v3 Rail/TRA/Station). Cross-checked against TDX Rail/TRA/Station in https://raw.githubusercontent.com/ChocomintTW/TDX-Analysis/HEAD/src/main/resources/tdx/TRA/Station.json: 0 conflicts, 0 unmapped names.
- Verification: raw ODS JSON with station codes for 2026-11-10 (44 trains, fixture) at https://raw.githubusercontent.com/JayPengX/Orbit-Core/HEAD/tests/fixtures/tra-ods-2026-11-10/ods.json — all 44 trains match our station-code sequence and departure times exactly.
- Classes: from ODS CarClass names (devDoc table in the siriushsu script): 太 -> Taroko, 普 -> Puyuma, 3000 -> EMU3000, other 自強 -> Tze-Chiang Limited Express (incl. unlisted code 110K, inferred as 自強 by that repo), 莒光 -> Chu-Kuang Express, 區間快 -> Fast Local Train, 區間車 -> Local Train, (專)/(商專) charter/special -> Special. Original ODS class name kept in field "car".

### THSR (data/thsr.json, 149 trains)
- Timetable: TDX v2 Rail/THSR/DailyTimetable/TrainDate/2026-12-16 (fetched 2026-12-10T00:34Z), as committed in
  https://raw.githubusercontent.com/siriushsu/taiwan-rail-live/HEAD/scripts/seo_data/thsr_timetable.json (times to the minute).
- Station ids: TDX THSR Station (0990 Nangang ... 1070 Zuoying) from https://raw.githubusercontent.com/ChocomintTW/TDX-Analysis/HEAD/src/main/resources/tdx/THSR/Station.json.
- "days" (Mon..Sun) is derived, not an official field: 1 where an identical train definition appears in that repo's daily index for 2026-12-14..2026-12-20.

### Per-day files (data/tt/)
- data/tt/tra_YYYY-MM-DD.json and data/tt/thsr_YYYY-MM-DD.json for 2026-12-10..2026-12-23 (14 days each), built by work/tt/scripts/perday.py from the same two siriushsu files, using each file's `dates[YYYY-MM-DD]` index list. They use the same station mapping and class rules as above. THSR per-day files have no "days" field. data/tt/index.json lists the dates.

## Geo (agent: geo) — data/land.json, data/stations_tra_thsr.json, data/lines_tra_thsr.json

Build scripts: work/geo/build.py (+ geoutil.py), check: work/geo/validate.py, land: work/geo/topo2geo.cjs + mapshaper.

### land.json
- npm `taiwan-atlas@2021.9.20` (MIT; pre-built TopoJSON from Ministry of the Interior county boundaries), file counties-10t.json, 22 counties/cities incl. Penghu, Kinmen, Lienchiang (Matsu), Green/Orchid Islands (in Taitung).
- Converted with npm `topojson-client`, simplified with npm `mapshaper` (`-simplify 65% keep-shapes`, precision 1e-5). Properties name_en (COUNTYENG), name_zh (COUNTYNAME, uses 台 not 臺 as in source).

### Track geometry + station points (TRA lines, THSR)
- OpenStreetMap-derived per-line GeoJSON (© OpenStreetMap contributors, ODbL) from https://github.com/HaKexva/public_transportation_map (branch main), files
  https://raw.githubusercontent.com/HaKexva/public_transportation_map/main/public/geojson/tra/{western_trunk_north,mountain_line,sea_line,chengzhui_line,western_trunk_south,pingtung_line,south_link,taidong_line,beihui_line,yilan_line,pingxi_line,shenao_line,neiwan_line,liujia_line,jiji_line,shalun_line}.geojson and .../hsr/taiwan_hsr.geojson (manifest public/geojson/routes.json). That repo has no LICENSE file; the geometry itself is OSM (ODbL) per its README.
- Paths: the "route" LineString of each file, clipped to first..last station, oriented in station order, Douglas-Peucker simplified at 20 m. Pingxi (start, 279 m) and Chengzhui (end, 256 m) were extended along the Yilan / Coast line track geometry to reach 三貂嶺 / 追分.
- Station order = order of station projection along the track geometry (fixes source list order 竹北-新竹-北新竹 -> 竹北-北新竹-新竹).
- Station coordinates = OSM points from the same files, except 山里 6010, 鹿野 6020, 瑞源 6030, 瑞和 6040, 關山 6050 (source points 0.3–7 km off the track; replaced by data.gov.tw gps) and 水里 3435 (missing from source; data.gov.tw gps).

### TRA station codes / names
- TRA station basic data (data.gov.tw 車站基本資料集: 4-digit stationCode, zh/en names, gps), as committed in https://raw.githubusercontent.com/Taiwan-Railway-Route-Planner/TRATimetableData/master/車站基本資料集.json . zh/en names taken from here when available (1001 臺北-環島 pseudo-station dropped).
- Cross-checked against TDX Rail/TRA/Station (2024-02-14) https://raw.githubusercontent.com/ChocomintTW/TDX-Analysis/HEAD/src/main/resources/tdx/TRA/Station.json: all codes match, all positions within 300 m.
- 平鎮 TRA-1105 (opened Oct 2026, temporary station) position from TDX-derived https://raw.githubusercontent.com/siriushsu/taiwan-rail-live/HEAD/data/tra_station_info.json ; English name "Pingzhen" (Railway Bureau / news).
- Excluded: 枋野 5170 (signal station), 花蓮港 / 一號碼頭 (freight port lines), 南方小站 5998 / 潮州基地 5999 (depot pseudo-stations).

### THSR station ids
- TDX THSR StationIDs (0990 南港 … 1070 左營) from npm `tdx-taiwan@0.19.0` (dist/index.d.ts ThsrStationId) and npm `@physictim/mcp-server-thsrc@0.2.5` README; consistent with the timetable agent's TDX THSR Station.json. Coordinates: OSM points from taiwan_hsr.geojson above.

## Metro (agent: metro) — data/stations_metro.json, data/lines_metro.json, data/metro_service.json

Build: `python3 -I work/metro/scripts/build.py` (stations + lines), `python3 -I work/metro/scripts/service.py` (service), check: `python3 -I work/metro/scripts/validate.py`.
All raw files are TDX (MOTC Transport Data eXchange) API dumps committed to public GitHub repos (the TDX host itself is blocked here). Commit hashes are the clones used.

### Stations (288; ids `<SYS>-<TDX StationID>`, Circular line Y filed under TRTC as the contract says)
- TDX v2 Rail/Metro/Station dumps of 2026-11-02/03 (TRTC incl. R01 廣慈/奉天宮, NTMC incl. Sanying LB01–LB12 and Circular Y07–Y20, NTDLRT, NTALRT, TYMC, TMRT) and 2026-10-23 (KRTC, KLRT):
  https://github.com/taitaiwu/python (commit fc28b2a) `GIS_Programming/data/raw/tdx/metro_{TRTC,NTMC,NTDLRT,NTALRT,TYMC}_20261103.json`, `metro_TMRT_20261102.json`, `GIS_Programming/data/raw/tdx_rail_20261023/metro_{KRTC,KLRT}.json`
- Station order: TDX Rail/Metro/StationOfLine (all operators), mirrored at https://github.com/ridemountainpig/tw-metro-typing (commit dc4864d) `data/metro/*-station-of-line.json`. Sanying order LB01→LB12 (TDX ids; matches OSM relation 5341250 and the order in siriushsu/taiwan-rail-live sanying.json).

### Line geometry
- TDX Rail/Metro/Shape dumps in https://github.com/ianlkl11234s/mini-taiwan-learning-project (commit 89b231e):
  `data/tdx_metro_test/metro_shape_TRTC_20251231.json` (BL, BR, G, O, R), `data/tdx_ntmc/shape.json` (Y), `data/tdx_tymc/shape.json` (A),
  `data/tdx_danhai_lrt/shape_NTDLRT_20251231.json`, `data/tdx_ankeng_lrt/shape_NTALRT_20251231.json`, `data/raw/krtc/krtc_shape.json` (R, O; 2026-01),
  `data/tdx_klrt/klrt_shape.json` (C), `data/raw/tmrt/tmrt_shape.json` (G).
  The MULTILINESTRING parts were joined into a graph (part endpoints joined to the nearest point of another part if within 60 m). Each station pair was routed by shortest path, then simplified with RDP at 2.5 m.
- R01→R02 (Xinyi east extension, opened 2026-08-30): the TDX R shape does not include it yet. This piece is the OSM-derived shape in https://github.com/siriushsu/taiwan-rail-live (commit ee646e7) `data/trtc.json` line R.
- Sanying LB: shape from siriushsu/taiwan-rail-live `data/sanying.json` (that file says TDX NTMC shape fetched 2026-09-27).
- Colors: TRTC lines and branches from railmapgen/rmg-palette `public/resources/palettes/taipei.json` (BR #C48C31, R #E3002C, Xinbeitou #FD92A3, G #008659, Xiaobitan #CFDB00, O #F8B61C, BL #0070BD). The TDX LineColor field is used for Y #FEDB00, Airport #8246AF, Danhai #FF2A00 (TDX has one color for both Danhai routes), Ankeng #9E925E and Taichung #84BD00 (twmt `*-line.json`). Kaohsiung (no TDX color) and Sanying come from rmg-palette `kaohsiung.json` and `newtaipei.json`.

### Service (metro_service.json)
- run (s between adjacent stations) comes from TDX S2STravelTime: TRTC/BR `data/tdx_metro_test/metro_s2s_travel_time_{TRTC,BR}_20251231.json`, Y `data/tdx_ntmc/s2straveltime.json`, TYMC `data/tdx_tymc/s2straveltime.json` (commuter OD matrix; run includes dwell), TMRT `data/raw/tmrt/tmrt_s2s_travel_time.json`, KRTC `data/raw/krtc/krtc_s2s_travel_time.json` (minute resolution), KLRT `data/tdx_klrt/klrt_s2s_travel_time.json` (OD matrix, minute resolution, run includes dwell). All files are in mini-taiwan-learning-project.
  dwell is the median TDX StopTime. TMRT StopTime is 0 in the 2026 dump, so its dwell comes from the older TDX travel-time data in https://github.com/melixyen/rocptx `src/datax/tmrt.line.json`.
- Danhai and Ankeng have no S2S data, so run is the median per-train time difference from the TDX StationTimeTable (`run_includes_dwell:true`). The R01–R02 run uses the same method minus the line's typical dwell.
- Sanying run: TDX S2S (2026-09) as carried in siriushsu/taiwan-rail-live `data/sanying.json` segs. approx:true.
- first/last/headway: computed from per-train weekday timetables in siriushsu/taiwan-rail-live `data/{trtc,tymc,krtc,ntdlrt,ntalrt}_times.json`. Per its source_notes, these are TDX StationTimeTable fetched 2026-09/10.
  first/last = first and last weekday departure from the line's first station (rev_* = from its last station). headway = median gap per hour at the busiest station (`headway_at`), rounded to 30 s, with equal hours merged.
- BR (Wenhu) has no per-train TDX timetable, so it uses TDX Metro Frequency BR-1 weekday (mean of min/max) and TDX FirstLastTimetable (`data/tdx_metro_test/metro_{frequency,first_last}_BR_20251231.json`).
- TMRT and Sanying publish no per-train timetable. For them, siriushsu's synthesized timetables were used (built from the TDX Frequency 2026-11 and the NTMC notice, respectively), approx:true.
- Sanying opening and official headways: udn https://udn.com/news/story/7323/9590253 (opened 2026-06-30; 06:00–24:00; peak 6 / off-peak 8 min; ~30 min end to end). R01 opening: CNA https://cna.com.tw/news/ahel/202608300170.aspx (2026-08-30).
