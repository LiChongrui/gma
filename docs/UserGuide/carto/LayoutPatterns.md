---
title: Layout Patterns
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">Layout Patterns</p>

<p>Three layouts that the frame does not draw for you: several frames on one canvas, a zoom window inside a frame, and one region under two projections. None of them needs a new API — an Axes you create yourself, handed over as <code>MapFrame(ax = ...)</code>, is enough. What they do need is one habit: knowing when the frame takes the view range back.</p>

## Nested axes

<p>Every drawing call ends by fitting the view to what it drew, so a <code>bounds</code> given to the constructor only holds until the first layer lands. That is what makes a multi-panel figure cheap: each panel keeps its own Axes, its own layer stack and its own decorations.</p>

```python
from gma import gio, sample_data
from gma.carto.plot import MapFrame
import matplotlib.pyplot as plt

ly = gio.open_vector(sample_data.path('counties'))

fig = plt.figure(figsize = (10, 4.4), facecolor = 'white')
ax_l = fig.add_axes([0.03, 0.03, 0.44, 0.94])
ax_r = fig.add_axes([0.53, 0.03, 0.44, 0.94])

mf_l = MapFrame(ax = ax_l)
mf_l.add_vector(ly, facecolors = '#CFE3F7', edgecolors = '#6E86A8',
                linewidths = 0.8)

mf_r = MapFrame(ax = ax_r)
pv = mf_r.add_vector(ly, field = 'NAME', method = 'unique')
lg = pv.add_legend(loc = (0.02, 0.02), title = 'County')

print(len(fig.axes), mf_l.ax is ax_l, mf_r.ax is ax_r)
print(pv, len(lg.get_texts()))
fig.savefig('nested_axes.png', dpi = 200, bbox_inches = 'tight')
```

```text
2 True True
<PlotVector:vec_counties> 6
```

## Zoom window

<p>A zoom window is an Axes inside an Axes: <code>ax.inset_axes</code> places it in axes coordinates, and a second <code>MapFrame</code> draws into it. Two things to plan for. The inset has no border until <code>set_border</code> is called. And the border itself counts as an item — it covers the whole frame, so calling it brings the view back to the frame range, which is how the main map keeps its context. The inset wants the opposite: narrow it down after the last layer.</p>

```python
from gma import gio, sample_data
from gma.carto.plot import MapFrame
from gma.gio import Geometry
import matplotlib.pyplot as plt

ly = gio.open_vector(sample_data.path('counties'))
ds = gio.open_raster(sample_data.path('lst'))

ext = [93.950, 39.470, 94.050, 39.530]

fig = plt.figure(figsize = (6.6, 5.4), facecolor = 'white')
ax = fig.add_axes([0.04, 0.04, 0.92, 0.92])

mf = MapFrame(ax = ax, bounds = ext)
mf.add_vector(ly, facecolors = '#E7EEF9', edgecolors = '#8FA3BF')

box = Geometry('POLYGON ((93.9788 39.4836, 94.0212 39.4836, '
               '94.0212 39.5164, 93.9788 39.5164, '
               '93.9788 39.4836))', crs = 'WGS84')
mf.add_vector(box, facecolors = 'none', edgecolors = '#C0392B',
              linewidths = 1.4)

# The border spans the frame, so it puts the view back to the frame range
mf.set_border()
ax.set_xlim(mf.bounds[0], mf.bounds[2])
ax.set_ylim(mf.bounds[1], mf.bounds[3])

mf.add_appearance('CompassNormal1', loc = (0.04, 0.84), size = 0.10)
mf.add_appearance('ScaleBarAlternating', loc = (0.62, 0.06), size = 0.26,
                  app_kwargs = {'divisions': 4, 'subdivisions': 2})

sub = ax.inset_axes([0.71, 0.58, 0.27, 0.30])
mfs = MapFrame(ax = sub, bounds = ext)
pr = mfs.add_raster(ds, cmap = 'Spectral_r')
mfs.add_vector(ly, facecolors = 'none', edgecolors = '#2F3B4C', linewidths = 0.5)
mfs.add_vector(box, facecolors = 'none', edgecolors = '#C0392B', linewidths = 1.0)
mfs.set_border(linewidth = 0.8)
sub.set_xlim(pr.bounds[0], pr.bounds[2])
sub.set_ylim(pr.bounds[1], pr.bounds[3])

print(sub in ax.child_axes, [round(float(v), 3) for v in ax.get_xlim()])
print(pr, [round(float(v), 4) for v in pr.bounds])
fig.savefig('inset_zoom.png', dpi = 200, bbox_inches = 'tight')
```

```text
True [93.95, 94.05]
<PlotRaster:grid_lst> [93.9788, 39.4837, 94.0212, 39.5164]
```

## Two projections

<p>A national Albers is not a code but a set of parameters. <code>crs.ProjectedCoordinateSystem</code> builds one, taking the standard parallels 25 / 47 that are the Chinese convention, and the same layer can then be drawn twice: once on a geographic frame and once on the projected one. The layer itself is not modified — the reprojection inside a frame returns a new object.</p>

```python
from gma import crs
from gma.carto import inres
from gma.carto.plot import MapFrame
import matplotlib.pyplot as plt

pcs = crs.ProjectedCoordinateSystem(
    'China Albers',
    proj_method = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 105),
    gcs = 'WGS84')
print(pcs.name, pcs.type)

fig = plt.figure(figsize = (10, 5), facecolor = 'white')
ax1 = fig.add_axes([0.02, 0.04, 0.46, 0.92])
ax2 = fig.add_axes([0.52, 0.04, 0.46, 0.92])

ext = [72, 16, 136, 54]
mf1 = MapFrame(ax = ax1, bounds = ext)
mf1.add_vector(inres.WorldLayer.Country, facecolors = '#DDE5F5',
               edgecolors = '#8FA3BF', linewidths = 0.6)
mf2 = MapFrame(ax = ax2, bounds = ext, crs = pcs)
mf2.add_vector(inres.WorldLayer.Country, facecolors = '#F3E3C8',
               edgecolors = '#A8895C', linewidths = 0.6)

print(mf1.crs.name, [round(v) for v in mf1.bounds])
print(mf2.crs.name, [round(v) for v in mf2.bounds])
print(round((mf2.bounds[2] - mf2.bounds[0]) / (mf2.bounds[3] - mf2.bounds[1]), 2))
fig.savefig('two_crs.png', dpi = 200, bbox_inches = 'tight')
```

```text
China Albers projected
WGS 84 [72, 16, 136, 54]
China Albers [-3590312, 1633401, 3380077, 6221559]
1.52
```

<p>The three patterns share one property: the frame never owns the canvas. Whatever layout a figure needs — a grid of panels, a zoom window, the same region under two projections — it is <code>fig.add_axes</code> or <code>ax.inset_axes</code> plus one frame per Axes, and the styles, the scale bar and the compass keep working inside each of them.</p>
