---
title: read_xarray
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.read_xarray</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">read_xarray</span><span style="font-style: italic; color: black;font-size: 120%;">(obj, variable = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">None</span>, geo_transform = <span style="color:#48566B">None</span>, nodata = <span style="color:#48566B">None</span>, x_dim = <span style="color:#48566B">None</span>, y_dim = <span style="color:#48566B">None</span>):</span></span>

<p>Read an xarray object as a raster dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>obj</b>: <code style="text-indent: 0em;">DataArray or Dataset</code>. </p>
<p style="margin-left: 4em;">The xarray object to convert.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>variable</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Variable to convert when obj is a Dataset, None for the only one.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or class</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate system of the result, None to read crs_wkt, spatial_ref,</p>
<p style="margin-left: 4em;">crs, wkt or epsg from the attributes.</p>
<p style="margin-left: 2em;"><b>geo_transform</b> = <code style="text-indent: 0em;">tuple or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Geo transform of the result, None to infer it from the coordinates.</p>
<p style="margin-left: 2em;"><b>nodata</b> = <code style="text-indent: 0em;">float or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Nodata value of the result, None to read nodata, _FillValue or</p>
<p style="margin-left: 4em;">missing_value, and then to use NaN if the values hold it.</p>
<p style="margin-left: 2em;"><b>x_dim</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Name of the column dimension, None to use x, lon, longitude or long,</p>
<p style="margin-left: 4em;">and then the last dimension.</p>
<p style="margin-left: 2em;"><b>y_dim</b> = <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Name of the row dimension, None to use y, lat or latitude, and then</p>
<p style="margin-left: 4em;">the dimension before x_dim.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Dataset</code>. </p>
<p style="margin-left: 4em;">The converted raster dataset.</p>

<p>xarray is an optional dependency, imported only by this function and <b>Dataset.to_xarray</b>. The grid must be north-up: coordinates increase along x and decrease along y. Attributes other than the ones listed above are not carried. A lazy object, such as the one returned by <b>Dataset.to_xarray(chunks = ...)</b>, is accepted: its blocks are computed into memory here, since a raster dataset always holds its values.</p>

## Example

```python
import numpy as np, xarray as xr
from gma import gio

da = xr.DataArray(np.arange(12).reshape(3, 4).astype('float32'),
                  dims=('y', 'x'),
                  coords={'x': [0.5, 1.5, 2.5, 3.5],
                          'y': [2.5, 1.5, 0.5]})
ds = gio.read_xarray(da)

print(ds.shape, ds.dtype, ds.resolution)
print(tuple(round(v, 1) for v in ds.bounds))
print(ds.to_numpy()[0][0].tolist())
```

```text
(1, 3, 4) Float32 (1.0, 1.0)
(0.0, 0.0, 4.0, 3.0)
[0.0, 1.0, 2.0, 3.0]
```

## Example

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('dem'))
back = gio.read_xarray(ds.to_xarray())

print(back.shape, back.dtype)
print(back.crs.name)
print(tuple(round(v, 1) for v in back.bounds))
```

```text
(1, 120, 120) Float32
WGS 84 / UTM zone 46N
(584280.0, 4371040.0, 587880.0, 4374640.0)
```
