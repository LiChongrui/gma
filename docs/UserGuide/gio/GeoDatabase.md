---
title: GeoDatabase
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.GeoDatabase</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GeoDatabase</span><span style="font-style: italic; color: black;font-size: 130%;">(data = <span style="color:#48566B">None</span>, driver = <span style="color:#48566B">None</span>, out_dst = <span style="color:#48566B">None</span>):</span></span>

<p>A file holding one or more layers or datasets.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>data</b> = <code style="text-indent: 0em;">str, GeoDatabase or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">File to open, or an existing GeoDatabase. None for a new empty</p>
<p style="margin-left: 4em;">database.</p>
<p style="margin-left: 2em;"><b>driver</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Driver of the new database. Only used when data is None.</p>
<p style="margin-left: 2em;"><b>out_dst</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Output file of the new database. Only used when data is None.</p>

<p>A database is also a sequence of its items: <code>gdb[i]</code>, <code>gdb['name']</code> and iteration give raster datasets first, then vector layers.</p>

## Example


```python
from gma import gio, sample_data

gdb = gio.open_file(sample_data.path('counties'))

print('name    :', gdb.name)
print('driver  :', gdb.driver)
print('layers  :', gdb.layer_names, gdb.layer_count)
print('datasets:', gdb.dataset_names, gdb.dataset_count)
```

```text
name    : vec_counties
driver  : ESRI Shapefile - Vector
layers  : ['vec_counties'] 1
datasets: [] 0
```

## Method

### add_layer<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(layer, new_name = None, over_write = False, **kwargs)</span>

<p>Add a layer to this database.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>layer</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">The layer to add.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>new_name</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Name of the new layer inside the database. None for the name of</p>
<p style="margin-left: 4em;">layer.</p>
<p style="margin-left: 2em;"><b>over_write</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to replace a layer with the same name.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other options of the translation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import os, tempfile
from gma import gio, sample_data

dst = os.path.join(tempfile.gettempdir(), 'gma_gdb_add.gpkg')
if os.path.exists(dst):
    os.remove(dst)

gdb = gio.GeoDatabase(driver='GPKG', out_dst=dst)
gdb.create_layer('cities', crs='WGS84', gtype='Point')

ly = gio.open_vector(sample_data.path('counties'))
gdb.add_layer(ly, new_name='counties')

print(gdb.layer_names)
print('counties:', len(gdb.get_layer('counties')))
```

```text
['cities', 'counties']
counties: 6
```

### create_layer<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(name=None, crs=None, gtype='Polygon', options=None)</span>

<p>Create an empty layer in this database.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Name of the new layer. None for a random name.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or CoordinateReferenceSystem</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate system of the new layer. None for no CRS.</p>
<p style="margin-left: 2em;"><b>gtype</b> = <code style="text-indent: 0em;">str or int</code>. <span style="color:#48566B;"> Default 'Polygon'</span>. </p>
<p style="margin-left: 4em;">Geometry type of the new layer.</p>
<p style="margin-left: 2em;"><b>options</b> = <code style="text-indent: 0em;">dict or list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Creation options of the layer, empty for the options of driver.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Layer</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import os, tempfile
from gma import gio

dst = os.path.join(tempfile.gettempdir(), 'gma_gdb_create.gpkg')
if os.path.exists(dst):
    os.remove(dst)

gdb = gio.GeoDatabase(driver='GPKG', out_dst=dst)
print('before:', gdb.layer_names)

ly = gdb.create_layer('cities', crs='WGS84', gtype='Point')
print('after :', gdb.layer_names)
print('layer :', ly.name, ly.gtype, ly.crs.name)
```

```text
before: []
after : ['cities']
layer : cities Point WGS 84
```

### delete_layer<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(name_or_id)</span>

<p>Delete one layer from this database.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>name_or_id</b>: <code style="text-indent: 0em;">int or str</code>. </p>
<p style="margin-left: 4em;">Layer id or name in the database.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import os, tempfile
from gma import gio

dst = os.path.join(tempfile.gettempdir(), 'gma_gdb_delete.gpkg')
if os.path.exists(dst):
    os.remove(dst)

