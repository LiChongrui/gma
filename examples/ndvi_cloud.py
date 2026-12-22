"""Cloud screening on a MODIS surface-reflectance series.

The scene is the western Henan window of MYD09A1 2022, three 8-day composites
(late June to early July), together with the StateQA layer and the cloud-free
reflectance that the guide derives from it.

Run: python examples/ndvi_cloud.py
Out: examples/figures/ndvi_cloud.png
     examples/output/modis_ndvi_clean.tif
     examples/output/modis_ndvi_stats.csv
"""

import os
import _style
import matplotlib.pyplot as plt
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

fig_w, fig_h = 13.4, 5.2
fig = plt.figure(figsize=(fig_w, fig_h), facecolor='white')
width = 0.295
top = 0.885
for i, (name, note, data) in enumerate(panels):
    left = 0.028 + i * 0.33
    ax = fig.add_axes([left, top - 0.4, width, 0.4], facecolor='#EDF1F5')
    mf = MapFrame(ax=ax, crs=red_raster.crs)
    layer = gio.Dataset(data=data[np.newaxis], crs=red_raster.crs,
                        geo_transform=red_raster.geo_transform)
    if i == 1:
        mf.add_raster(layer, cmap='Blues', vmin=0, vmax=1, interpolation='nearest')
    else:
        mf.add_raster(layer, cmap='RdYlGn', vmin=-0.1, vmax=0.9, interpolation='nearest')
    mf.add_graticule(lon_range=range(112, 115, 1), lat_range=range(33, 36, 1),
                     colors='#9AA6B2', linewidths=0.4, linestyles=(0, (3, 3)))

    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    ratio = (x1 - x0) / (y1 - y0)
    real_height = width * fig_w / ratio / fig_h
    ax.set_position([left, top - real_height, width, real_height])

    fig.text(left + 0.004, 0.225, f'{name}  ·  {COMPOSITES[band]}',
             fontsize=11.5, color='#2F3742', ha='left', va='top')
    fig.text(left + 0.004, 0.185, note, fontsize=9, color='#5F6B7A', ha='left', va='top')
    fig.text(left + 0.004, 0.145, f'mean NDVI {np.nanmean(data):.3f}' if i != 1
             else f'cloud {np.mean(data):.0%} of the window',
             fontsize=12, color='#1F4E79', ha='left', va='top')

fig.text(0.028, 0.975, 'Screening clouds out of an NDVI series', fontsize=18,
         fontweight='bold', ha='left', va='top')
fig.text(0.028, 0.925, 'One MODIS 8-day composite over western Henan, early July '
         '2022. NDVI colour scale -0.1 to 0.9; grey marks the dropped pixels.',
         fontsize=10, color='#5F6B7A', ha='left', va='top')

fig.savefig(os.path.join(FIG, 'ndvi_cloud.png'), dpi=150, bbox_inches='tight',
            pad_inches=0.08)
print('saved', os.path.join(FIG, 'ndvi_cloud.png'))
