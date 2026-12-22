---
title: Example
date: 2026-12-22
---

Each card below is a complete, runnable script together with the figure it draws:
open a page, read the code, run it once and the map comes back unchanged.

The three decoration catalogs (compass, scale bar, marker shapes) are best read
next to the [Style lab](/docs/Example/style_lab.html): tune the parameters in the lab, then copy
the constructor line from the example.

## Frames and layers

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/china_overview.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/china_overview.png" alt="China overview" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">China overview</span></a>
<a href="/docs/Example/world_layers.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/world_layers.png" alt="World layers" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">World layers</span></a>
</div>

## Decorations

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/compass_catalog.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/compass_catalog.png" alt="Compass catalog" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Compass catalog</span></a>
<a href="/docs/Example/scalebar_catalog.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/scalebar_catalog.png" alt="Scale bar catalog" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Scale bar catalog</span></a>
<a href="/docs/Example/marker_catalog.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/marker_catalog.png" alt="Marker catalog" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Marker catalog</span></a>
</div>

## Workflows

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/zonal_elevation.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/zonal_elevation.png" alt="Zonal statistics to a map" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Zonal statistics to a map</span></a>
<a href="/docs/Example/interpolate_rainfall.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/interpolate_rainfall.png" alt="Rain gauges to a surface" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Rain gauges to a surface</span></a>
<a href="/docs/Example/ndvi_map.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/ndvi_map.png" alt="NDVI from a band stack" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">NDVI from a band stack</span></a>
</div>

---

All scripts live in the `examples/` directory. Run a single example with
`python examples/<name>.py`, and rebuild the card images with
`python examples/make_thumbs.py`.
