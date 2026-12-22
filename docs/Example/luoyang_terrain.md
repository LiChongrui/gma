---
title: "Luoyang: relief and hypsometry"
date: 2026-12-22
---

Hillshade multiplied into elevation bands, and the share of land that sits in each band.

<img src="/example/luoyang_terrain.png" alt="Luoyang: relief and hypsometry"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

ALOS 12.5 m DEM of Henan, Luoyang prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Terrain of Luoyang: relief, elevation bands and how much land sits in each.

The DEM is the 12.5 m ALOS tile of Henan, cut down to the prefecture window by
prepare_data.py; the boundary is the city outline of the same project folder.

Run: python examples/luoyang_terrain.py
Out: examples/figures/luoyang_terrain.png
     examples/output/luoyang_hillshade.tif
     examples/output/luoyang_slope.tif
     examples/output/luoyang_elevation_area.csv
     examples/output/luoyang_slope_area.csv
"""

import os
import _style
import matplotlib.pyplot as plt
import numpy as np
import geopandas as gpd
from matplotlib.path import Path
from matplotlib.colors import to_rgba
from pyproj import Transformer

from gma import gio, etools
from gma.carto import inres
from gma.carto.plot import MapFrame

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
FIG = os.path.join(HERE, 'figures')
OUT = os.path.join(HERE, 'output')
for path in (FIG, OUT):
    os.makedirs(path, exist_ok=True)

UTM = 'EPSG:32649'
dem_path = os.path.join(DATA, 'luoyang_dem.tif')
boundary_path = os.path.join(DATA, 'luoyang.gpkg')

# Step 1 - relief products straight from the DEM
hill_path = os.path.join(OUT, 'luoyang_hillshade.tif')
slope_path = os.path.join(OUT, 'luoyang_slope.tif')
etools.hillshade(dem_path, hill_path, compute_edges=True)
etools.slope(dem_path, slope_path, use_degree=True, compute_edges=True)

dem = gio.open_raster(dem_path)
hill = gio.open_raster(hill_path)
slope = gio.open_raster(slope_path)
boundary = gio.open_vector(boundary_path).to_crs(UTM)

elevation = dem.to_numpy()[0]
slope_deg = slope.to_numpy()[0]
shade = hill.to_numpy()[0]
gt = dem.geo_transform
res = abs(gt[1])
rows, cols = elevation.shape

# Step 2 - land inside the prefecture, tested on every 4th cell centre
step = 4
xs = gt[0] + (np.arange(0, cols, step) + 0.5) * gt[1]
ys = gt[3] + (np.arange(0, rows, step) + 0.5) * gt[5]
grid_x, grid_y = np.meshgrid(xs, ys)
points = np.column_stack([grid_x.ravel(), grid_y.ravel()])

inside = np.zeros(grid_x.shape, dtype=bool)
polys = gpd.read_file(boundary_path).to_crs(UTM).geometry
for polygon in polys:
    parts = polygon.geoms if polygon.geom_type == 'MultiPolygon' else [polygon]
    for part in parts:
        inside |= Path(np.asarray(part.exterior.coords)).contains_points(
            points).reshape(grid_x.shape)

cell_km2 = (res * step) ** 2 / 1e6
z_sampled = elevation[::step, ::step]
s_sampled = slope_deg[::step, ::step]
total = float(inside.sum() * cell_km2)

# Step 3 - elevation bands, the classes that also colour the map
edges = (0, 200, 500, 800, 1200, 2500)
labels = ('0-200', '200-500', '500-800', '800-1200', '>1200')
colors = ('#DDEBC6', '#C2DDA2', '#E6D6A6', '#D2AF7C', '#A9825C')

band = np.digitize(z_sampled, edges) - 1
band = np.where(np.isfinite(z_sampled), band, -1)

areas = [float(((band == i) & inside).sum() * cell_km2) for i in range(len(labels))]
shares = [a / total for a in areas]
elevation_table = gpd.pd.DataFrame({'elevation_m': labels,
                                    'area_km2': np.round(areas, 0),
                                    'share': np.round(np.array(shares) * 100, 1)})
elevation_table.to_csv(os.path.join(OUT, 'luoyang_elevation_area.csv'), index=False,
                       encoding='utf-8-sig')
print(elevation_table.to_string(index=False))

# Step 4 - slope classes, kept as a separate product
breaks = (0, 5, 15, 25, 35, 90)
slope_labels = ('0-5°', '5-15°', '15-25°', '25-35°', '>35°')
slope_class = np.digitize(s_sampled, breaks) - 1
slope_class = np.where(np.isfinite(s_sampled), slope_class, -1)
slope_areas = [float(((slope_class == i) & inside).sum() * cell_km2)
               for i in range(len(slope_labels))]
slope_table = gpd.pd.DataFrame({'slope_class': slope_labels,
                                'area_km2': np.round(slope_areas, 0),
                                'share': np.round(np.array(slope_areas) / total * 100, 1)})
slope_table.to_csv(os.path.join(OUT, 'luoyang_slope_area.csv'), index=False,
                   encoding='utf-8-sig')

valid_z = z_sampled[inside & np.isfinite(z_sampled)]
valid_s = s_sampled[inside & np.isfinite(s_sampled)]
print(f'prefecture {total:,.0f} km²   mean elevation {valid_z.mean():,.0f} m   '
      f'highest {valid_z.max():,.0f} m')
print(f'mean slope {valid_s.mean():.1f}°   below 15° {slope_table.share[:2].sum():.0f}%')

# Step 5 - hypsometric tint multiplied by the hillshade
view = 12
z_view = elevation[::view, ::view]
shade_view = shade[::view, ::view].astype('float64') / 255.0
band_view = np.digitize(z_view, edges) - 1
band_view = np.where(np.isfinite(z_view), band_view, -1)

rgb = np.ones(band_view.shape + (3,))
for i, color in enumerate(colors):
    rgb[band_view == i] = to_rgba(color)[:3]
light = 0.58 + 0.42 * shade_view
rgb = np.clip(rgb * light[..., None], 0, 1)

# keep the window outside the prefecture neutral, so the city reads at once
vx = gt[0] + (np.arange(0, cols, view) + 0.5) * gt[1]
vy = gt[3] + (np.arange(0, rows, view) + 0.5) * gt[5]
vgx, vgy = np.meshgrid(vx, vy)
vpoints = np.column_stack([vgx.ravel(), vgy.ravel()])
inside_view = np.zeros(vgx.shape, dtype=bool)
for polygon in polys:
    parts = polygon.geoms if polygon.geom_type == 'MultiPolygon' else [polygon]
    for part in parts:
        inside_view |= Path(np.asarray(part.exterior.coords)).contains_points(
            vpoints).reshape(vgx.shape)
rgb[~inside_view] = 0.955

# Step 6 - one map, one summary panel
to_lonlat = Transformer.from_crs(UTM, 'EPSG:4326', always_xy=True)
lon0, lat0 = to_lonlat.transform(gt[0], gt[3] + rows * gt[5])
lon1, lat1 = to_lonlat.transform(gt[0] + cols * gt[1], gt[3])

fig = _style.figure(13.4, 6.6)
ax_map = fig.add_axes([0.03, 0.055, 0.50, 0.60])
ax_bar = fig.add_axes([0.605, 0.22, 0.365, 0.44])

compass = inres.Composs.Arrow(size=10)
bar = inres.ScaleBar.Alternating(length=0.24, divisions=1, decimals=0, unit='km', size=8)

mf = MapFrame(ax=ax_map, crs=UTM, bounds=(lon0, lat0, lon1, lat1))
mf.ax.imshow(rgb, extent=(gt[0], gt[0] + cols * gt[1],
                          gt[3] + rows * gt[5], gt[3]),
             origin='upper', interpolation='bilinear', zorder=0)
mf.add_graticule(lon_range=range(111, 114, 1), lat_range=range(33, 36, 1),
                 colors='#7E8B99', linewidths=0.45, linestyles=(0, (4, 3)))
mf.add_vector(boundary, facecolors='none', edgecolors='#2F3742', linewidths=1.1)
mf.add_appearance(compass, loc=(0.905, 0.77), size=0.058)
mf.add_appearance(bar, loc=(0.045, 0.055))

x0, y0, x1, y1 = mf.bounds
ratio = (x1 - x0) / (y1 - y0)
fig_w, fig_h = 13.4, 6.6
map_width = 0.50
map_height = map_width * fig_w / ratio / fig_h
ax_map.set_position([0.03, 0.055, map_width, map_height])

# bars: share of the prefecture per elevation band
ypos = np.arange(len(labels))[::-1]
ax_bar.barh(ypos, shares, color=colors, edgecolor='#8B7F6B', linewidth=0.6, height=0.62)
for y, share, area in zip(ypos, shares, areas):
    ax_bar.text(share + 0.012, y, f'{share:.1%}   {area:,.0f} km²', va='center',
                fontsize=9.5, color=_style.TEXT_BODY)
ax_bar.set_yticks(ypos, [f'{l} m' for l in labels], fontsize=9.5)
ax_bar.set_xlim(0, max(shares) * 1.5)
ax_bar.set_xticks([])
ax_bar.set_title('Land area by elevation', fontsize=12.5, loc='left',
                 color=_style.TEXT_DARK)
for side in ('top', 'right', 'bottom'):
    ax_bar.spines[side].set_visible(False)
ax_bar.tick_params(axis='y', length=0)

stats_text = (f'prefecture {total:,.0f} km²      mean elevation {valid_z.mean():,.0f} m\n'
              f'highest {valid_z.max():,.0f} m      mean slope {valid_s.mean():.1f}°\n'
              f'below 15° slope: {slope_table.share[:2].sum():.0f}% of the land')
fig.text(0.605, 0.135, stats_text, fontsize=10, color=_style.TEXT_BODY,
         ha='left', va='top')

fig.canvas.draw()
map_box = ax_map.get_position()
title_y = map_box.y1 + 0.055
_style.headline(fig, 'Luoyang: relief and hypsometry',
                'ALOS 12.5 m DEM, colour bands shaded by a hillshade; '
                'areas counted inside the prefecture outline.',
                left=0.03, top=title_y + 0.032)

_style.save(fig, os.path.join(FIG, 'luoyang_terrain.png'))
```

## Run it

```bash
python examples/luoyang_terrain.py
```

## Related

[`etools` guide](/docs/UserGuide/etools/) · [Style lab](/docs/Example/style_lab.html)
