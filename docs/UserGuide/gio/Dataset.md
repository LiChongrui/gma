---
title: Dataset
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.Dataset</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Dataset</span><span style="font-style: italic; color: black;font-size: 130%;">(data=None, shape=None, crs=None, geo_transform=None, dtype=None, nodata=None, metadata={}, **kwargs):</span></span>

<p>Create a Dataset object.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>data</b> = <code style="text-indent: 0em;">Dataset, np.ndarray, list, tuple or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Input data: an existing dataset, or an array of values. None for a</p>
<p style="margin-left: 4em;">new dataset built from shape.</p>
<p style="margin-left: 2em;"><b>shape</b> = <code style="text-indent: 0em;">tuple or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Shape of a new dataset: (rows, columns) for one band, or</p>
<p style="margin-left: 4em;">(bands, rows, columns). Required when data is None.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Coordinate system of the dataset. None for no coordinate system.</p>
<p style="margin-left: 2em;"><b>geo_transform</b> = <code style="text-indent: 0em;">tuple or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Geo transform as (x min, x res, x rot, y max, y rot, y res). None</p>
<p style="margin-left: 4em;">for no geo transform.</p>
<p style="margin-left: 2em;"><b>dtype</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Data type of the raster, e.g. 'Byte', 'Int16' or 'Float32'. None</p>
<p style="margin-left: 4em;">for the type of data.</p>
<p style="margin-left: 2em;"><b>nodata</b> = <code style="text-indent: 0em;">float or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Nodata value of the raster.</p>
<p style="margin-left: 2em;"><b>metadata</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {}</span>.</p>
<p style="margin-left: 4em;">Metadata to add.</p>

<p>A dataset is a sequence of its bands: <code>ds[i]</code> gives band <code>i</code>, <code>len(ds)</code> gives the number of bands, and a slice such as <code>ds[i, r0:r1, c0:c1]</code> gives a window of the raster.</p>

## Example

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('lst'))

print('name  :', ds.name)
print('shape :', ds.shape)
print('dtype :', ds.dtype)
print('crs   :', ds.crs.name)
```

```text
name  : grid_lst
shape : (1, 120, 120)
dtype : Float32
crs   : WGS 84 / UTM zone 46N
```

## Property

| Property | Type | Description |
| --- | --- | --- |
| blocks | tuple | Natural block size as (rows, columns). |
| bounds | tuple | Bounding box as (minx, miny, maxx, maxy). |
| compression | str | Compression of the raster file. |
| crs | CoordinateReferenceSystem | Coordinate system. |
| driver | RasterDriver | Driver of this dataset. |
| dtype | dtypes.RasterDType | Data type of the raster. |
| gcps | tuple | Ground control points. |
| geo_transform | tuple | Geo transform as 6 values. |
| link | str | Path of this dataset. |
| metadata | dict | Metadata of this dataset. |
| name | str | Name of this dataset. |
| nodata | float or None | Nodata value of the bands. |
| resolution | tuple | Resolution as (x, y). |
| shape | tuple | Shape as (bands, rows, columns). |
| statistics | dict | Statistics of the bands. |

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))

print('name       :', ds.name)
print('driver     :', ds.driver.name)
print('dtype      :', ds.dtype)
print('crs        :', ds.crs.name)
print('shape      :', ds.shape)
print('resolution :', ds.resolution)
print('bounds     :', ds.bounds)
print('nodata     :', ds.nodata)
print('blocks     :', ds.blocks)
```

```text
name       : grid_dem
driver     : GTiff
dtype      : Float32
crs        : WGS 84 / UTM zone 46N
shape      : (1, 120, 120)
resolution : (30.0, 30.0)
bounds     : (584280.0, 4371040.0, 587880.0, 4374640.0)
nodata     : None
blocks     : {'Band1': [120, 17]}
```

## Method

### algebraic<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(agg_fun, block=(None, 2048, 2048), sel_bands=None, scr_nodata=None, dst_nodata=None, **kwargs)</span>

