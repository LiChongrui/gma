---
title: "Every compass, every scale bar"
date: 2026-12-23
---

One county map repeated as a gallery: the eight compasses and the seven scale bars that `add_appearance` accepts, each in its own panel.

<img src="/example/furniture_gallery.png" alt="Every compass, every scale bar"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

County boundaries of Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Every compass and every scale bar that `carto.inres` can draw.

One county map is repeated as a gallery: the first eight panels each carry a
different compass, the last seven a different scale bar, and none of them needs
anything but `map_frame.add_appearance`.
"""

from gma import gio, crs
from gma.carto import plot, inres

import matplotlib.pyplot as plt

# 0. A county map to hang the appearance on
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. The gallery: eight compasses, then seven scale bars
compasses = [('Arrow', inres.Composs.Arrow(), 0.20),
             ('Star', inres.Composs.Star(), 0.45),
             ('Rose', inres.Composs.Rose(), 0.36),
             ('Needle', inres.Composs.Needle(), 0.12),
             ('Bullseye', inres.Composs.Bullseye(), 0.26),
             ('Chevron', inres.Composs.Chevron(), 0.12),
             ('Cross', inres.Composs.Cross(), 0.19),
             ('Dial', inres.Composs.Dial(), 0.26)]
bars = [('Alternating', inres.ScaleBar.Alternating(divisions = 2, numbers = 'ends',
                                                   decimals = 0, unit = 'km',
                                                   height = 0.12, labels = 'below')),
        ('Double alternating', inres.ScaleBar.DoubleAlternating(divisions = 2,
                                                                numbers = 'ends',
                                                                decimals = 0, unit = 'km',
                                                                height = 0.12,
                                                                labels = 'below')),
        ('Division', inres.ScaleBar.Division(divisions = 2, numbers = 'ends', decimals = 0,
                                             unit = 'km', height = 0.12, labels = 'below')),
        ('Double division', inres.ScaleBar.DoubleDivision(divisions = 2, numbers = 'ends',
                                                          decimals = 0, unit = 'km',
                                                          height = 0.12, labels = 'below')),
        ('Hollow', inres.ScaleBar.Hollow(divisions = 2, numbers = 'ends', decimals = 0,
                                         unit = 'km', height = 0.12, labels = 'below')),
        ('Stepped', inres.ScaleBar.Stepped(divisions = 2, numbers = 'ends', decimals = 0,
                                           unit = 'km', height = 0.12, labels = 'below')),
        ('Ticks', inres.ScaleBar.Ticks(divisions = 2, numbers = 'ends', decimals = 0,
                                       unit = 'km', height = 0.12, labels = 'below'))]

# 2. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

# 3. Four rows of four panels
fig = plt.figure(figsize = (13.4, 11.2), dpi = 300)

for i, (name, app, size) in enumerate(compasses + [(n, a, 0.44) for n, a in bars]):

    # 4. Place the panel and draw the same map in it
    row, col = divmod(i, 4)
    left = 0.02 + col * 0.245
    bottom = 0.755 - row * 0.245
    ax = fig.add_axes((left, bottom, 0.20, 0.19))

    mf = plot.MapFrame(ax = ax, crs = proj, bounds = county.bounds)
    ol1 = mf.set_border(linewidths = 0.8)
    ml1 = mf.add_vector(county, facecolors = '#E9ECEF', edgecolors = '#495057',
                        linewidths = 0.35)
    gtl = mf.add_graticule(lon_range = [112], lat_range = [34.5],
                           linewidths = 0.5, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.4)

    # 5. One appearance per panel, centred in its frame
    loc = (0.5 - size / 2, 0.5 - size * 0.50)
    obj = mf.add_appearance(app, loc = loc, size = size,
                            text_prop_label = {'fontsize': 7},
                            text_prop_unit = {'fontsize': 7})

    # 6. Name the panel
    fig.text(left + 0.10, bottom - 0.030, name, ha = 'center', fontsize = 9)

# 7. Save
fig.savefig('examples/figures/furniture_gallery.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/furniture_gallery.py
```

## Related

[`carto` guide](/docs/UserGuide/carto/appearance/) · [Style lab](/docs/Example/style_lab.html)
