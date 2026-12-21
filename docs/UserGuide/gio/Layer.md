---
title: Layer
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.Layer</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Layer</span><span style="font-style: italic; color: black;font-size: 130%;">(data=None, name=None, gtype=None, ftypes=None, crs=None, **kwargs):</span></span>

<p>Initialize a Layer object.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>data</b> = <code style="text-indent: 0em;">Layer, Geometry, Feature, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The source of the layer: a Layer, a Geometry or a</p>
<p style="margin-left: 4em;">Feature, a list of them, or None for an empty layer.</p>
<p style="margin-left: 2em;"><b>name</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The name of the layer. It can not be set when data</p>
<p style="margin-left: 4em;">is a Layer.</p>
<p style="margin-left: 2em;"><b>gtype</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The geometry type, such as 'Point', 'MultiPoint',</p>
<p style="margin-left: 4em;">'Line', 'MultiLine', 'Polygon' or 'MultiPolygon'.</p>
<p style="margin-left: 4em;">By default (None), the type of the data is used. It</p>
<p style="margin-left: 4em;">can not be set when data is a Layer.</p>
<p style="margin-left: 2em;"><b>ftypes</b> = <code style="text-indent: 0em;">FieldType, list, dict or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The field types of the layer, as a FieldType, a list</p>
<p style="margin-left: 4em;">of them, or a dict of field name and field type. It</p>
<p style="margin-left: 4em;">can not be set when data is a Layer.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int, class or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The coordinate reference system of the layer, as an</p>
<p style="margin-left: 4em;">EPSG code, WKT, Proj4 and other forms. It can not be</p>
<p style="margin-left: 4em;">set when data is a Layer.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other parameters passed to the geodatabase</p>
<p style="margin-left: 4em;">creation.</p>

<p>A layer is a sequence of its features: <code>ly[i]</code> gives feature <code>i</code>, <code>len(ly)</code> gives the number of features. <code>ly[i:j]</code> gives a new layer of a slice, and <code>ly.tb</code> gives statistics of the attribute table.</p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(ly.name, len(ly), ly.gtype)
print([f.name for f in ly.ftypes])
```

```text
vec_counties 6 Polygon
['NAME', 'CODE', 'AREA_KM2']
```

## Property

| Property | Type | Description |
| --- | --- | --- |
| bounds | tuple | Bounding box as (left, bottom, right, top). |
| crs | CoordinateReferenceSystem | Coordinate reference system. |
| driver | VectorDriver | Driver that opened the layer. |
| fid_col | str | Name of the FID field. |
| ftypes | FieldTypes | Field types of the layer. |
| geom_col | str | Name of the geometry field. |
| gtype | str | Geometry type, such as 'Point' or 'Polygon'. |
| link | str | Path of the layer. |
| name | str | Name of the layer. |
| spatial_filter | Geometry | Geometry used as the spatial filter. |
| tb | TableStats | Table statistics of the layer. |

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print('name    :', ly.name)
print('gtype   :', ly.gtype)
print('fid_col :', ly.fid_col)
print('geom_col:', ly.geom_col)
print('driver  :', ly.driver.name)
print('fields  :', [f.name for f in ly.ftypes])
print('crs     :', ly.crs.name)
print('bounds  :', [round(v) for v in ly.bounds])
```

```text
name    : vec_counties
gtype   : Polygon
fid_col : RowID
geom_col: geometry
driver  : ESRI Shapefile
fields  : ['NAME', 'CODE', 'AREA_KM2']
crs     : WGS 84 / UTM zone 46N
bounds  : [584180, 4370940, 587780, 4374540]
```

## Method

### add_feature<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(*features)</span>

<p>Add features to Layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>*features</b>: <code style="text-indent: 0em;">Feature</code>.</p>
<p style="margin-left: 4em;">One or more vector features.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ly = ly.copy()
print(len(ly))
ly.add_feature(ly.get_feature(1))
print(len(ly))
```

```text
6
7
```

### add_field<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(name=None, dtype='UNKNOWN', width=None, precision=None)</span>

<p>Add a field to Layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The name of the field. None for dtype name.</p>
<p style="margin-left: 2em;"><b>dtype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'UNKNOWN'</span>.</p>
<p style="margin-left: 4em;">The data type of the field. See</p>
<p style="margin-left: 4em;">`dtypes.DefinedFieldDataTypes` for valid types.</p>
<p style="margin-left: 2em;"><b>width</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Width of the field in characters. None to keep the width the</p>
<p style="margin-left: 4em;">data type gives by default.</p>
<p style="margin-left: 2em;"><b>precision</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Number of decimal digits of the field. None to keep the</p>
<p style="margin-left: 4em;">precision the data type gives by default. It takes effect on</p>
<p style="margin-left: 4em;">numeric fields only.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ly = ly.copy()
print([f.name for f in ly.ftypes])
ly.add_field('AREA_M2', 'Float')
print([f.name for f in ly.ftypes])
```

