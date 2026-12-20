---
title: Contents
date: 2026-12-20
---

`gma.gio` reads, writes and edits geographic data. Vector features come as a `Layer`, rasters as a `Dataset`, and a file holding several of them as a `GeoDatabase`; the three share the same interface, so a CRS, a bounds tuple or a field list is read the same way on each of them, and data moves between them without a round trip through a file.

|Item|Type|Description|
|---|---|---|
|[gio.open_vector](/docs/UserGuide/gio/open_vector.html)|function|Open one layer of a vector file.|
|[gio.open_raster](/docs/UserGuide/gio/open_raster.html)|function|Open a raster file.|
|[gio.open_file](/docs/UserGuide/gio/open_file.html)|function|Open any file as a GeoDatabase.|
|[gio.read_dataframe](/docs/UserGuide/gio/read_dataframe.html)|function|Read a pandas DataFrame as a Layer.|
|[gio.Layer](/docs/UserGuide/gio/Layer.html)|class|Vector features of one type, with fields, geometry and a CRS.|
|[gio.Dataset](/docs/UserGuide/gio/Dataset.html)|class|A raster of one or more bands, with a grid and a CRS.|
|[gio.GeoDatabase](/docs/UserGuide/gio/GeoDatabase.html)|class|A file holding one or more layers or datasets.|
|[gio.Feature](/docs/UserGuide/gio/Feature.html)|class|One feature of a layer: a geometry and its field values.|
|[gio.Geometry](/docs/UserGuide/gio/Geometry.html)|class|A geometry: point, line, polygon or a collection.|
|[gio.FieldType](/docs/UserGuide/gio/FieldType.html)|class|The definition of one field: name, type, width, precision.|
|[gio.FieldTypes](/docs/UserGuide/gio/FieldTypes.html)|class|The field definitions of a layer.|
|[gio.VirtualRasterDataset](/docs/UserGuide/gio/VirtualRasterDataset.html)|class|Several rasters kept in memory as one mosaic.|
|[gio.VirtualVectorGeoDatabase](/docs/UserGuide/gio/VirtualVectorGeoDatabase.html)|class|Several layers kept in memory as one database.|

## Example

```python
from gma import gio, sample_data

# Vector and raster data of the same place
ly = gio.open_vector(sample_data.path('counties'))
ds = gio.open_raster(sample_data.path('dem'))

print('vector :', type(ly).__name__, ly.gtype, len(ly))
print('raster :', type(ds).__name__, ds.shape, ds.dtype)
print('same crs:', ly.crs.name == ds.crs.name, '|', ly.crs.name)
print('bounds :', tuple(round(v, 2) for v in ly.bounds))

# A layer as a DataFrame and back again
df = ly.to_pandas(keep_geom=True)
back = gio.read_dataframe(df, geom_col='geometry', crs='EPSG:32646',
                          gtype='Polygon')
print('frame  :', df.shape, '| back:', type(back).__name__, len(back))
```

```text
vector : Layer Polygon 6
raster : Dataset (1, 120, 120) Float32
same crs: True | WGS 84 / UTM zone 46N
bounds : (584180.0, 4370940.0, 587780.0, 4374540.0)
frame  : (6, 4) | back: Layer 6
```
