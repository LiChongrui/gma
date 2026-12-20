---
title: Feature
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.Feature</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Feature</span><span style="font-style: italic; color: black;font-size: 130%;">(geom = <span style="color:#48566B">None</span>, values = <span style="color:#48566B">[]</span>, gtype = <span style="color:#48566B">None</span>, ftypes = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">None</span>):</span></span>

<p>One feature of a layer: a geometry and its field values.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>geom</b> = <code style="text-indent: 0em;">Geometry or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Geometry of the feature. None for an empty geometry.</p>
<p style="margin-left: 2em;"><b>values</b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Field values, in the order of ftypes.</p>
<p style="margin-left: 2em;"><b>gtype</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Geometry type, such as 'Point', 'Line' or 'Polygon'. None for the</p>
<p style="margin-left: 4em;">type of geom.</p>
<p style="margin-left: 2em;"><b>ftypes</b> = <code style="text-indent: 0em;">FieldTypes or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Field definitions. None to build them from values.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate reference system of the geometry. None for no CRS.</p>

<p>Field values are read and written by name or by index: <code>ft['NAME']</code>, <code>ft[0]</code>, <code>'NAME' in ft</code>, and iteration gives (name, value) pairs.</p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ft = ly[0]

print(ft, ft.fid, len(ft.fields))
print(ft.geom.gtype)
print(tuple(round(v, 1) for v in ft.geom.bounds))

new = gio.Feature(geom=ft.geom,
                  values=list(ft.fields.values()),
                  ftypes=ft.ftypes)
print(new, new.fields['NAME'], new.fid)
```

```text
<Feature:Polygon> 0 3
Polygon
(584180.0, 4372740.0, 585380.0, 4374540.0)
<Feature:Polygon> County 1 -1
```

## Method

### copy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Copy this feature.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Feature</code>. </p>
<p style="margin-left: 4em;">An independent copy of this feature.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ft = gio.open_vector(sample_data.path('counties'))[0]
cp = ft.copy()
cp.set_fid(999)
cp['NAME'] = 'Copy of ' + ft['NAME']

print('original:', ft.fid, ft['NAME'])
print('copy    :', cp.fid, cp['NAME'])
print('same    :', cp is ft)
```

```text
original: 0 County 1
copy    : 999 Copy of County 1
same    : False
```

### plot<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ax = None, **kwargs)</span>

<p>Draw the geometry of this feature.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">Axes or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Axes to draw on. None for a new one.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Style of the collection, see matplotlib.collections.</p>
<p style="margin-left: 4em;">PolyCollection, LineCollection and PointCollection.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Axes</code>. </p>
<p style="margin-left: 4em;">The axes the feature is drawn on.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data
import matplotlib.pyplot as plt

ly = gio.open_vector(sample_data.path('counties'))
ly = ly.to_crs('EPSG:4326')
ft = ly[2]

fig, ax = plt.subplots(figsize=(5, 4))
ly.plot(ax=ax, facecolor='#EFF0FC', edgecolor='gray')
ft.plot(ax=ax, facecolor='#FFD9D9', edgecolor='red', linewidth=1.5)
ax.set_aspect('equal')
ax.xaxis.set_major_locator(plt.MaxNLocator(4))

print(type(ax).__name__)
```

```text
Axes
```

![County 3 highlighted among all counties](/img/gio/feature_plot.png)

### set_fid<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(fid)</span>

<p>Set the identifier of this feature.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>fid</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">The new identifier.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ft = gio.open_vector(sample_data.path('counties'))[0]

print('before:', ft.fid)
ft.set_fid(999)
print('after :', ft.fid)
```

```text
before: 0
after : 999
```

### set_geom<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(geom)</span>

<p>Set the geometry of this feature.</p>
<p>The geometry is copied, so this feature does not take ownership of <code>geom</code>. Field values are kept.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>geom</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The new geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ft = ly[0]

print('before:', ft.geom.gtype,
      tuple(round(v, 1) for v in ft.geom.bounds))
ft.set_geom(ly[1].geom)
print('after :', ft.geom.gtype,
      tuple(round(v, 1) for v in ft.geom.bounds))
print('name  :', ft['NAME'])
```

```text
before: Polygon (584180.0, 4372740.0, 585380.0, 4374540.0)
after : Polygon (585380.0, 4372740.0, 586580.0, 4374540.0)
name  : County 1
```

### update<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>

<p>Overwrite the geometry and field values of this feature with those of another one.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Feature</code>. </p>
<p style="margin-left: 4em;">The feature to copy from.</p>

<p>The identifier is not copied, so it becomes -1.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ft = ly[0].copy()
ft.update(ly[3])

print('name  :', ft['NAME'])
print('fid   :', ft.fid)
print('bounds:', tuple(round(v, 1) for v in ft.geom.bounds))
```

```text
name  : County 4
fid   : -1
bounds: (584180.0, 4370940.0, 585380.0, 4372740.0)
```

## Property

|Property|Type|Description|
| --- | --- | --- |
| `fid` | int | Identifier of the feature |
| `geom` | Geometry | Geometry of the feature |
| `crs` | CoordinateReferenceSystem | Coordinate system of the geometry |
| `fields` | dict | Field values as a name to value dict |
| `ftypes` | FieldTypes | Field definitions of the feature |

```python
from gma import gio, sample_data

ft = gio.open_vector(sample_data.path('counties'))[0]

print('fid   :', ft.fid)
print('geom  :', ft.geom.gtype, len(ft.geom.bounds))
print('crs   :', ft.crs.name)
print('fields:', list(ft.fields))
print('ftypes:', ft.ftypes.names)
```

```text
fid   : 0
geom  : Polygon 4
crs   : WGS 84 / UTM zone 46N
fields: ['NAME', 'CODE', 'AREA_KM2']
ftypes: ['NAME', 'CODE', 'AREA_KM2']
```