```text
['NAME', 'CODE', 'AREA_KM2']
['NAME', 'CODE', 'AREA_KM2', 'AREA_M2']
```

### copy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Copy replica to default driver.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other parameters of the translation.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Layer</code></p>
<p style="margin-left: 4em;">The result layer.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
cp = ly.copy()
print(cp.name, len(cp), cp.crs.name)
```

```text
vec_counties 6 WGS 84 / UTM zone 46N
```

### drop<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(rows=None, fields=None)</span>

<p>Drop specified features or fields.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>rows</b> = <code style="text-indent: 0em;">int, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">List of FIDs to be deleted.</p>
<p style="margin-left: 2em;"><b>fields</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">List of field names to be deleted.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ly = ly.copy()
print(len(ly), len(ly.ftypes))
ly.drop(rows = [0], fields = ['CODE'])
print(len(ly), [f.name for f in ly.ftypes])
```

```text
6 3
5 ['NAME', 'AREA_KM2']
```

### get_feature<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(row_num=0)</span>

<p>Fetch a feature by its identifier.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>row_num</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">The feature number of the feature to read.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Feature</code></p>
<p style="margin-left: 4em;">A new feature, owned by the caller.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ft = ly.get_feature(0)
print(ft.fid, ft['NAME'], round(ft['AREA_KM2'], 2))
```

```text
0 County 1 2.16
```

### interpolation<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(v_field, bounds=None, resolution=None, method='idw', ipt_opts=None, **kwargs)</span>

<p>Interpolate points into raster dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>v_field</b>: <code style="text-indent: 0em;">str</code>.</p>
<p style="margin-left: 4em;">The field to be interpolated.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bounds</b> = <code style="text-indent: 0em;">tuple</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The four boundaries of the interpolation result are</p>
<p style="margin-left: 4em;">the minimum longitude (left), the minimum latitude</p>
<p style="margin-left: 4em;">(bottom), the maximum longitude (right), and the</p>
<p style="margin-left: 4em;">maximum latitude (top). The default (None) is to</p>
<p style="margin-left: 4em;">extract the range from the input coordinate points.</p>
<p style="margin-left: 2em;"><b>resolution</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The resolution of the interpolation result. The</p>
<p style="margin-left: 4em;">default (None) is 1/10 of the minimum bounds X and</p>
<p style="margin-left: 4em;">Y difference.</p>
<p style="margin-left: 2em;"><b>method</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'idw'</span>.</p>
<p style="margin-left: 4em;">Interpolation method. Can be 'b_spline', 'idw',</p>
<p style="margin-left: 4em;">'kriging', 'natural_neighbor', 'nearest', 'rbf' and</p>
<p style="margin-left: 4em;">'trend'. For more, see smc.interp.</p>
<p style="margin-left: 2em;"><b>ipt_opts</b> = <code style="text-indent: 0em;">dict or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Interpolation parameters. Corresponding to the</p>
<p style="margin-left: 4em;">interpolation method.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other parameters of the raster translation.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset, dict</code></p>
<p style="margin-left: 4em;">Contains the raster dataset and other interpolation</p>
<p style="margin-left: 4em;">results. The keys are the names of the results, and</p>
<p style="margin-left: 4em;">the values are the corresponding raster datasets or</p>
<p style="margin-left: 4em;">other results.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio, sample_data

ar = np.genfromtxt(sample_data.path('sites'),
                   delimiter = ',', skip_header = 1,
                   usecols = (3, 4, 6))
wkt = ['POINT(%f %f)' % (x, y) for x, y in ar[:, :2]]

ly = gio.Layer(data = wkt, crs = 'EPSG:32646')
ly.add_field('PR', 'Float')
for i in range(len(ly)):
    ft = ly.get_feature(i)
    ft['PR'] = float(ar[i, 2])
    ly.set_feature(ft)

ds = ly.interpolation('PR', resolution = 200)[0]
print(ds.shape, ds.dtype)
print(round(float(ds.to_numpy().max()), 1))
```

```text
(1, 16, 17) Float64
286.1
```

### plot<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ax=None, **kwargs)</span>

<p>Make plots of Layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">None or matplotlib.axes.Axes</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">A matplotlib subplot. If None, a default axes will</p>
<p style="margin-left: 4em;">be created.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other plotting parameters. For more, see:</p>
<p style="margin-left: 4em;">matplotlib.collections.PolyCollection,</p>
<p style="margin-left: 4em;">LineCollection or PointCollection.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">matplotlib.axes.Axes</code></p>
<p style="margin-left: 4em;">The axes the layer is plotted on.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ax = ly.plot()
print(type(ax).__name__, ax.name)
```

```text
GeoAxes geo_axes
```

### set_feature<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(feature, fid=None)</span>

<p>Rewrite an existing feature. The feature is created when the fid does not exist.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>feature</b>: <code style="text-indent: 0em;">Feature</code>.</p>
<p style="margin-left: 4em;">A vector feature.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>fid</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The FID added to the layer. Defaults to the</p>
<p style="margin-left: 4em;">feature's FID.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ly = ly.copy()
ft = ly.get_feature(0)
ft['NAME'] = 'Renamed'
ly.set_feature(ft)
print(ly.get_feature(0)['NAME'])
```

