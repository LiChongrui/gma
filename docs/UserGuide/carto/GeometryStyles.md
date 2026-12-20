---
title: GeometryStyles
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.plot.GeometryStyles</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GeometryStyles</span><span style="font-style: italic; color: black;font-size: 130%;">(pointmarkers = <span style="color:#48566B">"o"</span>, pointsizes = <span style="color:#48566B">None</span>, ax = <span style="color:#48566B">None</span>, **kwargs)):</span></span>

<p>Style table of vector geometries: polygons, lines and points.</p>
<p>Main entry: <code>from gma.carto.plot import GeometryStyles</code>.</p>
<p>Every column of <code>info</code> may be a single value or a list. A list is
cycled over the rows, so the features of a layer take the styles in turn.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>facecolors</b> = <code style="text-indent: 0em;">str, tuple, list or None</code>. <span style="color:#48566B;"> Default '#BED2FF'</span>. </p>
<p style="margin-left: 4em;">Polygon fill color. Only for 'Polygon' or 'Point' geometries. If it is a list,</p>
<p style="margin-left: 4em;">assign a different color to each style. For more, matplotlib.colors.</p>
<p style="margin-left: 2em;"><b>edgecolors</b> = <code style="text-indent: 0em;">str, tuple, list or None</code>. <span style="color:#48566B;"> Default '#B2B2B2'</span>. </p>
<p style="margin-left: 4em;">The edge or line color. If it is a list, assign a different color to each style.</p>
<p style="margin-left: 4em;">For more, matplotlib.colors.</p>
<p style="margin-left: 2em;"><b>hatchs</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Polygon fill style. Only for 'Polygon' geometries. May be {'/', '\', '|',</p>
<p style="margin-left: 4em;">'-', '+', 'x', 'o', 'O', '.', '*'} or a combination thereof.</p>
<p style="margin-left: 4em;">If it is a list, assign a different hatch to each style. For more, matplotlib.hatch.</p>
<p style="margin-left: 2em;"><b>hatchs_linewidths</b> = <code style="text-indent: 0em;">float, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Hatch line width. Only for 'Polygon' geometries. If it is a list, assign a</p>
<p style="margin-left: 4em;">different line width to each hatch.</p>
<p style="margin-left: 2em;"><b>linewidths</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The edge or line width. If it is a list, assign a different line width to each</p>
<p style="margin-left: 4em;">style. Default(None) matplotlib.pyplot.rcParams['lines.linewidth'].</p>
<p style="margin-left: 2em;"><b>linestyles</b> = <code style="text-indent: 0em;">str, list or tuple</code>. <span style="color:#48566B;"> Default 'solid'</span>. </p>
<p style="margin-left: 4em;">The edge or line style. Only for 'Polygon' or 'Line' geometries. May be</p>
<p style="margin-left: 4em;">{'-', '--', '-.', ':', '', (offset, on-off-seq), ...}. If it is a list,</p>
<p style="margin-left: 4em;">assign a different line style to each style. For more, matplotlib.lines.lineStyles.</p>
<p style="margin-left: 2em;"><b>pointmarkers</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default 'o'</span>. </p>
<p style="margin-left: 4em;">The point marker. Only for 'Point' geometries. If it is a list, assign a</p>
<p style="margin-left: 4em;">different marker to each style. For more, matplotlib.lines.lineMarkers.</p>
<p style="margin-left: 2em;"><b>pointsizes</b> = <code style="text-indent: 0em;">float, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The point size. Only for 'Point' geometries. If it is a list, assign a</p>
<p style="margin-left: 4em;">different size to each style.</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">matplotlib.axes.Axes or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">A matplotlib subplot that points are measured on. If None, take the</p>
<p style="margin-left: 4em;">subplot of the map frame when the style is plotted.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to matplotlib.collections.Collection.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Attributes:</p>
<p style="margin-left: 2em;"><b>info</b>: <code style="text-indent: 0em;">pandas.DataFrame</code>. </p>
<p style="margin-left: 4em;">One row per style group, with the columns facecolors,</p>
<p style="margin-left: 4em;">edgecolors, hatchs, hatchs_linewidths, linewidths,</p>
<p style="margin-left: 4em;">linestyles, pointmarkers, pointsizes, plus the key columns</p>
<p style="margin-left: 4em;">polygon_keys, line_keys and point_keys filled by the builders.</p>

## Method

### build_polygons<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Build the polygon collections of the style table, one collection per hatch and edge color group.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">dict of matplotlib.collections.PolyCollection</code>. </p>

### build_lines<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Build the line collection of the style table. All rows share one collection, the line styles apply feature by feature.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">dict of matplotlib.collections.LineCollection</code>. </p>

### build_points<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Build the point collections of the style table, one collection per marker, fill color and edge color group.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">dict of matplotlib.collections.PointCollection</code>. </p>

<p>Owns the style columns shared by <code>MapFrame.add_vector</code> and
<code>PlotVector.plot</code>.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data
from gma.carto.plot import GeometryStyles, MapFrame

ly = gio.open_vector(sample_data.path('counties'))
mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
pv = mf.add_vector(ly)
style = GeometryStyles(facecolors = ['#BED2FF', '#FFE3C6'],
                       hatchs = ['', '//'], linewidths = 0.5)
print(len(style.info), style.info['hatchs'].to_list())
colls = pv.plot(style)
print(len(colls), type(colls[0]).__name__)
mf.ax.figure.savefig('counties.png', dpi = 300, bbox_inches = 'tight')
```

```text
2 ['', '//']
2 PolyCollection
```
