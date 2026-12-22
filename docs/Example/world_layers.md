---
title: World layers
date: 2026-12-22
---

Five world base layers stacked in order: ocean, land, lakes, rivers and a graticule. Adding them one by one shows how the base map is assembled.

<img src="/example/world_layers.png" alt="World layers"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""World base layers: ocean, land, country and water on one frame."""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[-180, -58, 180, 84])

mf.add_vector(inres.WorldLayer.Ocean, facecolors='#D6EAF7')
mf.add_vector(inres.WorldLayer.Land, facecolors='#F6F3E8',
              edgecolors='#B0B8C2', linewidths=0.25)
mf.add_vector(inres.WorldLayer.Lake, facecolors='#CDE7F5',
              edgecolors='#8FC4E8', linewidths=0.25)
mf.add_vector(inres.WorldLayer.River, edgecolors='#8FC4E8',
              linewidths=0.35)

gl = mf.add_graticule(lon_range=range(-180, 180, 60),
                      lat_range=range(-60, 90, 30),
                      colors='#AEB6C2', linewidths=0.45,
                      linestyles=(0, (4, 3)))
gl.set_ticks()
gl.set_labels()
mf.set_border(color='#9AA3AE', linewidth=0.6)

fig = mf.ax.figure
fig.set_size_inches(10, 4.8)
fig.savefig(r'examples/figures/world_layers.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- The extent is `[-180, -58, 180, 84]`, which drops the polar caps and avoids the stretch at the projection edge.
- `Ocean` fills the water first, `Land` covers it, and `Lake` and `River` add the inland water last.
- The graticule uses a dash-dot style, with `set_ticks` for the marks and `set_labels` for the degrees.
- `set_border` unifies the frame colour and width, which keeps a set of panels looking like one series.

## Run it

```bash
python examples/world_layers.py
```

## Related

[MapFrame](/docs/UserGuide/carto/MapFrame.html) · [WorldLayer](/docs/UserGuide/carto/inres/WorldLayer.html) · [StyleLab](/docs/Example/style_lab.html)
