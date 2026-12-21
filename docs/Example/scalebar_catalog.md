---
title: Scale bar catalog
date: 2026-12-22
---

七个内置比例尺叠在同一张底图上，参数一致，只换类，横向比谁长什么样。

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

apps = [('Alternating', inres.ScaleBar.Alternating),
        ('DoubleAlternating', inres.ScaleBar.DoubleAlternating),
        ('Hollow', inres.ScaleBar.Hollow),
        ('Stepped', inres.ScaleBar.Stepped),
        ('Division', inres.ScaleBar.Division),
        ('DoubleDivision', inres.ScaleBar.DoubleDivision),
        ('Ticks', inres.ScaleBar.Ticks)]

for i, (name, cls) in enumerate(apps):
    col, row = i % 2, i // 2
    x, y = 0.045 + 0.45 * col, 0.76 - 0.20 * row
    mf.add_appearance(cls, loc=(x, y), size=0.38,
                      app_kwargs={'length': 0.9, 'divisions': 2,
                                  'decimals': 0, 'size': 8})
    mf.ax.text(x, y + 0.125, name, transform=mf.ax.transAxes,
               ha='left', va='bottom', fontsize=7, color='#3A3F45')

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/scalebar_catalog.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
```

## Steps

- 通用参数走 `app_kwargs`：`length` 是尺长占外观宽的比例，`divisions` 是分段数，`decimals` 是标注小数位。
- 数字挤在一起时，先减 `divisions` 或把 `length` 拉长，最后才动字号。
- `Alternating`、`Hollow`、`Stepped` 画块，`Division`、`DoubleDivision`、`Ticks` 画刻线。

## Run it

```bash
python examples/scalebar_catalog.py
```

## Related

[ScaleBar](/docs/UserGuide/carto/appearance/ScaleBar.html) · [MapFrame](/docs/UserGuide/carto/MapFrame.html) · [StyleLab](/docs/UserGuide/carto/StyleLab.html)
