---
title: Compass catalog
date: 2026-12-22
---

All eight built-in compasses on one frame. Each member of `Composs` is an appearance class: build an instance, hand it to `add_appearance`, and only the class and the size differ.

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

apps = [('Arrow', inres.Composs.Arrow(size=8), 0.034, 0.70),
        ('Chevron', inres.Composs.Chevron(size=8), 0.038, 0.70),
        ('Cross', inres.Composs.Cross(size=8), 0.036, 0.70),
        ('Needle', inres.Composs.Needle(size=8), 0.028, 0.70),
        ('Star', inres.Composs.Star(size=8), 0.034, 0.34),
        ('Rose', inres.Composs.Rose(size=8), 0.036, 0.34),
        ('Dial', inres.Composs.Dial(size=8), 0.036, 0.34),
        ('Bullseye', inres.Composs.Bullseye(size=8), 0.036, 0.34)]

for i, (name, compass, size, ytop) in enumerate(apps):
    col = i % 4
    x = 0.045 + 0.235 * col
    mf.add_appearance(compass, loc=(x, ytop), size=size)
    mf.ax.text(x + 0.050, ytop - 0.05, name, transform=mf.ax.transAxes,
               ha='center', va='top', fontsize=9, color='#3A3F45')

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/compass_catalog.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- Each compass is one `add_appearance(instance, loc = ..., size = ...)` call, where the instance was built just before it.
- `loc` is the lower-left corner inside the frame; the eight entries sit in four columns and two rows.
- `size` is the compass width as a fraction of the frame width, so the tall thin `Needle` takes a smaller value to look balanced.
- The `size` keyword inside the constructor is the N/E/S/W label size, tuned separately from the appearance size.
- Any number of decorations can be stacked on the same frame without touching each other.

## Run it

```bash
python examples/compass_catalog.py
```

## Related

[Composs](/docs/UserGuide/carto/appearance/Composs.html) · [Appearance](/docs/UserGuide/carto/appearance/Appearance.html) · [MapFrame](/docs/UserGuide/carto/MapFrame.html) · [StyleLab](/docs/Example/style_lab.html)
