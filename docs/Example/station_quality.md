---
title: "Quality control on a station table"
date: 2026-12-23
---

Repeated numbers, repeated coordinates and elevation outliers tested before the table is allowed into a map, with the verdict written on the sheet.

<img src="/example/station_quality.png" alt="Quality control on a station table"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Station list of the Henan meteorological network, seven rows inside Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""A quality check on the station table before it feeds any map.

Three checks that catch most broken station files: repeated station numbers,
repeated coordinates, and an elevation far away from the rest.
"""

from gma import gio

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The station layer, as a plain table
station = gio.open_vector('examples/data/luoyang_stations.gpkg')
code = [ft.fields['区站号'] for ft in station]
lon = np.array([ft.fields['经度_度'] for ft in station])
lat = np.array([ft.fields['纬度_度'] for ft in station])
elevation = np.array([ft.fields['观测场'] for ft in station], dtype = 'float64')

# 1. The three checks
repeated_id = len(code) - len(set(code))
repeated_xy = len(lon) - len(set(zip(lon, lat)))
score = (elevation - elevation.mean()) / elevation.std()
outlier = np.abs(score) > 2

# 2. Two columns: the stations on the map, and what the checks found
fig = plt.figure(figsize = (10.6, 5.0), dpi = 300)
ax = fig.add_axes((0.05, 0.12, 0.50, 0.76))

# 2.1 Point colours follow the elevation of the station yard
colors = plt.get_cmap('YlGnBu')((elevation - elevation.min())
                               / (elevation.max() - elevation.min()) * 0.6 + 0.3)
ax.scatter(lon, lat, s = 70, c = colors, edgecolor = '#2F3742', linewidth = 0.8, zorder = 3)
for i in range(len(code)):
    ax.annotate(str(code[i]), xy = (lon[i], lat[i]), xytext = (6, 4),
                textcoords = 'offset points', color = '#2F3742')
ax.set_xlabel('Longitude ($\\degree$E)')
ax.set_ylabel('Latitude ($\\degree$N)')
ax.set_title('Seven stations inside the prefecture', loc = 'left')
ax.set_aspect('equal')
ax.margins(0.12)

# 3. The report
ax_txt = fig.add_axes((0.60, 0.12, 0.38, 0.76))
ax_txt.axis('off')
lines = [('Rows in the layer', f'{len(code)}'),
         ('Repeated station numbers', f'{repeated_id}'),
         ('Repeated coordinates', f'{repeated_xy}'),
         ('Elevation outliers, |z| > 2', f'{int(outlier.sum())}'),
         ('Elevation range', f'{elevation.min():.0f} - {elevation.max():.0f} m'),
         ('Elevation spread, 1 sigma', f'{elevation.std():.0f} m')]
for i, (key, value) in enumerate(lines):
    y = 0.95 - i * 0.115
    ax_txt.text(0.0, y, key, color = 'gray', transform = ax_txt.transAxes, va = 'center')
    ax_txt.text(1.0, y, value, ha = 'right', transform = ax_txt.transAxes, va = 'center')
    ax_txt.plot([0.0, 1.0], [y - 0.045, y - 0.045], color = '#D9D9D9', linewidth = 0.5,
                transform = ax_txt.transAxes)

flagged = ', '.join(str(c) for c in np.array(code)[outlier])
note = (f'Flagged: {flagged}. Check the yard elevation before use.'
        if outlier.any() else 'No station is flagged, the table can go straight into a map.')
ax_txt.text(0.0, 0.26, note, color = 'gray', transform = ax_txt.transAxes)

# 4. Style of the map panel
ax.grid(ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
ax.set_axisbelow(True)
for side in ['top', 'right']:
    ax.spines[side].set_visible(False)
for side in ['bottom', 'left']:
    ax.spines[side].set_linewidth(0.8)

# 5. Save
fig.savefig('examples/figures/station_quality.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/station_quality.py
```

## Related

[`driver` guide](/docs/UserGuide/driver/) · [Style lab](/docs/Example/style_lab.html)