<p>Apply an aggregate function to the blocks of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>agg_fun</b>: <code style="text-indent: 0em;">def</code>.</p>
<p style="margin-left: 4em;">Function applied to the arrays of one block, e.g.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>block</b> = <code style="text-indent: 0em;">tuple</code>. <span style="color:#48566B;"> Default (None, 2048, 2048)</span>.</p>
<p style="margin-left: 4em;">Block sizes of bands, rows and columns. None for all of them.</p>
<p style="margin-left: 2em;"><b>sel_bands</b> = <code style="text-indent: 0em;">list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to calculate. None for all bands.</p>
<p style="margin-left: 2em;"><b>scr_nodata</b> = <code style="text-indent: 0em;">float or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Nodata value of the source data.</p>
<p style="margin-left: 2em;"><b>dst_nodata</b> = <code style="text-indent: 0em;">float or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Nodata value of the result. None for scr_nodata.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The dataset holding the results.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('lst'))
out = ds.algebraic(lambda in_ar: in_ar[0] + 10)
print(out.shape, round(float(out.to_numpy().max()), 2))
```

```text
(1, 120, 120) 315.07
```

### clip<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(layer, **kwargs)</span>

<p>Clip this dataset by the area of another item.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>layer</b>: <code style="text-indent: 0em;">Layer, Feature, Geometry or str</code>.</p>
<p style="margin-left: 4em;">The item whose area is kept.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The clipped dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('lst'))
ly = gio.open_vector(sample_data.path('counties'))
out = ds.clip(ly)
print(out.shape, out.crs.name)
```

```text
(1, 120, 120) WGS 84 / UTM zone 46N
```

### extent<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Bounding rectangle of this dataset as a layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Layer</code></p>
<p style="margin-left: 4em;">The rectangle as a polygon layer.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('lst'))
ly = ds.extent()
print(ly.gtype, [round(v, 1) for v in ly.bounds])
```

```text
Polygon [584180.0, 4370940.0, 587780.0, 4374540.0]
```

### gen_lonlat<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Generate the longitude and latitude raster of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">Two bands: longitude and latitude.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('lst'))
out = ds.gen_lonlat()
lon, lat = out.to_numpy()
print(out.shape, round(float(lon.min()), 2))
print(round(float(lat.min()), 2))
```

```text
(2, 120, 120) 93.98
39.48
```

### isopleth<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(interval=50, base=0, band=1, **kwargs)</span>

<p>Generate isopleths of equal value from one band.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>interval</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 50.0</span>.</p>
<p style="margin-left: 4em;">Interval between two isopleths.</p>
<p style="margin-left: 2em;"><b>base</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.0</span>.</p>
<p style="margin-left: 4em;">Offset of the first isopleth from zero.</p>
<p style="margin-left: 2em;"><b>band</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>.</p>
<p style="margin-left: 4em;">Band used for the calculation, starting from 1.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Layer</code></p>
<p style="margin-left: 4em;">The isopleths as a line layer.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
iso = ds.isopleth(interval=200)
print(iso.gtype, len(iso))
```

```text
MultiLineString 2
```

### reclassify<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(remap, method='Range', **kwargs)</span>

<p>Reclassify the values of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>remap</b>: <code style="text-indent: 0em;">dict</code>.</p>
<p style="margin-left: 4em;">Mapping of the old values or ranges to the new values, e.g.</p>
<p style="margin-left: 4em;">{1000: 1, 2000: 2, 3000: 3}. Keys holding nan are rejected.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>method</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Range'</span>.</p>
<p style="margin-left: 4em;">How values are matched:</p>
<p style="margin-left: 4em;">- 'Range': a value maps by the range whose upper bound it falls in.</p>
<p style="margin-left: 4em;">- 'Unique': only values equal to a key are mapped.</p>
<p style="margin-left: 4em;">Values without a mapping become the nodata value.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The reclassified dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
remap = {1400: 1, 1450: 2, 1500: 3}
out = ds.reclassify(remap)
ar = out.to_numpy()
print(out.shape, [int((ar == v).sum()) for v in (1, 2, 3)])
```

