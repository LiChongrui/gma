---
title: RasterDriver
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.driver.RasterDriver</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">RasterDriver</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"GTiff"</span>):</span></span>

<p>A driver that opens and creates raster datasets.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'GTiff'</span>. </p>
<p style="margin-left: 4em;">Name of a raster driver. A name that is not a raster driver raises an error.</p>

## Example

```python
from gma import driver, sample_data

rd = driver.RasterDriver('GTiff')

print(rd)
print('extension   :', rd.extension)
print('compression :', 'LZW' in rd.compress_modes)

ds = rd.open(sample_data.path('lst')).get_dataset()
print('opened      :', ds.name, ds.shape, ds.dtype)

new = rd.create(None, 1, 10, 20).get_dataset()
print('created     :', new.shape, new.dtype)
```

```text
GTiff - Raster
extension   : tif
compression : True
opened      : grid_lst (1, 120, 120) Float32
created     : (1, 10, 20) Float32
```

## Method

### create<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(out_dst, bands, ysize, xsize, dtype = "Float32")</span>

<p>Create a new Dataset with this driver.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">Path of the dataset to create. None for memory.</p>
<p style="margin-left: 2em;"><b>bands</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">Number of bands.</p>
<p style="margin-left: 2em;"><b>ysize</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">Height of created raster in pixels.</p>
<p style="margin-left: 2em;"><b>xsize</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">Width of created raster in pixels.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>dtype</b> = <code style="text-indent: 0em;">str or RasterDataType</code>. <span style="color:#48566B;"> Default 'Float32'</span>. </p>
<p style="margin-left: 4em;">Raster data type, can also be a constant of <code style="text-indent: 0em;">gma.const.RaDT_*</code>.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>GeoDatabase</b>: use <code style="text-indent: 0em;">GeoDatabase.get_dataset()</code> for the Dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver, const

rd = driver.RasterDriver('GTiff')

# 3 bands, 8 rows, 8 columns, in memory
ds = rd.create(None, 3, 8, 8, const.RaDT_CFloat32).get_dataset()

print(ds.shape)
print(ds.dtype)
```

```text
(3, 8, 8)
CFloat32
```

### open<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(in_src, sibling_files=None)</span>

<p>Open a data source of this driver as a GeoDatabase.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_src</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">Name of the file to open.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>sibling_files</b> = <code style="text-indent: 0em;">list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">A list of filenames that are auxiliary to the main filename.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>GeoDatabase</b>: use <code style="text-indent: 0em;">GeoDatabase.get_dataset()</code> for the Dataset.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver, sample_data

rd = driver.RasterDriver('GTiff')

gdb = rd.open(sample_data.path('lst'))
ds = gdb.get_dataset()

print('driver:', gdb.driver.name)
print('name  :', ds.name)
print('stats :', round(ds.statistics['Band1']['mean'], 3))
```

```text
driver: GTiff
name  : grid_lst
stats : 299.414
```

### set_creation_options<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Set creation options on this driver. Option names are validated against <code style="text-indent: 0em;">creation_options_info</code>, and the values are used by the next <code style="text-indent: 0em;">create</code> call.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Creation option names and values, for example <code style="text-indent: 0em;">COMPRESS = 'DEFLATE'</code>. An unknown option name raises an error.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

rd = driver.RasterDriver('GTiff')

print('default:', rd.creation_options)

rd.set_creation_options(COMPRESS = 'DEFLATE')
print('changed:', rd.creation_options)

# An option the driver does not know is refused
try:
    rd.set_creation_options(NO_SUCH_OPTION = 1)
except Exception as err:
    print('refused:', type(err).__name__)
```

```text
default: {'COMPRESS': 'LZW', 'BIGTIFF': 'YES'}
changed: {'COMPRESS': 'DEFLATE', 'BIGTIFF': 'YES'}
refused: DriverError
```

### set_open_options<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(**kwargs)</span>

<p>Set open options on this driver. Option names are validated against <code style="text-indent: 0em;">open_options_info</code>, and the values are used by the next <code style="text-indent: 0em;">open</code> call.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Open option names and values, for example <code style="text-indent: 0em;">NUM_THREADS = 'ALL_CPUS'</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

rd = driver.RasterDriver('GTiff')

print('default:', rd.open_options)

rd.set_open_options(NUM_THREADS = 'ALL_CPUS')
print('changed:', rd.open_options)
```

```text
default: {}
changed: {'NUM_THREADS': 'ALL_CPUS'}
```

## Property

| Property | Type | Description |
| --- | --- | --- |
| `category` | str | Driver category, always `Raster` for this class. |
| `compress_modes` | list | Compression methods the driver supports. |
| `coordinate_epoch` | bool | Whether the driver supports a coordinate epoch. |
| `copyable` | bool | Whether a dataset can be copied with this driver. |
| `creatable` | bool | Whether a dataset can be created with this driver. |
| `creation_dtypes` | list | Data types the driver can create. |
| `creation_options` | dict | Current values of the creation options. |
| `creation_options_info` | dict | All creation options, their types and allowed values. |
| `extension` | str | Default file extension. |
| `extensions` | list | All file extensions. |
| `is_raster` | bool | Whether it is a raster driver, always `True`. |
| `is_vector` | bool | Whether it is a vector driver, always `False`. |
| `long_name` | str | Long name of the driver. |
| `name` | str | Short name of the driver. |
| `open_options` | dict | Current values of the open options. |
| `open_options_info` | dict | All open options, their types and allowed values. |
| `sub_datasets` | bool | Whether the driver supports sub datasets. |
| `transformable` | bool | Whether the driver can copy or create, so a dataset can be transformed. |
| `updatable` | bool | Whether a dataset can be updated with this driver. |
| `virtualio` | bool | Whether the driver supports virtual datasets. |

```python
from gma import driver

rd = driver.RasterDriver('GTiff')

print('name       :', rd.name, '|', rd.long_name)
print('category   :', rd.category, rd.is_raster, rd.is_vector)
print('extensions :', rd.extensions)
print('caps       :', rd.creatable, rd.updatable, rd.copyable)
print('virtualio  :', rd.virtualio, '| sub datasets:', rd.sub_datasets)
print('dtypes     :', len(rd.creation_dtypes), rd.creation_dtypes[:4])
```

```text
name       : GTiff | GeoTIFF
category   : Raster True False
extensions : ['tif', 'tiff']
caps       : True True True
virtualio  : True | sub datasets: True
dtypes     : 12 ['Byte', 'Int8', 'UInt16', 'Int16']
```
