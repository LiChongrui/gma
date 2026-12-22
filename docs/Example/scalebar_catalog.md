---
title: Scale bar catalog
date: 2026-12-22
---

Seven built-in scale bars over the same base map, with identical settings, so only the class changes and the shapes can be compared side by side.

<img src="/example/scalebar_catalog.png" alt="Scale bar catalog"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""Scale bar catalog: the seven built-in scale bars on one frame."""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[72, 16, 136, 54])
mf.add_vector(inres.WorldLayer.Country, facecolors='#F5F2E7',
              edgecolors='#B4BCC6', linewidths=0.4)

apps = [('Alternating', inres.ScaleBar.Alternating(length=0.34, divisions=2,
                                                  decimals=0, size=8)),
        ('DoubleAlternating', inres.ScaleBar.DoubleAlternating(
            length=0.34, divisions=2, decimals=0, size=8)),
        ('Hollow', inres.ScaleBar.Hollow(length=0.34, divisions=2,
                                         decimals=0, size=8)),
        ('Stepped', inres.ScaleBar.Stepped(length=0.34, divisions=2,
                                           decimals=0, size=8)),
        ('Division', inres.ScaleBar.Division(length=0.34, divisions=2,
                                             decimals=0, size=8)),
        ('DoubleDivision', inres.ScaleBar.DoubleDivision(
            length=0.34, divisions=2, decimals=0, size=8)),
        ('Ticks', inres.ScaleBar.Ticks(length=0.34, divisions=2,
                                       decimals=0, size=8))]

for i, (name, bar) in enumerate(apps):
    col, row = i % 2, i // 2
    x, y = 0.06 + 0.50 * col, 0.80 - 0.22 * row
    mf.add_appearance(bar, loc=(x, y))
    mf.ax.text(x, y + 0.10, name, transform=mf.ax.transAxes,
               ha='left', va='bottom', fontsize=8, color='#3A3F45')

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/scalebar_catalog.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- The shared settings go into the constructor: `length` is the bar length as a fraction of the appearance width, `divisions` is the number of segments, `decimals` is the number of decimals in the labels.
- When the numbers crowd together, reduce `divisions` or lengthen the bar first, and touch the font size last.
- `Alternating`, `Hollow` and `Stepped` draw blocks; `Division`, `DoubleDivision` and `Ticks` draw strokes.

## Run it

```bash
python examples/scalebar_catalog.py
```

## Related

[ScaleBar](/docs/UserGuide/carto/appearance/ScaleBar.html) · [Appearance](/docs/UserGuide/carto/appearance/Appearance.html) · [MapFrame](/docs/UserGuide/carto/MapFrame.html) · [StyleLab](/docs/Example/style_lab.html)
