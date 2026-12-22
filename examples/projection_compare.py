"""Three projections of one continent: what the choice does to area and shape.

Data: states of Australia from the author's own project folder (the chapter
data of the gma cartography guide).

Run: python examples/projection_compare.py
Out: examples/figures/projection_compare.png
     examples/output/australia_area.csv
"""

import os
import _style
import matplotlib.pyplot as plt
import numpy as np
import geopandas as gpd

from gma import gio
from gma.carto.plot import MapFrame

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
FIG = os.path.join(HERE, 'figures')
OUT = os.path.join(HERE, 'output')
for path in (FIG, OUT):
    os.makedirs(path, exist_ok=True)

# Step 1 - one layer, three frames
panel_specs = [
    ('Geographic', 'EPSG:4326', 'EPSG:4326', 'degrees, no area meaning'),
    ('Web Mercator', 'EPSG:3857', 'EPSG:3857', 'shape kept, area inflated'),
    ('Australian Albers', 'EPSG:3577', 'EPSG:3577', 'equal-area, area kept'),
]

bounds = (110.0, -45.0, 156.0, -9.0)   # lon/lat window around Australia
frames = gpd.read_file(os.path.join(DATA, 'australia.gpkg'))
true_area = frames.to_crs('EPSG:3577').area.sum() / 1e6

# Step 2 - three panels, each frame box matching its own data box
fig = plt.figure(figsize=(13.4, 5.4), facecolor='white')
width = 0.295
fig_w, fig_h = 13.4, 5.4
center = 0.585

records = []
for i, (name, frame_crs, area_crs, note) in enumerate(panel_specs):
    left = 0.028 + i * 0.33
    ax = fig.add_axes([left, center - 0.25, width, 0.5], facecolor='#E9F2FA')
    layer = gio.open_vector(os.path.join(DATA, 'australia.gpkg')).to_crs(frame_crs)

    mf = MapFrame(ax=ax, crs=frame_crs, bounds=bounds)
    mf.set_background('#E9F2FA')
    ax.patch.set_facecolor('#E9F2FA')
    ax.patch.set_alpha(1.0)
    mf.add_graticule(lon_range=range(110, 160, 10), lat_range=range(-40, -5, 10),
                     colors='#B9C6D2', linewidths=0.5, linestyles=(0, (3, 3)))
    mf.add_vector(layer, facecolors='#E9D9B8', edgecolors='#8A7B5A', linewidths=0.7)

    x0, y0, x1, y1 = mf.bounds
    ratio = (x1 - x0) / (y1 - y0)
    real_height = width * fig_w / ratio / fig_h
    ax.set_position([left, center - real_height / 2, width, real_height])

    area = frames.to_crs(area_crs).area.sum() / 1e6
    records.append((name, frame_crs, area))
    shown = f'{area / 1e6:.2f} million km²' if frame_crs != 'EPSG:4326' else 'in square degrees'
    fig.text(left + 0.004, 0.150, name, fontsize=11.5, color='#2F3742', ha='left', va='top')
    fig.text(left + 0.004, 0.108, shown, fontsize=14, color='#1F4E79', ha='left', va='top')
    fig.text(left + 0.004, 0.066, note, fontsize=9, color='#5F6B7A', ha='left', va='top')

table = gpd.pd.DataFrame(records, columns=['projection', 'epsg', 'area_km2'])
table['area_km2'] = table['area_km2'].round(0)
table.to_csv(os.path.join(OUT, 'australia_area.csv'), index=False, encoding='utf-8-sig')
print(table.to_string(index=False))
print(f'true area (Albers): {true_area:,.0f} km²')

fig.text(0.028, 0.980, 'One layer, three projections', fontsize=18,
         fontweight='bold', ha='left', va='top')
fig.text(0.028, 0.935, 'The same states of Australia, drawn in the frame of each '
         'coordinate system. Only the equal-area frame keeps the numbers '
         'comparable.', fontsize=10, color='#5F6B7A', ha='left', va='top')

fig.savefig(os.path.join(FIG, 'projection_compare.png'), dpi=150,
            bbox_inches='tight', pad_inches=0.08)
print('saved', os.path.join(FIG, 'projection_compare.png'))
