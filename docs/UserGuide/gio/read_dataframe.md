---
title: read_dataframe
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.read_dataframe</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">read_dataframe</span><span style="font-style: italic; color: black;font-size: 120%;">(df, geom_col = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">"WGS84"</span>, encoding = <span style="color:#48566B">"WKT"</span>, gtype = <span style="color:#48566B">None</span>, **kwargs):</span></span>

<p>Read a pandas DataFrame as a Layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>df</b>: <code style="text-indent: 0em;">DataFrame</code>. </p>
<p style="margin-left: 4em;">The DataFrame to read.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>geom_col</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Geometry column, None for a layer without geometry.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or class</code>. <span style="color:#48566B;"> Default 'WGS84'</span>. </p>
<p style="margin-left: 4em;">Coordinate system of the layer.</p>
<p style="margin-left: 2em;"><b>encoding</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'WKT'</span>. </p>
<p style="margin-left: 4em;">Geometry encoding: Direct, WKT, WKB or PointFromColumns.</p>
<p style="margin-left: 2em;"><b>gtype</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Geometry type of the layer, such as Polygon.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Geometry field options, such as the x and y columns.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Layer</code>. </p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
df = ly.to_pandas(keep_geom=True)

res = gio.read_dataframe(df, geom_col='geometry', crs='EPSG:32646',
                         gtype='Polygon')

print(type(res).__name__, len(res), res.gtype)
print('crs   :', res.crs.name)
print('first :', res.get_feature(0).fields['NAME'])
```

```text
Layer 6 Polygon
crs   : WGS 84 / UTM zone 46N
first : County 1
```
