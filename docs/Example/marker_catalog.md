---
title: Marker catalog
date: 2026-12-22
---

七种内置标记形状排成一行，全部是 `inres.MarkerPath` 的成员实例，它们本身就是 matplotlib 的 marker。

<img src="/example/marker_catalog.png" alt="Marker catalog"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""Marker catalog: the seven built-in marker shapes on one frame."""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[72, 16, 136, 54])
mf.add_vector(inres.WorldLayer.Country, facecolors='#F5F2E7',
              edgecolors='#B4BCC6', linewidths=0.4)

apps = [('Pin', inres.MarkerPath.Pin()), ('Star', inres.MarkerPath.Star()),
        ('Heart', inres.MarkerPath.Heart()),
        ('Flower', inres.MarkerPath.Flower()),
        ('Gear', inres.MarkerPath.Gear()),
        ('Spiral', inres.MarkerPath.Spiral()),
        ('Infinity', inres.MarkerPath.Infinity())]

for i, (name, marker) in enumerate(apps):
    x = 0.09 + 0.125 * i
    mf.ax.plot(x, 0.62, marker=marker, markersize=22, linestyle='none',
               markerfacecolor='#D9534F', markeredgecolor='#8A2F2C',
               markeredgewidth=0.8, transform=mf.ax.transAxes)
    mf.ax.text(x, 0.44, name, transform=mf.ax.transAxes,
               ha='center', va='top', fontsize=7, color='#3A3F45')

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/marker_catalog.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- `inres.MarkerPath.Pin()` 返回 `MarkerStyle` 的子类实例，`ax.plot(marker = ...)` 直接用。
- `markersize` 控大小，`markerfacecolor` 和 `markeredgecolor` 分别控填充和描边。
- 用 `transform = mf.ax.transAxes` 把标记钉在框内比例位置，换地图范围也不会跑。

## Run it

```bash
python examples/marker_catalog.py
```

## Related

[MarkerPath](/docs/UserGuide/carto/inres/MarkerPath.html) · [MapFrame](/docs/UserGuide/carto/MapFrame.html) · [StyleLab](/docs/UserGuide/carto/StyleLab.html)