```text
(1, 120, 120) [6838, 6649, 913]
```

### resample<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(resolution, method='Nearest', **kwargs)</span>

<p>Change the resolution of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>resolution</b>: <code style="text-indent: 0em;">float or list</code>.</p>
<p style="margin-left: 4em;">Target resolution as (x, y), or one value for both.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>method</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Nearest'</span>.</p>
<p style="margin-left: 4em;">Resampling method: 'Nearest', 'Bilinear', 'Cubic', 'CubicSpline',</p>
<p style="margin-left: 4em;">'Lanczos', 'Average', 'RMS' or 'Mode'.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The resampled dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
out = ds.resample(60)
print(out.shape, out.resolution)
```

```text
(1, 60, 60) (60.0, 60.0)
```

### shift<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(distance=1)</span>

<p>Shift this dataset by a distance. Warning: this method changes the data in place.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>distance</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 1</span>.</p>
<p style="margin-left: 4em;">Shift distance as (x, y), or one value for both.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ds = gio.Dataset(data=np.zeros((1, 4, 4), dtype=np.uint8))
ds.set_geo_transform((100.0, 0.5, 0.0, 40.0, 0.0, -0.5))
print(ds.bounds)
ds.shift(1.0)
print(ds.bounds)
```

```text
(100.0, 38.0, 102.0, 40.0)
(101.0, 39.0, 103.0, 41.0)
```

### to_crs<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(crs, **kwargs)</span>

<p>Reproject this dataset to another coordinate system.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>crs</b>: <code style="text-indent: 0em;">str, int or CoordinateReferenceSystem</code>.</p>
<p style="margin-left: 4em;">The target coordinate system.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The reprojected dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
out = ds.to_crs('EPSG:4326')
print(out.shape, out.crs.name)
```

```text
(1, 105, 136) WGS 84
```

### to_dtype<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(dtype, **kwargs)</span>

<p>Convert the data type of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>dtype</b>: <code style="text-indent: 0em;">str</code>.</p>
<p style="margin-left: 4em;">Data type of the result, e.g. 'Byte', 'Int16', 'Float32'.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Dataset</code></p>
<p style="margin-left: 4em;">The converted dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
out = ds.to_dtype('Int16')
print(ds.dtype, out.dtype)
```

```text
Float32 Int16
```

### to_layer<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(field=None, band=1, gtype='Polygon', mask=False, **kwargs)</span>

<p>Convert this dataset into a vector layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>field</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Field name of the values. None for band.</p>
<p style="margin-left: 2em;"><b>band</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>.</p>
<p style="margin-left: 4em;">Band used for the values, starting from 1.</p>
<p style="margin-left: 2em;"><b>gtype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Polygon'</span>.</p>
<p style="margin-left: 4em;">Geometry type: 'Point', 'Line', 'Polygon' or a multi type.</p>
<p style="margin-left: 2em;"><b>mask</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>.</p>
<p style="margin-left: 4em;">Whether to build a mask layer (nodata 0, other 1).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">Layer</code></p>
<p style="margin-left: 4em;">The values as a vector layer.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
ly = ds.to_layer(gtype='Point')
print(ly.gtype, len(ly), ly.crs.name)
```

```text
Point 14294 WGS 84 / UTM zone 46N
```

### extract_values<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(points, crs=None)</span>

<p>Extract the values of this dataset at the given points.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>points</b>: <code style="text-indent: 0em;">list, tuple or array</code>.</p>
<p style="margin-left: 4em;">Coordinates of the points as (x, y) pairs.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Coordinate system of the points. None for the one of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">np.ndarray</code></p>
<p style="margin-left: 4em;">The value of each point on each band.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
xmin, ymin, xmax, ymax = ds.bounds
points = [(xmin + 450, ymin + 450), (xmax - 450, ymax - 450)]
values = ds.extract_values(points)
print(values.round(2).ravel())
```

```text
[1378.8 1421.8]
```

### get_palette<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(bid=1)</span>

