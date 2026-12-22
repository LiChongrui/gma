---
title: Marker catalog
date: 2026-12-22
---

Seven built-in marker shapes in a single row. They are all `inres.MarkerPath` members and are matplotlib markers themselves.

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

- `inres.MarkerPath.Pin()` returns a `MarkerStyle` subclass instance that `ax.plot(marker = ...)` accepts directly.
- `markersize` controls the size, `markerfacecolor` and `markeredgecolor` control the fill and the outline.
- `transform = mf.ax.transAxes` pins the marker to a relative position inside the frame, so it stays put when the extent changes.

## Run it

```bash
python examples/marker_catalog.py
```

## Related

[MarkerPath](/docs/UserGuide/carto/inres/MarkerPath.html) · [MapFrame](/docs/UserGuide/carto/MapFrame.html) · [StyleLab](/docs/Example/style_lab.html)