```text
Renamed
```

### set_spatial_filter<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(geom=None)</span>

<p>Set the spatial filter of the layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>geom</b> = <code style="text-indent: 0em;">Geometry, Feature or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The geometry used as the spatial filter. By default</p>
<p style="margin-left: 4em;">(None), the spatial filter is cleared.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
print(len(ly))
ly.set_spatial_filter(ly.get_feature(0).geom)
print(len(ly))
ly.set_spatial_filter(None)
print(len(ly))
```

```text
6
4
6
```

### to_file<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(out_dst, driver='ESRI Shapefile', layer_name=None, mode=None, **kwargs)</span>

<p>Save Layer as a vector file.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>.</p>
<p style="margin-left: 4em;">The output vector file path.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>driver</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'ESRI Shapefile'</span>.</p>
<p style="margin-left: 4em;">Output file driver. For other drivers, see the</p>
<p style="margin-left: 4em;">driver classes.</p>
<p style="margin-left: 2em;"><b>layer_name</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Output layer name. Default(None) is the self name.</p>
<p style="margin-left: 2em;"><b>mode</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Access mode. Default(None) is 'creation', other</p>
<p style="margin-left: 4em;">supported modes are 'update', 'append', 'upsert'</p>
<p style="margin-left: 4em;">and 'overwrite'.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other parameters of the translation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import os, tempfile
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
dst = os.path.join(tempfile.gettempdir(), 'ly.shp')
if os.path.exists(dst):
    os.remove(dst)
ly.to_file(dst)
out = gio.open_vector(dst)
print(out.gtype, len(out), out.crs.name)
```

```text
Polygon 6 WGS 84 / UTM zone 46N
```

### to_dataset<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(resolution=1, field=None, bounds=None, nodata=None, **kwargs)</span>

<p>Translate this layer into a dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>resolution</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>.</p>
<p style="margin-left: 4em;">Resolution of the dataset.</p>
<p style="margin-left: 2em;"><b>field</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The field to be translated. By default (None), the</p>
<p style="margin-left: 4em;">dataset will be generated with 0 and 1.</p>
<p style="margin-left: 2em;"><b>bounds</b> = <code style="text-indent: 0em;">tuple</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The four boundaries of the result are the minimum</p>
<p style="margin-left: 4em;">longitude (left), the minimum latitude (bottom),</p>
<p style="margin-left: 4em;">the maximum longitude (right), and the maximum</p>
<p style="margin-left: 4em;">latitude (top). The default (None) is the bounds of</p>
<p style="margin-left: 4em;">the input Layer.</p>
<p style="margin-left: 2em;"><b>nodata</b> = <code style="text-indent: 0em;">float or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">The output dataset nodata value. By default (None),</p>
<p style="margin-left: 4em;">the nodata value is automatically calculated.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other parameters passed to the raster creation.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The dataset converted from the layer.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
kw = dict(field = 'AREA_KM2', nodata = -1)
ds = ly.to_dataset(resolution = 100, **kw)
ar = ds.to_numpy()
print(ds.shape, ds.dtype, round(float(ar.max()), 2))
```

```text
(1, 36, 36) Float32 2.16
```

### to_bytearray<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(keep_geom=False, keep_fields=True)</span>

<p>Read vector attribute table to a bytearray.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>keep_geom</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>.</p>
<p style="margin-left: 4em;">Whether to export the geometry in WKT format.</p>
<p style="margin-left: 2em;"><b>keep_fields</b> = <code style="text-indent: 0em;">bool or list</code>. <span style="color:#48566B;"> Default True</span>.</p>
<p style="margin-left: 4em;">Whether to retain attribute table fields. If list,</p>
<p style="margin-left: 4em;">it specifies the field names to be retained.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">bytearray</code></p>
<p style="margin-left: 4em;">The layer in bytes.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
print(len(ly.to_bytearray()))
print(len(ly.to_bytearray(keep_geom = True)))
```

```text
122
665
```

### to_pandas<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(keep_geom=False, keep_fields=True, **kwargs)</span>

<p>Read vector attribute table to a pandas DataFrame.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>keep_geom</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>.</p>
<p style="margin-left: 4em;">Whether to export the geometry in WKT format.</p>
<p style="margin-left: 2em;"><b>keep_fields</b> = <code style="text-indent: 0em;">bool or list</code>. <span style="color:#48566B;"> Default True</span>.</p>
<p style="margin-left: 4em;">Whether to retain attribute table fields. If list,</p>
<p style="margin-left: 4em;">it specifies the field names to be retained.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other parameters passed to pd.read_csv.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">DataFrame</code></p>
<p style="margin-left: 4em;">The layer as a pandas DataFrame.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
df = ly.to_pandas()
print(df.shape, list(df.columns))
```

```text
(6, 3) ['NAME', 'CODE', 'AREA_KM2']
```
