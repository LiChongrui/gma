---
title: "One layer, three projections"
date: 2026-12-22
---

The same boundary in geographic, Web Mercator and Albers frames: what the choice does to area and shape.

<img src="/example/luoyang_projections.png" alt="One layer, three projections"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Luoyang prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Three projections of one boundary: what the choice does to area and shape.

The layer is the Luoyang prefecture outline; the three frames are the ones a
Chinese map usually has to choose between.

Run: python examples/luoyang_projections.py
Out: examples/figures/luoyang_projections.png
     examples/output/luoyang_area.csv
"""

import os
import _style
import matplotlib.pyplot as plt
import geopandas as gpd

from gma import gio
from gma.carto.plot import MapFrame

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
FIG = os.path.join(HERE, 'figures')
OUT = os.path.join(HERE, 'output')
for path in (FIG, OUT):
    os.makedirs(path, exist_ok=True)

ALBERS = ('+proj=aea +lat_1=25 +lat_2=47 +lon_0=105 +datum=WGS84 '
          '+units=m +no_defs')

# Step 1 - one layer, three frames
panel_specs = [
    ('Geographic', 'EPSG:4326', 'degrees, no area meaning'),
    ('Web Mercator', 'EPSG:3857', 'shape kept, area inflated'),
    ('Albers 105E', ALBERS, 'equal-area, area kept'),
]

frames = gpd.read_file(os.path.join(DATA, 'luoyang.gpkg'))
minx, miny, maxx, maxy = frames.total_bounds
pad = 0.12
bounds = (minx - pad, miny - pad, maxx + pad, maxy + pad)
true_area = frames.to_crs(ALBERS).area.sum() / 1e6

# Step 2 - three panels of identical size, each frame fitted inside its slot
fig = _style.figure(13.4, 5.0)
slots, ratio = _style.row(fig, 3, bottom=0.255, height=0.60)

records = []
for (name, frame_crs, note), slot in zip(panel_specs, slots):
    left = slot[0]
    ax = _style.panel(fig, slot)
    layer = gio.open_vector(os.path.join(DATA, 'luoyang.gpkg')).to_crs(frame_crs)

    mf = MapFrame(ax=ax, crs=frame_crs, bounds=bounds)
    mf.set_background(_style.PANEL_BG)
    mf.add_graticule(lon_range=range(111, 114, 1), lat_range=range(33, 36, 1),
                     colors='#B9C6D2', linewidths=0.5, linestyles=(0, (3, 3)))
    mf.add_vector(layer, facecolors=_style.LAND_FILL,
                  edgecolors=_style.LAND_EDGE, linewidths=0.8)
    _style.fill_panel(ax, ratio)

    area = frames.to_crs(frame_crs).area.sum() / 1e6
    records.append((name, area))
    shown = f'{area:,.0f} km²' if frame_crs != 'EPSG:4326' else 'in square degrees'
    if frame_crs == 'EPSG:4326':
        delta = ''
    elif frame_crs == ALBERS:
        delta = 'reference frame'
    else:
        delta = f'{(area / true_area - 1) * 100:+.0f}% vs true'
    _style.caption(fig, left + 0.006, 0.225, name, shown, note, delta)

table = gpd.pd.DataFrame(records, columns=['projection', 'area_km2'])
table['area_km2'] = table['area_km2'].round(0)
table.to_csv(os.path.join(OUT, 'luoyang_area.csv'), index=False,
             encoding='utf-8-sig')
print(table.to_string(index=False))
print(f'true area (Albers 105E): {true_area:,.0f} km²')

_style.headline(fig, 'One layer, three projections',
                'The Luoyang boundary drawn in the frame of each coordinate '
                'system. Only the equal-area frame keeps the numbers comparable.')

_style.save(fig, os.path.join(FIG, 'luoyang_projections.png'))
```

## Run it

```bash
python examples/luoyang_projections.py
```

## Related

[`crs` guide](/docs/UserGuide/crs/) · [Style lab](/docs/Example/style_lab.html)
