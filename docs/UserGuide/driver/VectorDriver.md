---
title: VectorDriver
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.driver.VectorDriver</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">VectorDriver</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"ESRI Shapefile"</span>):</span></span>

<p>A driver that opens and creates vector data sources.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'ESRI Shapefile'</span>. </p>
<p style="margin-left: 4em;">Name of a vector driver. A name that is not a vector driver raises an error.</p>

## Example

```python
from gma import driver, sample_data

vd = driver.VectorDriver('ESRI Shapefile')

print(vd)
print('dimension   :', vd.dimension)
print('multi layers:', vd.multi_layers)

gdb = vd.open(sample_data.path('counties'))
print('layers      :', gdb.layer_count, gdb.layer_names)

new = vd.create(None)
print('created     :', type(new).__name__, new.layer_count)
```

```text
ESRI Shapefile - Vector
dimension   : XYZM
multi layers: False
layers      : 1 ['vec_counties']
created     : GeoDatabase 0
```

## Method

### create<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(out_dst)</span>

<p>Create a new GeoDatabase with this driver.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">Path of the geo database to create. None for memory.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>GeoDatabase</b></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

vd = driver.VectorDriver('ESRI Shapefile')

gdb = vd.create(None)

print(type(gdb).__name__)
print(gdb.driver.name, '|', gdb.layer_count)
```

```text
GeoDatabase
ESRI Shapefile | 0
```

### open<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(in_src, sibling_files = [])</span>

<p>Open a data source of this driver as a GeoDatabase.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_src</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">Name of the file to open.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>sibling_files</b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">A list of filenames that are auxiliary to the main filename.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>GeoDatabase</b></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver, sample_data

vd = driver.VectorDriver('ESRI Shapefile')

gdb = vd.open(sample_data.path('counties'))
ly = gdb.get_layer(0)

print('name  :', ly.name)
print('count :', len(ly))
print('gtype :', ly.gtype)
print('ftypes:', [f.name for f in ly.ftypes])
```

```text
name  : vec_counties
count : 6
gtype : Polygon
ftypes: ['NAME', 'CODE', 'AREA_KM2']
```

### set_creation_options<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Set creation options on this driver. Option names are validated against <code style="text-indent: 0em;">creation_options_info</code>, and the values are used by the next <code style="text-indent: 0em;">create</code> call.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Creation option names and values, for example <code style="text-indent: 0em;">ENCODING = 'GBK'</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

vd = driver.VectorDriver('ESRI Shapefile')

print('default:', vd.creation_options)

vd.set_creation_options(ENCODING = 'GBK')
print('changed:', vd.creation_options)
print('options:', len(vd.creation_options_info))
print('has SHPT, ENCODING:', 'SHPT' in vd.creation_options_info,
      'ENCODING' in vd.creation_options_info)
```

```text
default: {'ENCODING': 'UTF-8'}
changed: {'ENCODING': 'GBK'}
options: 8
has SHPT, ENCODING: True True
```

### set_open_options<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Set open options on this driver. Option names are validated against <code style="text-indent: 0em;">open_options_info</code>, and the values are used by the next <code style="text-indent: 0em;">open</code> call.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Open option names and values, for example <code style="text-indent: 0em;">ENCODING = 'UTF-8'</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

vd = driver.VectorDriver('ESRI Shapefile')

print('default:', vd.open_options)

opts = sorted(vd.open_options_info)
print('options:', len(opts), opts[:2])

vd.set_open_options(ENCODING = 'GBK')
print('changed:', vd.open_options)
```

```text
default: {'ENCODING': 'UTF-8'}
options: 6 ['ADJUST_GEOM_TYPE', 'ADJUST_TYPE']
changed: {'ENCODING': 'GBK'}
```

## Property

| Property | Type | Description |
| --- | --- | --- |
| `category` | str | Driver category, always `Vector` for this class. |
| `creation_ftypes` | list | Field types the driver can create. |
| `creation_options` | dict | Current values of the creation options. |
| `creation_options_info` | dict | All creation options, their types and allowed values. |
| `creatable` | bool | Whether a data source can be created with this driver. |
| `dimension` | str | Dimensions the driver accepts, such as `XY`, `XYZ`, `XYZM`. |
| `extension` | str | Default file extension. |
| `extensions` | list | All file extensions. |
| `is_raster` | bool | Whether it is a raster driver, always `False`. |
| `is_vector` | bool | Whether it is a vector driver, always `True`. |
| `long_name` | str | Long name of the driver. |
| `multi_layers` | bool | Whether the driver supports more than one layer in one data source. |
| `name` | str | Short name of the driver. |
| `open_options` | dict | Current values of the open options. |
| `open_options_info` | dict | All open options, their types and allowed values. |
| `sql_dialects` | list | SQL dialects the driver supports. |
| `transformable` | bool | Whether the driver is creatable, so a layer can be written out. |
| `updatable` | bool | Whether a data source can be updated with this driver. |
| `virtualio` | bool | Whether the driver supports virtual data sources. |

```python
from gma import driver

vd = driver.VectorDriver('ESRI Shapefile')

print('name      :', vd.name, '| ext:', vd.extension)
print('category  :', vd.category, vd.is_raster, vd.is_vector)
print('extensions:', vd.extensions)
print('caps      :', vd.creatable, vd.updatable, vd.virtualio)
print('fields    :', vd.creation_ftypes)
print('dimension :', vd.dimension, '| sql dialects:', vd.sql_dialects)
```

```text
name      : ESRI Shapefile | ext: shp
category  : Vector False True
extensions: ['shp', 'dbf', 'shz', 'shp.zip']
caps      : True True True
fields    : ['Integer', 'Integer64', 'Real', 'String', 'Date']
dimension : XYZM | sql dialects: []
```