<p>Get the palette of one band.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bid</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>.</p>
<p style="margin-left: 4em;">Band of the palette, starting from 1.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">matplotlib.colors.ListedColormap or dict</code></p>
<p style="margin-left: 4em;">The palette, an empty dict when the dataset has no band.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
ds.set_palette({0: (0, 0, 0, 255), 1: (255, 0, 0, 255)})
pal = ds.get_palette()
print(type(pal).__name__, pal.N)
```

```text
ListedColormap 2
```

### plot<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ax=None, bands=None, **kwargs)</span>

<p>Plot this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">matplotlib.axes.Axes or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Axes to draw on. None for a new one.</p>
<p style="margin-left: 2em;"><b>bands</b> = <code style="text-indent: 0em;">int, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to show: one band, or 3 (RGB) and 4 (RGBA) bands. None for</p>
<p style="margin-left: 4em;">the first four bands.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">matplotlib.axes.Axes</code></p>
<p style="margin-left: 4em;">The axes with the raster drawn on it.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
ax = ds.plot(cmap='terrain')
print(type(ax).__name__, ax.name)
```

```text
GeoAxes geo_axes
```

### set_crs<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(crs)</span>

<p>Set the coordinate system of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>crs</b>: <code style="text-indent: 0em;">str, int or CoordinateReferenceSystem</code>.</p>
<p style="margin-left: 4em;">The coordinate system to assign.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
print(repr(ds.crs.name))
ds.set_crs('WGS84')
print(ds.crs.name)
```

```text
''
WGS 84
```

### set_gcps<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(gcps=None, crs=None)</span>

<p>Set the ground control points of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>gcps</b> = <code style="text-indent: 0em;">list of tuple or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Control points, each as (x, y, z, pixel, line, info, id).</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Coordinate system of the control points. None for no coordinate</p>
<p style="margin-left: 4em;">system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
gcps = [(0, 0, 0, 0, 0, '', '1'),
        (3, 3, 0, 3, 3, '', '2')]
ds.set_gcps(gcps, crs='WGS84')
print(len(ds.gcps), ds.gcps[0][:2])
```

```text
2 (0.0, 0.0)
```

### set_geo_transform<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(geo_transform)</span>

<p>Set the geo transform of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>geo_transform</b>: <code style="text-indent: 0em;">tuple</code>.</p>
<p style="margin-left: 4em;">Geo transform as (x min, x res, x rot, y max, y rot, y res).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
print(ds.geo_transform)
ds.set_geo_transform((100.0, 0.5, 0.0, 40.0, 0.0, -0.5))
print(ds.bounds, ds.resolution)
```

```text
(0.0, 1.0, 0.0, 0.0, 0.0, 1.0)
(100.0, 38.0, 102.0, 40.0) (0.5, 0.5)
```

### set_metadata<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(metadata)</span>

<p>Set the metadata of this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>metadata</b>: <code style="text-indent: 0em;">dict</code>.</p>
<p style="margin-left: 4em;">Metadata to add.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
ds.set_metadata({'UNIT': 'Kelvin'})
print(sorted(ds.metadata))
```

```text
['', 'IMAGE_STRUCTURE']
```

### set_nodata<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(nodata, bids=None)</span>

<p>Set the nodata value of the bands.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>nodata</b>: <code style="text-indent: 0em;">float</code>.</p>
<p style="margin-left: 4em;">Nodata value of the raster.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bids</b> = <code style="text-indent: 0em;">int, list of int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to set, starting from 1. None for all bands.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
ds.set_nodata(0, bids=1)
print(ds.nodata, ds[0].nodata)
```

```text
0.0 0.0
```

### set_palette<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(palette, bids=None)</span>

<p>Set the palette of the bands.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>palette</b>: <code style="text-indent: 0em;">dict, matplotlib.colors.Colormap or list of them</code>.</p>
<p style="margin-left: 4em;">Palette of each band, as {value: (R, G, B, A)} or a colormap.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bids</b> = <code style="text-indent: 0em;">int, list of int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to set, starting from 1. None for the first band, since</p>
<p style="margin-left: 4em;">a color table can only be set on the first band of most</p>
<p style="margin-left: 4em;">formats.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.zeros((2, 4, 4), dtype=np.uint8)
ds = gio.Dataset(data=ar)
pal = {0: (0, 0, 0, 255), 1: (255, 0, 0, 255)}
ds.set_palette(pal, bids=1)
print(ds[0].get_colortable())
print(ds[1].get_colortable())
```

