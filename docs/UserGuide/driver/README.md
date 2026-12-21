---
title: Contents
date: 2026-12-20
---

`gma.driver` gives a uniform entry for every data source, both raster and vector, so reading and writing never depends on a file format name.

A driver instance describes one format: its ability flags (`creatable`, `updatable`, `virtualio`), its file extensions, its creation and open options, and the field or raster data types it accepts. `open` returns a `GeoDatabase`, whose `get_dataset` gives the raster `Dataset` of the first layer; `create` returns an empty `GeoDatabase` to be filled with layers. `DriverStatistics` lists every driver of the running build and groups them by ability.

|Item|Type|Description|
|---|---|---|
|[driver.DriverStatistics](/docs/UserGuide/driver/DriverStatistics.html)|class|All drivers of the build, grouped by ability.|
|[driver.RasterDriver](/docs/UserGuide/driver/RasterDriver.html)|class|A driver that opens and creates raster datasets.|
|[driver.VectorDriver](/docs/UserGuide/driver/VectorDriver.html)|class|A driver that opens and creates vector data sources.|

## Example

```python
from gma import driver, sample_data

st = driver.DriverStatistics()
print('drivers:', len(st), '| raster:', len(st.rasters))

rd = driver.RasterDriver('GTiff')
ds = rd.open(sample_data.path('lst')).get_dataset()
print('grid   :', ds.shape, ds.dtype)
print('crs    :', ds.crs.name)
print('resol  :', ds.resolution)

vd = driver.VectorDriver('ESRI Shapefile')
gdb = vd.open(sample_data.path('counties'))
print('layers :', gdb.layer_names)
```

```text
drivers: 205 | raster: 144
grid   : (1, 120, 120) Float32
crs    : WGS 84 / UTM zone 46N
resol  : (30.0, 30.0)
layers : ['vec_counties']
```
