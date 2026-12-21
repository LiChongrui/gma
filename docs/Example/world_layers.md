---
title: World layers
date: 2026-12-22
---

世界底图五层叠加：海面、陆地、湖、河和经纬网。一层一层加，能看出底图各层的分工。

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

- 全球范围给 `[-180, -58, 180, 84]`，砍掉极区，避免全球投影边缘拉扯。
- `Ocean` 先铺满海面，`Land` 压上去，`Lake` 和 `River` 最后补水系。
- 经纬网用点划线，`set_ticks` 打刻度、`set_labels` 写度数。
- `set_border` 统一外框颜色和线宽，多面板拼图时这一步让三张图看起来是一套。

## Run it

```bash
python examples/world_layers.py
```

## Related

[MapFrame](/docs/UserGuide/carto/MapFrame.html) · [WorldLayer](/docs/UserGuide/carto/inres/WorldLayer.html) · [StyleLab](/docs/UserGuide/carto/StyleLab.html)
