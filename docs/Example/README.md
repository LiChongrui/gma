---
title: Example
date: 2026-12-23
---

Each case is a complete script together with what one run puts out: the figure it draws, or for the two cases that only read and write, the numbers it prints. Run the file once and the same result comes back. Everything is drawn from Luoyang and Henan data in the author project folder, never from the bundled sample data.

The cases follow the structure of the package: one group per module, and inside a module one group per submodule, so every submodule of the library carries a case of its own.

The compass, scale bar and marker shapes are not cases of their own: tune them in the [Style lab](/docs/Example/style_lab.html) and copy the constructor line into a script.

## gio · reading and checking data

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/open_any.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><span style="display:block;min-height:170px;box-sizing:border-box;padding:14px 14px 12px;background:#F6F8FA;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11px;line-height:1.7;color:#3B4252;white-space:pre;overflow:hidden;border-bottom:1px solid #E3E6EC;">luoyang.gpkg          GPKG - Vector     layers 1  datasets []
modis_red_raw.tif     GTiff - Raster    layers 0  datasets ['modis_red_raw']
luoyang_climate.csv   CSV - Vector      layers 1  datasets []
boundary   1 feature, 5 fields, WGS 84
red stack  (3, 197, 251), Float32, cell 0.0084 deg
round trip same values True, corner drift 1.3e-12 m</span><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">gio</span>&nbsp;&nbsp;One call for any file</span></a>
<a href="/docs/Example/raster_frame.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/raster_frame.png" alt="A raster in a frame" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">gio</span>&nbsp;&nbsp;A raster in a frame</span></a>
</div>

## etools · terrain and raster maths

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/file_surgery.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><span style="display:block;min-height:170px;box-sizing:border-box;padding:14px 14px 12px;background:#F6F8FA;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11px;line-height:1.7;color:#3B4252;white-space:pre;overflow:hidden;border-bottom:1px solid #E3E6EC;">warped     (3, 732, 779), cell 250 m, sheet 195 x 183 km, Albers_Conic_Equal_Area
merged     15 features, 34 fields, WGS 84
features   1 + 14 = 15, same as the parts True
square     250.0 x 250.0 m, difference 0.0e+00 m</span><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;Two layers rebuilt</span></a>
<a href="/docs/Example/luoyang_terrain.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/luoyang_terrain.png" alt="Luoyang relief" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;Luoyang relief</span></a>
<a href="/docs/Example/terrain_derivatives.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/terrain_derivatives.png" alt="Terrain toolbox" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;Terrain toolbox</span></a>
<a href="/docs/Example/county_relief.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/county_relief.png" alt="Relief by county" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;Relief by county</span></a>
<a href="/docs/Example/terrain_profile.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/terrain_profile.png" alt="A relief profile" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;A relief profile</span></a>
</div>

## rsvi · spectral indices

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/luoyang_ndvi.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/luoyang_ndvi.png" alt="Cloud screening on NDVI" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">rsvi</span>&nbsp;&nbsp;Cloud screening on NDVI</span></a>
<a href="/docs/Example/spectral_suite.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/spectral_suite.png" alt="Four spectral indices" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">rsvi</span>&nbsp;&nbsp;Four spectral indices</span></a>
<a href="/docs/Example/spectral_extra.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/spectral_extra.png" alt="GI, BRI and CIGreen" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">rsvi</span>&nbsp;&nbsp;GI, BRI and CIGreen</span></a>
</div>

## crs · coordinate systems

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/luoyang_projections.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/luoyang_projections.png" alt="Three projections" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">crs</span>&nbsp;&nbsp;Three projections</span></a>
<a href="/docs/Example/distance_cost.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/distance_cost.png" alt="Distance in a wrong frame" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">crs</span>&nbsp;&nbsp;Distance in a wrong frame</span></a>
</div>

## smc · statistics and interpolation

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">extraction · values out of a grid</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/zonal_statistics.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/zonal_statistics.png" alt="Zonal statistics" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">extraction</span>&nbsp;&nbsp;Zonal statistics</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">interp · gauges to a surface</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/surface_interpolation.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/surface_interpolation.png" alt="Gauges to a surface" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">interp</span>&nbsp;&nbsp;Gauges to a surface</span></a>
<a href="/docs/Example/interp_scored.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/interp_scored.png" alt="Seven interpolators scored" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">interp</span>&nbsp;&nbsp;Seven interpolators scored</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">query · area, distance, reference frames</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/spatial_query.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/spatial_query.png" alt="Area and distance" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">query</span>&nbsp;&nbsp;Area and distance</span></a>
</div>

## climet · climate indices

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">astronomy</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/astronomical_radiation.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/astronomical_radiation.png" alt="Astronomical radiation" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">astronomy</span>&nbsp;&nbsp;Astronomical radiation</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">diagnosis</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/trend_diagnosis.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/trend_diagnosis.png" alt="Trend diagnosis" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">diagnosis</span>&nbsp;&nbsp;Trend diagnosis</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">et0 · reference evapotranspiration</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/climet_et0.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/climet_et0.png" alt="ET0, two ways" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">et0</span>&nbsp;&nbsp;ET0, two ways</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">index · drought indices</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/climet_index.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/climet_index.png" alt="SPI and SPEI" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">index</span>&nbsp;&nbsp;SPI and SPEI</span></a>
<a href="/docs/Example/palmer_drought.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/palmer_drought.png" alt="Palmer indices and SPEI" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">index</span>&nbsp;&nbsp;Palmer indices and SPEI</span></a>
</div>

## math · numeric maths

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">smooth</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/smooth_series.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/smooth_series.png" alt="Fill, then smooth" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">smooth</span>&nbsp;&nbsp;Fill, then smooth</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">stretch</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/stretch_compare.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/stretch_compare.png" alt="Four stretches" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">stretch</span>&nbsp;&nbsp;Four stretches</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">correction</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/gamma_scene.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/gamma_scene.png" alt="Tone correction" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">correction</span>&nbsp;&nbsp;Tone correction</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">kernel</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/aggregate_grid.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/aggregate_grid.png" alt="Aggregating a DEM" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">kernel</span>&nbsp;&nbsp;Aggregating a DEM</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">prepro</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/fill_gaps.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/fill_gaps.png" alt="Filling gaps" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">prepro</span>&nbsp;&nbsp;Filling gaps</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">evaluation</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/model_skill.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/model_skill.png" alt="Scoring two smoothers" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">evaluation</span>&nbsp;&nbsp;Scoring two smoothers</span></a>
</div>

## driver · drivers

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/station_quality.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/station_quality.png" alt="Station quality control" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">driver</span>&nbsp;&nbsp;Station quality control</span></a>
</div>

## carto · maps and layout

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">plot · map frames</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/sui_tang_layout.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/sui_tang_layout.png" alt="The five capitals" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">plot</span>&nbsp;&nbsp;The five capitals</span></a>
<a href="/docs/Example/rivers_over_relief.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/rivers_over_relief.png" alt="Rivers over the relief" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">plot</span>&nbsp;&nbsp;Rivers over the relief</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">inres · built-in layers</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/world_locator.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/world_locator.png" alt="Built-in layers" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">inres</span>&nbsp;&nbsp;Built-in layers</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">appearance · compass and scale bar</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/furniture_gallery.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/furniture_gallery.png" alt="Compass and scale bar" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">appearance</span>&nbsp;&nbsp;Compass and scale bar</span></a>
</div>

---

Scripts live in `examples/`, figures in `examples/figures/`. Rebuild this page and the card images with `python examples/build_pages.py`.