```text
{0: (0, 0, 0, 255), 1: (255, 0, 0, 255)}
{}
```

### set_statistics<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(statistics, bids=None)</span>

<p>Set the statistics of the bands.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>statistics</b>: <code style="text-indent: 0em;">None or list of tuple</code>.</p>
<p style="margin-left: 4em;">Statistics of each band as (min, max, mean, std). None for</p>
<p style="margin-left: 4em;">statistics computed from the data.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bids</b> = <code style="text-indent: 0em;">int, list of int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to set, starting from 1. None for all bands.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ar = np.arange(16, dtype=np.uint8).reshape(1, 4, 4)
ds = gio.Dataset(data=ar)
ds.set_statistics([(0.0, 15.0, 7.5, 4.6)])
print(ds.statistics)
```

```text
{'Band1': {'min': 0.0, 'max': 15.0, 'mean': 7.5, 'std': 4.6097722286464435}}
```

### to_numpy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(row_off=0, column_off=0, row_size=None, column_size=None, sel_bands=None, mask_nodata=False)</span>

<p>Read the raster as a 3-dim array.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>row_off</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">First row of the window to read.</p>
<p style="margin-left: 2em;"><b>column_off</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">First column of the window to read.</p>
<p style="margin-left: 2em;"><b>row_size</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Number of rows of the window. None for all rows from row_off.</p>
<p style="margin-left: 2em;"><b>column_size</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Number of columns of the window. None for all columns from</p>
<p style="margin-left: 4em;">column_off.</p>
<p style="margin-left: 2em;"><b>sel_bands</b> = <code style="text-indent: 0em;">int, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to read, starting from 1. None for all bands.</p>
<p style="margin-left: 2em;"><b>mask_nodata</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>.</p>
<p style="margin-left: 4em;">Whether to mask the nodata values.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">np.ndarray</code></p>
<p style="margin-left: 4em;">The values as (bands, rows, columns).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
ar = ds.to_numpy(
    row_off=10, column_off=10, row_size=2, column_size=2)
print(ar.shape, ar.dtype)
print(ar.round(2))
```

```text
(1, 2, 2) float32
[[[1430.2 1431.3]
  [1429.5 1430.6]]]
```

### to_bytearray<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(row_off=0, column_off=0, row_size=None, column_size=None, sel_bands=None)</span>

<p>Read the raster as bytes.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>row_off</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">First row of the window to read.</p>
<p style="margin-left: 2em;"><b>column_off</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">First column of the window to read.</p>
<p style="margin-left: 2em;"><b>row_size</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Number of rows of the window. None for all rows from row_off.</p>
<p style="margin-left: 2em;"><b>column_size</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Number of columns of the window. None for all columns from</p>
<p style="margin-left: 4em;">column_off.</p>
<p style="margin-left: 2em;"><b>sel_bands</b> = <code style="text-indent: 0em;">int, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to read, starting from 1. None for all bands.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">bytearray</code></p>
<p style="margin-left: 4em;">The values as bytes.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
data = ds.to_bytearray()
print(type(data).__name__, len(data))
```

```text
bytearray 57600
```

### to_file<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(out_dst, driver='GTiff', **kwargs)</span>

<p>Save this dataset as a raster file.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>.</p>
<p style="margin-left: 4em;">Path of the output file.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>driver</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'GTiff'</span>.</p>
<p style="margin-left: 4em;">Driver of the output file.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import os, tempfile
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
dst = os.path.join(tempfile.gettempdir(), 'gma_ds_out.tif')
if os.path.exists(dst):
    os.remove(dst)
ds.to_file(dst, driver='GTiff')

out = gio.open_raster(dst)
print(out.shape, out.dtype, out.crs.name)
```

