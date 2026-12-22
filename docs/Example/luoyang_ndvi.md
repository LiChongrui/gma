---
title: "Screening clouds out of an NDVI composite"
date: 2026-12-22
---

NDVI from the red and near-infrared bands, the StateQA cloud mask, and the same composite once the screened pixels are replaced.

<img src="/example/luoyang_ndvi.png" alt="Screening clouds out of an NDVI composite"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD09A1 2022 8-day composite over Luoyang, StateQA layer. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Cloud screening on a MODIS surface-reflectance series.

The scene is the Luoyang window of MYD09A1 2022, one 8-day composite, together
with the StateQA layer and the cloud-free reflectance that the guide derives
from it.

Run: python examples/luoyang_ndvi.py
Out: examples/figures/luoyang_ndvi.png
     examples/output/modis_ndvi_clean.tif
     examples/output/modis_ndvi_stats.csv
"""

import os
import _style
import matplotlib.pyplot as plt
from matplotlib.cm import ScalarMappable
from matplotlib.colors import ListedColormap, Normalize
import numpy as np

from gma import gio, rsvi
from gma.carto.plot import MapFrame

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
FIG = os.path.join(HERE, 'figures')
OUT = os.path.join(HERE, 'output')
for path in (FIG, OUT):
    os.makedirs(path, exist_ok=True)

SCALE = 1.0 / 10000.0     # reflectance is stored as integer counts
COMPOSITES = ('late Jun', 'early Jul', 'mid Jul')
MASK_RED = (0.72, 0.24, 0.18, 1)
NDVI_MIN, NDVI_MAX = -0.1, 0.9


def reflectance(name):
    """Load one reflectance stack, scale it and drop the fill values."""
    raster = gio.open_raster(os.path.join(DATA, f'modis_{name}.tif'))
    data = raster.to_numpy().astype('float32')
    data[data <= 0] = np.nan
    if np.nanmax(data) > 1.5:
        data = data * SCALE
    return raster, data


def cloud_mask(qa):
    """StateQA bits 0-1 (cloud) and 8-9 (cirrus confidence)."""
    state = np.bitwise_and(qa.astype('int32'), 3)
    cirrus = np.bitwise_and(np.right_shift(qa.astype('int32'), 8), 3)
    return (state == 1) | (state == 2) | (cirrus >= 2)


# Step 1 - NDVI before and after screening
red_raster, red_raw = reflectance('red_raw')
_, nir_raw = reflectance('nir_raw')
_, red_clean = reflectance('red_clean')
_, nir_clean = reflectance('nir_clean')
qa = gio.open_raster(os.path.join(DATA, 'modis_qa_raw.tif')).to_numpy().astype('int32')

ndvi_raw = rsvi.index.NDVI(red_raw, nir_raw)
ndvi_raw = np.where(cloud_mask(qa), np.nan, ndvi_raw)
ndvi_clean = rsvi.index.NDVI(red_clean, nir_clean)

# Step 2 - which composite shows the screen working hardest
cloudy = [float(np.isnan(n).sum()) / n.size for n in ndvi_raw]
band = int(np.argmax(cloudy))
print('cloud fraction per composite:', [f'{c:.0%}' for c in cloudy], '-> band', band + 1)

records = []
for i in range(len(COMPOSITES)):
    raw, clean = ndvi_raw[i], ndvi_clean[i]
    records.append((COMPOSITES[i],
                    float(np.isfinite(raw).mean()),
                    float(np.nanmean(raw)),
                    float(np.isfinite(clean).mean()),
                    float(np.nanmean(clean))))
print(f'{"composite":<10}{"valid raw":>10}{"NDVI raw":>10}{"valid clean":>13}{"NDVI clean":>12}')
for name, vr, mr, vc, mc in records:
    print(f'{name:<10}{vr:>10.1%}{mr:>10.3f}{vc:>13.1%}{mc:>12.3f}')

import csv
with open(os.path.join(OUT, 'modis_ndvi_stats.csv'), 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['composite', 'valid_ratio_raw', 'ndvi_mean_raw',
                     'valid_ratio_clean', 'ndvi_mean_clean'])
    for row in records:
        writer.writerow([row[0], f'{row[1]:.4f}', f'{row[2]:.4f}',
                         f'{row[3]:.4f}', f'{row[4]:.4f}'])

# Step 3 - keep the screened NDVI as a product
product = gio.Dataset(data=ndvi_clean.astype('float32'), crs=red_raster.crs,
                      geo_transform=red_raster.geo_transform, nodata=np.nan)
product.to_file(os.path.join(OUT, 'modis_ndvi_clean.tif'))
print('saved', os.path.join(OUT, 'modis_ndvi_clean.tif'))

# Step 4 - three frames: before, mask, after
panels = [
    ('Raw NDVI', 'clouds still inside the composite', ndvi_raw[band]),
    ('StateQA mask', 'the pixels the screen removes', cloud_mask(qa[band]).astype(float)),
    ('Screened NDVI', 'same composite, clouds replaced', ndvi_clean[band]),
]

fig = _style.figure(13.4, 5.4)
slots, ratio = _style.row(fig, 3, bottom=0.28, height=0.55)

for (name, note, data), slot in zip(panels, slots):
    left = slot[0]
    ax = _style.panel(fig, slot)
    mf = MapFrame(ax=ax, crs=red_raster.crs)
    layer = gio.Dataset(data=data[np.newaxis], crs=red_raster.crs,
                        geo_transform=red_raster.geo_transform)
    if name == 'StateQA mask':
        base = gio.Dataset(data=ndvi_clean[band][np.newaxis], crs=red_raster.crs,
                           geo_transform=red_raster.geo_transform)
        mf.add_raster(base, cmap='Greys', vmin=NDVI_MIN, vmax=NDVI_MAX,
                      interpolation='nearest')
        mf.add_raster(layer, cmap=ListedColormap([(0, 0, 0, 0), MASK_RED]),
                      vmin=0, vmax=1, interpolation='nearest')
        value = f'cloud {np.mean(data):.0%} of the window'
    else:
        mf.add_raster(layer, cmap='RdYlGn', vmin=NDVI_MIN, vmax=NDVI_MAX,
                      interpolation='nearest')
        value = f'mean NDVI {np.nanmean(data):.3f}'
    mf.add_graticule(lon_range=range(112, 115, 1), lat_range=range(33, 36, 1),
                     colors='#9AA6B2', linewidths=0.4, linestyles=(0, (3, 3)))
    _style.fill_panel(ax, ratio)

    _style.caption(fig, left + 0.006, 0.245, f'{name}  ·  {COMPOSITES[band]}',
                   value, note)

# Step 5 - one colour key for the two NDVI frames, one swatch for the mask
bar = fig.add_axes([_style.MARGIN_LEFT, 0.085, 0.40, 0.017])
colormap = ScalarMappable(norm=Normalize(NDVI_MIN, NDVI_MAX), cmap='RdYlGn')
colorbar = fig.colorbar(colormap, cax=bar, orientation='horizontal')
colorbar.outline.set_visible(False)
colorbar.ax.tick_params(labelsize=8.5, colors=_style.TEXT_MID, length=2)
colorbar.set_label('NDVI', fontsize=9, color=_style.TEXT_MID, labelpad=3)

fig.patches.append(plt.Rectangle((0.47, 0.085), 0.013, 0.017,
                                 transform=fig.transFigure,
                                 facecolor=MASK_RED, edgecolor='none'))
fig.text(0.491, 0.0935, 'dropped by the screen', fontsize=9,
         color=_style.TEXT_MID, va='center')

_style.headline(fig, 'Screening clouds out of an NDVI composite',
                'One MODIS 8-day composite over Luoyang, early July 2022. '
                'The screen drops the cloud and high-cirrus pixels before averaging.')

_style.save(fig, os.path.join(FIG, 'luoyang_ndvi.png'))
```

## Run it

```bash
python examples/luoyang_ndvi.py
```

## Related

[`rsvi` guide](/docs/UserGuide/rsvi/) · [Style lab](/docs/Example/style_lab.html)
