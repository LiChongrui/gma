---
title: China overview
date: 2026-12-22
---

一张中国全域底图：面、线两类图层，一套经纬网，一个罗盘和一个比例尺，再压四个城市标记。`MapFrame` 的五个入口各用一次，是这个 gallery 里最完整的一张。

<img src="/example/china_overview.png" alt="China overview"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""China overview: one frame, every decoration in place.

Run: python examples/china_overview.py
Out: examples/figures/china_overview.png
"""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[72, 16, 136, 54])

mf.add_vector(inres.WorldLayer.Country, facecolors='#F5F2E7',
              edgecolors='#9AA3AE', linewidths=0.45)
mf.add_vector(inres.WorldLayer.Lake, facecolors='#CDE7F5',
              edgecolors='#7FB7DC', linewidths=0.35)
mf.add_vector(inres.WorldLayer.River, edgecolors='#7FB7DC', linewidths=0.45)

gl = mf.add_graticule(lon_range=range(70, 140, 15),
                      lat_range=range(15, 60, 10),
                      colors='#AEB6C2', linewidths=0.5,
                      linestyles=(0, (4, 3)))
gl.set_ticks()
gl.set_labels()

mf.add_appearance(inres.Composs.Rose, loc=(0.025, 0.80), size=0.11)
mf.add_appearance(inres.ScaleBar.Alternating, loc=(0.58, 0.07),
                  size=0.40,
                  app_kwargs={'length': 0.95, 'divisions': 2,
                              'decimals': 0, 'size': 6})

cities = [(116.40, 39.90, 'Beijing'), (121.47, 31.23, 'Shanghai'),
          (113.26, 23.13, 'Guangzhou'), (104.07, 30.67, 'Chengdu')]
for lon, lat, name in cities:
    mf.ax.plot(lon, lat, marker=inres.MarkerPath.Pin(), markersize=13,
               markerfacecolor='#D9534F', markeredgecolor='white',
               markeredgewidth=0.9, linestyle='none', zorder=6)
    mf.ax.text(lon + 1.4, lat + 0.6, name, fontsize=7.5,
               color='#3A3F45', zorder=6)

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/china_overview.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- `MapFrame(bounds = [72, 16, 136, 54])` 一次给全图范围，后加的图层都裁在这个框里。
- `add_vector` 连用三次：`Country` 给面和边线，`Lake` 给面和细边线，`River` 只给边线。
- `add_graticule` 之后 `set_ticks` 画刻度、`set_labels` 写度数，两步可以单独用。
- `add_appearance` 放罗盘和比例尺：`loc` 是框内相对位置，`size` 是相对框宽的尺寸。
- 城市点用 `inres.MarkerPath.Pin()` 当 marker 传给 `ax.plot`，名字用 `ax.text` 标。

## Run it

```bash
python examples/china_overview.py
```

## Related

[MapFrame](/docs/UserGuide/carto/MapFrame.html) · [Composs](/docs/UserGuide/carto/appearance/Composs.html) · [ScaleBar](/docs/UserGuide/carto/appearance/ScaleBar.html) · [MarkerPath](/docs/UserGuide/carto/inres/MarkerPath.html) · [StyleLab](/docs/UserGuide/carto/StyleLab.html)
