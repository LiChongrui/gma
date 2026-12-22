---
title: Example
date: 2026-12-23
---

Each case is a complete script together with the figure it draws: run the file once and the same image comes back. Everything is drawn from Luoyang and Henan data in the author project folder, never from the bundled sample data.

The cases follow the structure of the package: one group per module, and inside a module one group per submodule, so every submodule of the library carries a case of its own.

The compass, scale bar and marker shapes are not cases of their own: tune them in the [Style lab](/docs/Example/style_lab.html) and copy the constructor line into a script.

## gio · reading and checking data

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/raster_frame.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/raster_frame.png" alt="A raster in its frame" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">gio</span>&nbsp;&nbsp;A raster in its frame</span></a>
</div>

## etools · terrain and raster maths

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/luoyang_terrain.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/luoyang_terrain.png" alt="Luoyang relief in an Albers frame" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;Luoyang relief in an Albers frame</span></a>
<a href="/docs/Example/terrain_derivatives.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/terrain_derivatives.png" alt="The whole terrain toolbox" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;The whole terrain toolbox</span></a>
<a href="/docs/Example/county_relief.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/county_relief.png" alt="Relief by county" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;Relief by county</span></a>
<a href="/docs/Example/terrain_profile.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/terrain_profile.png" alt="A profile across the relief" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">etools</span>&nbsp;&nbsp;A profile across the relief</span></a>
</div>

## rsvi · spectral indices

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/luoyang_ndvi.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/luoyang_ndvi.png" alt="Screening clouds out of an NDVI composite" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">rsvi</span>&nbsp;&nbsp;Screening clouds out of an NDVI composite</span></a>
<a href="/docs/Example/spectral_suite.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/spectral_suite.png" alt="Four indices from one composite" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">rsvi</span>&nbsp;&nbsp;Four indices from one composite</span></a>
</div>

## crs · coordinate systems

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/luoyang_projections.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/luoyang_projections.png" alt="One layer, three projections" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">crs</span>&nbsp;&nbsp;One layer, three projections</span></a>
<a href="/docs/Example/distance_cost.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/distance_cost.png" alt="Distance under the wrong frame" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">crs</span>&nbsp;&nbsp;Distance under the wrong frame</span></a>
</div>

## smc · statistics and interpolation

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">extraction · values out of a grid</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/zonal_statistics.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/zonal_statistics.png" alt="Zonal statistics to a map" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">extraction</span>&nbsp;&nbsp;Zonal statistics to a map</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">interp · gauges to a surface</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/surface_interpolation.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/surface_interpolation.png" alt="Gauges to a surface" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">interp</span>&nbsp;&nbsp;Gauges to a surface</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">query · area, distance, reference frames</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/spatial_query.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/spatial_query.png" alt="Area, distance, reference frame" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">query</span>&nbsp;&nbsp;Area, distance, reference frame</span></a>
</div>

## climet · climate indices

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">astronomy</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/astronomical_radiation.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/astronomical_radiation.png" alt="Astronomical radiation" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">astronomy</span>&nbsp;&nbsp;Astronomical radiation</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">diagnosis</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/trend_diagnosis.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/trend_diagnosis.png" alt="Trend diagnosis on a series" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">diagnosis</span>&nbsp;&nbsp;Trend diagnosis on a series</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">et0 · reference evapotranspiration</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/climet_et0.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/climet_et0.png" alt="Reference evapotranspiration, two ways" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">et0</span>&nbsp;&nbsp;Reference evapotranspiration, two ways</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">index · drought indices</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/climet_index.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/climet_index.png" alt="Drought indices of the Luoyang record" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">index</span>&nbsp;&nbsp;Drought indices of the Luoyang record</span></a>
</div>

## math · numeric maths

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">smooth</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/smooth_series.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/smooth_series.png" alt="Smoothing a monthly series" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">smooth</span>&nbsp;&nbsp;Smoothing a monthly series</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">stretch</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/stretch_compare.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/stretch_compare.png" alt="Four ways to stretch one band" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">stretch</span>&nbsp;&nbsp;Four ways to stretch one band</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">correction</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/gamma_scene.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/gamma_scene.png" alt="Correcting the tone of one band" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">correction</span>&nbsp;&nbsp;Correcting the tone of one band</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">kernel</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/aggregate_grid.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/aggregate_grid.png" alt="Aggregating a DEM tenfold" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">kernel</span>&nbsp;&nbsp;Aggregating a DEM tenfold</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">prepro</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/fill_gaps.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/fill_gaps.png" alt="Closing the unsampled months" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">prepro</span>&nbsp;&nbsp;Closing the unsampled months</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">evaluation</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/model_skill.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/model_skill.png" alt="Scoring two smoothers" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">evaluation</span>&nbsp;&nbsp;Scoring two smoothers</span></a>
</div>

## driver · drivers

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/station_quality.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/station_quality.png" alt="Quality control on a station table" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">driver</span>&nbsp;&nbsp;Quality control on a station table</span></a>
</div>

## carto · maps and layout

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">plot · map frames</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/sui_tang_layout.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/sui_tang_layout.png" alt="A poster map of the capitals" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">plot</span>&nbsp;&nbsp;A poster map of the capitals</span></a>
<a href="/docs/Example/rivers_over_relief.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/rivers_over_relief.png" alt="Rivers over the relief" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">plot</span>&nbsp;&nbsp;Rivers over the relief</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">inres · built-in layers</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/world_locator.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/world_locator.png" alt="The built-in layers of inres" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">inres</span>&nbsp;&nbsp;The built-in layers of inres</span></a>
</div>

<p style="margin:20px 0 4px;font-size:13px;letter-spacing:.04em;color:#6B7280;">appearance · compass and scale bar</p>

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/furniture_gallery.html" style="display:block;align-self:start;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;"><img src="/example/furniture_gallery.png" alt="Every compass, every scale bar" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:inherit;"><span style="display:inline-block;padding:1px 7px;border-radius:9px;background:#EEF2F7;color:#4A5568;font-size:11px;letter-spacing:.02em;">appearance</span>&nbsp;&nbsp;Every compass, every scale bar</span></a>
</div>

---

Scripts live in `examples/`, figures in `examples/figures/`. Rebuild this page and the card images with `python examples/build_pages.py`.