gdb = gio.GeoDatabase(driver='GPKG', out_dst=dst)
gdb.create_layer('cities', crs='WGS84', gtype='Point')
print('before:', gdb.layer_names)

gdb.delete_layer('cities')
print('after :', gdb.layer_names)
```

```text
before: ['cities']
after : []
```

### get_dataset<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(name_or_id = 0)</span>

<p>Get one raster dataset from this database.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name_or_id</b> = <code style="text-indent: 0em;">int or str</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Dataset id or name in the database.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Dataset</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gdb = gio.open_file(sample_data.path('dem'))

ds = gdb.get_dataset(0)
print(type(ds).__name__, ds.name, ds.shape, ds.dtype)
```

```text
Dataset grid_dem (1, 120, 120) Float32
```

### get_layer<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(name_or_id = 0)</span>

<p>Get one layer from this database.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name_or_id</b> = <code style="text-indent: 0em;">int or str</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Layer id or name in the database.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Layer</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gdb = gio.open_file(sample_data.path('counties'))

ly = gdb.get_layer('vec_counties')
print(ly.name, ly.gtype, len(ly))
print(tuple(round(v, 1) for v in ly.bounds))
```

```text
vec_counties Polygon 6
(584180.0, 4370940.0, 587780.0, 4374540.0)
```

### iteritems<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(category = None, **kwargs)</span>

<p>Iterate over layers and raster datasets.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>category</b> = <code style="text-indent: 0em;">int, str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">'Layer' or 0 for vector layers, 'Dataset' for raster datasets,</p>
<p style="margin-left: 4em;">None for both.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Passed to the reader of each item.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gdb = gio.open_file(sample_data.path('dem'))
gdb2 = gio.open_file(sample_data.path('counties'))

for item in gdb.iteritems('Dataset'):
    print(type(item).__name__, item.name)

for item in gdb2.iteritems(0):
    print(type(item).__name__, item.name, len(item))
```

```text
Dataset grid_dem
Layer vec_counties 6
```

### query<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(expr, tran_opts=None, **kwargs)</span>

<p>Query a layer of this database with an SQL expression.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>expr</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The sql(ite) query string to evaluate.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>tran_opts</b> = <code style="text-indent: 0em;">dict or None</code>. <span style="color:#48566B;"> Default None</span>. </p>

<p style="margin-left: 4em;">Options of the translation that carries the result.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Layer</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gdb = gio.open_file(sample_data.path('counties'))

res = gdb.query('SELECT * FROM vec_counties WHERE CODE > 3')
print(res.gtype, len(res))
print(tuple(round(v, 1) for v in res.bounds))
```

```text
Polygon 3
(584180.0, 4370940.0, 587780.0, 4372740.0)
```

## Property

|Property|Type|Description|
| --- | --- | --- |
| `name` | str | Name of this database |
| `link` | str | Path of this database |
| `driver` | VectorDriver | Driver of this database |
| `files` | list | Files of this database |
| `info` | dict | Source metadata of this database |
| `layer_count` | int | Number of vector layers |
| `layer_names` | list | Name of each vector layer |
| `dataset_count` | int | Number of raster datasets |
| `dataset_names` | list | Name of each raster dataset |


```python
import os
from gma import gio, sample_data

gdb = gio.open_file(sample_data.path('counties'))

print('name    :', gdb.name)
print('link    :', os.path.basename(gdb.link))
print('driver  :', gdb.driver.name, gdb.driver.category)
print('files   :', [os.path.basename(f) for f in gdb.files])
print('layers  :', gdb.layer_count, gdb.layer_names)
print('datasets:', gdb.dataset_count, gdb.dataset_names)
print('info    :', gdb.info['driverShortName'], gdb.info['size'])
```

```text
name    : vec_counties
link    : vec_counties.shp
driver  : ESRI Shapefile Vector
files   : ['vec_counties.shp', 'vec_counties.shx', 'vec_counties.dbf', 'vec_counties.prj']
layers  : 1 ['vec_counties']
datasets: 0 []
info    : ESRI Shapefile [512, 512]
```
