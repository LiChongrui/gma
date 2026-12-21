---
title: Compass catalog
date: 2026-12-22
---

八个内置指北针排在一张图上。`Composs` 的每个成员都是一个外观类，交给 `add_appearance` 就能画，区别只在类名和尺寸。

<img src="/example/compass_catalog.png" alt="Compass catalog"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""Compass catalog: the eight built-in compasses on one frame."""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[72, 16, 136, 54])
mf.add_vector(inres.WorldLayer.Country, facecolors='#F5F2E7',
              edgecolors='#B4BCC6', linewidths=0.4)

apps = [('Arrow', inres.Composs.Arrow, 0.045, 0.66),
        ('Chevron', inres.Composs.Chevron, 0.052, 0.64),
        ('Cross', inres.Composs.Cross, 0.054, 0.64),
        ('Needle', inres.Composs.Needle, 0.030, 0.63),
        ('Star', inres.Composs.Star, 0.045, 0.27),
        ('Rose', inres.Composs.Rose, 0.050, 0.27),
        ('Dial', inres.Composs.Dial, 0.050, 0.27),
        ('Bullseye', inres.Composs.Bullseye, 0.050, 0.27)]

for i, (name, cls, size, ytop) in enumerate(apps):
    col = i % 4
    x = 0.045 + 0.235 * col
    mf.add_appearance(cls, loc=(x, ytop), size=size,
                      app_kwargs={'size': 8})
    mf.ax.text(x + 0.050, ytop - 0.155, name, transform=mf.ax.transAxes,
               ha='center', va='top', fontsize=9, color='#3A3F45')

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/compass_catalog.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- 每个指北针都是一次 `add_appearance(cls, loc = ..., size = ...)`。
- `loc` 是框内左下角的相对位置，按四列两行铺开。
- `size` 是指北针宽度占框宽的比例；高瘦的 `Needle` 要给更小的值才和别的齐肩。
- `app_kwargs` 里的 `size` 是 N/E/S/W 的字号，和外观尺寸分开调。
- 同一个框里可以叠任意多个装饰，位置互不干扰。

## Run it

```bash
python examples/compass_catalog.py
```

## Related

[Composs](/docs/UserGuide/carto/appearance/Composs.html) · [MapFrame](/docs/UserGuide/carto/MapFrame.html) · [StyleLab](/docs/UserGuide/carto/StyleLab.html)