```text
(1, 120, 120) Float32 WGS 84 / UTM zone 46N
```

### to_xarray<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(bands=None, mask=False, band_dim='band', y_dim='y', x_dim='x', chunks=None)</span>

<p>Export this dataset as an xarray.Dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bands</b> = <code style="text-indent: 0em;">int, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to export, starting from 1. None for all bands.</p>
<p style="margin-left: 2em;"><b>mask</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>.</p>
<p style="margin-left: 4em;">Whether to replace the nodata values with NaN.</p>
<p style="margin-left: 2em;"><b>band_dim</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'band'</span>.</p>
<p style="margin-left: 4em;">Name of the band dimension.</p>
<p style="margin-left: 2em;"><b>y_dim</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'y'</span>.</p>
<p style="margin-left: 4em;">Name of the row dimension.</p>
<p style="margin-left: 2em;"><b>x_dim</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'x'</span>.</p>
<p style="margin-left: 4em;">Name of the column dimension.</p>
<p style="margin-left: 2em;"><b>chunks</b> = <code style="text-indent: 0em;">int, tuple, dict, str or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Chunk sizes that make the variable lazy. None reads everything into</p>
<p style="margin-left: 4em;">memory at once. An int is used for every dimension, a tuple gives one</p>
<p style="margin-left: 4em;">size per dimension in the order of the variable, a dict maps a dimension</p>
<p style="margin-left: 4em;">name to its size and leaves the others whole, and 'auto' lets dask decide.</p>
<p style="margin-left: 4em;">Values are read window by window only when the array is computed.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">xarray.Dataset</code></p>
<p style="margin-left: 4em;">One variable named 'data', with the grid at pixel centres as</p>
<p style="margin-left: 4em;">coordinates, and nodata, transform and crs_wkt as attributes.</p>

<p>Without chunks all values are read into memory at once. A single band becomes a 2-dim variable, several bands become 3-dim with the band ids 1..n as coordinate. With chunks the variable holds a dask array whose blocks are windows read from the raster on demand, so the values are fetched only when the array is computed; dask is imported for that path only and the eager path never needs it. The blocks share one raster handle, which does not allow concurrent reads, so they are read one at a time even under a threaded scheduler, while everything around the read still runs in parallel. xarray is an optional dependency, imported only when this method is called.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
xds = ds.to_xarray()

print(xds['data'].dims, xds['data'].shape)
print(xds['data'].dtype)
print(round(float(xds.x[0]), 1), round(float(xds.y[0]), 1))
```

```text
('y', 'x') (120, 120)
float32
584295.0 4374625.0
```

<p>Passing chunks keeps the values on disk until they are needed, which is what makes a large raster usable without loading it whole.</p>

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
xds = ds.to_xarray(chunks = {'y': 64, 'x': 64})

print(xds['data'].chunks)
print(xds['data'].isel(y = 0, x = 0).compute().values)
print(round(float(xds['data'].mean().compute()), 1))
```

```text
((64, 56), (64, 56))
1433.6
1402.2
```

### write_array<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ar, row_off=0, column_off=0, sel_bands=None)</span>

<p>Write an array into this dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>ar</b>: <code style="text-indent: 0em;">np.ndarray</code>.</p>
<p style="margin-left: 4em;">Values to write, as (bands, rows, columns).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>row_off</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">First row of the window to write.</p>
<p style="margin-left: 2em;"><b>column_off</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>.</p>
<p style="margin-left: 4em;">First column of the window to write.</p>
<p style="margin-left: 2em;"><b>sel_bands</b> = <code style="text-indent: 0em;">int, list or None</code>. <span style="color:#48566B;"> Default None</span>.</p>
<p style="margin-left: 4em;">Bands to write, starting from 1. None for all bands.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import numpy as np
from gma import gio

ds = gio.Dataset(data=np.zeros((1, 4, 4), dtype=np.uint8))
ds.write_array(np.ones((1, 4, 4), dtype=np.uint8))
print(ds.to_numpy().ravel())
```

```text
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1]
```
