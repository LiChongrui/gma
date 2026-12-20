---
title: Contents
date: 2026-12-20
---

`gma.const` keeps field types, geometry types, raster data types and resample methods as **constant objects** instead of plain strings or integers. Each constant knows its own `name` and `code` and can be passed to `gma` interfaces directly, so there is no spelling to remember.

The naming rule is `<prefix><type name>`:

|Prefix|Meaning|Underlying type|
|---|---|---|
|`FiDT_`|Field data type|`FieldDataType`|
|`GeDT_`|Geometry type|`GeometryType`|
|`RaDT_`|Raster data type|`RasterDataType`|
|`RspM_`|Resample method|`GMADataType`|

- `FiDT_*`: `name`, `code`, `default`, `is_str()`, `is_int()`, `is_real()`, `to_pd_dtype()`, `to_ra_dtype()`
- `GeDT_*`: `name`, `code`, `dim`, `level`, `is_3d()`, `is_multi()`, `to_sql_wkb()`
- `RaDT_*`: `name`, `code`, `default`, `v_range`, `is_int()`, `to_np_dtype()`, `to_field_dtype()`
- `RspM_*`: `name`, `code`

## Field data types (FiDT_)

Used by the field definitions of a layer (`FieldType`, `FieldTypes`), with codes 0 to 13.

|Constant|name|code|Description|
|---|---|---|---|
|FiDT_Integer|Integer|0|32-bit integer|
|FiDT_IntegerList|IntegerList|1|32-bit integer list|
|FiDT_Real|Real|2|Double precision real|
|FiDT_String|String|4|String|
|FiDT_RealList|StringList|5|Real list (**currently mapped to StringList**)|
|FiDT_StringList|StringList|5|String list|
|FiDT_Binary|Binary|8|Binary data|
|FiDT_Date|Date|9|Date|
|FiDT_Time|Time|10|Time|
|FiDT_DateTime|DateTime|11|Date and time|
|FiDT_Integer64|Integer64|12|64-bit integer|
|FiDT_Integer64List|Integer64List|13|64-bit integer list|

## Geometry types (GeDT_)

Codes 0 to 17 and 100 are planar types, negative codes mark 3D types, the 2000 range is Measured and the 3000 range is 3D + Measured.

### Planar types

|Constant|code|Description|
|---|---|---|
|GeDT_Unknown|0|Unknown, XY|
|GeDT_Point|1|Point, XY|
|GeDT_LineString|2|LineString, XY|
|GeDT_Polygon|3|Polygon, XY|
|GeDT_MultiPoint|4|MultiPoint (Multi), XY|
|GeDT_MultiLineString|5|MultiLineString (Multi), XY|
|GeDT_MultiPolygon|6|MultiPolygon (Multi), XY|
|GeDT_GeometryCollection|7|GeometryCollection, XY|
|GeDT_CircularString|8|CircularString, XY|
|GeDT_CompoundCurve|9|CompoundCurve, XY|
|GeDT_CurvePolygon|10|CurvePolygon, XY|
|GeDT_MultiCurve|11|MultiCurve (Multi), XY|
|GeDT_MultiSurface|12|MultiSurface (Multi), XY|
|GeDT_Curve|13|Curve, XY|
|GeDT_Surface|14|Surface, XY|
|GeDT_PolyhedralSurface|15|PolyhedralSurface, XY|
|GeDT_TIN|16|TIN, XY|
|GeDT_Triangle|17|Triangle, XY|
|GeDT_None|100|None, XY|

### 3D types

|Constant|code|Description|
|---|---|---|
|GeDT_3DPoint|-2147483647|Point (3D), XYZ|
|GeDT_3DLineString|-2147483646|LineString (3D), XYZ|
|GeDT_3DPolygon|-2147483645|Polygon (3D), XYZ|
|GeDT_3DMultiPoint|-2147483644|MultiPoint (Multi, 3D), XYZ|
|GeDT_3DMultiLineString|-2147483643|MultiLineString (Multi, 3D), XYZ|
|GeDT_3DMultiPolygon|-2147483642|MultiPolygon (Multi, 3D), XYZ|
|GeDT_3DGeometryCollection|-2147483641|GeometryCollection (3D), XYZ|
|GeDT_3DCircularString|1008|CircularString (3D), XYZ|
|GeDT_3DCompoundCurve|1009|CompoundCurve (3D), XYZ|
|GeDT_3DCurvePolygon|1010|CurvePolygon (3D), XYZ|
|GeDT_3DMultiCurve|1011|MultiCurve (Multi, 3D), XYZ|
|GeDT_3DMultiSurface|1012|MultiSurface (Multi, 3D), XYZ|
|GeDT_3DCurve|1013|Curve (3D), XYZ|
|GeDT_3DSurface|1014|Surface (3D), XYZ|
|GeDT_3DPolyhedralSurface|1015|PolyhedralSurface (3D), XYZ|
|GeDT_3DTIN|1016|TIN (3D), XYZ|
|GeDT_3DTriangle|1017|Triangle (3D), XYZ|

### Measured types

|Constant|code|Description|
|---|---|---|
|GeDT_MeasuredPoint|2001|Point (Measured), XYM|
|GeDT_MeasuredLineString|2002|LineString (Measured), XYM|
|GeDT_MeasuredPolygon|2003|Polygon (Measured), XYM|
|GeDT_MeasuredMultiPoint|2004|MultiPoint (Multi, Measured), XYM|
|GeDT_MeasuredMultiLineString|2005|MultiLineString (Multi, Measured), XYM|
|GeDT_MeasuredMultiPolygon|2006|MultiPolygon (Multi, Measured), XYM|
|GeDT_MeasuredGeometryCollection|2007|GeometryCollection (Measured), XYM|
|GeDT_MeasuredCircularString|2008|CircularString (Measured), XYM|
|GeDT_MeasuredCompoundCurve|2009|CompoundCurve (Measured), XYM|
|GeDT_MeasuredCurvePolygon|2010|CurvePolygon (Measured), XYM|
|GeDT_MeasuredMultiCurve|2011|MultiCurve (Multi, Measured), XYM|
|GeDT_MeasuredMultiSurface|2012|MultiSurface (Multi, Measured), XYM|
|GeDT_MeasuredCurve|2013|Curve (Measured), XYM|
|GeDT_MeasuredSurface|2014|Surface (Measured), XYM|
|GeDT_MeasuredPolyhedralSurface|2015|PolyhedralSurface (Measured), XYM|
|GeDT_MeasuredTIN|2016|TIN (Measured), XYM|
|GeDT_MeasuredTriangle|2017|Triangle (Measured), XYM|

### 3D + Measured types

|Constant|code|Description|
|---|---|---|
|GeDT_3DMeasuredPoint|3001|Point (3D, Measured), XYZM|
|GeDT_3DMeasuredLineString|3002|LineString (3D, Measured), XYZM|
|GeDT_3DMeasuredPolygon|3003|Polygon (3D, Measured), XYZM|
|GeDT_3DMeasuredMultiPoint|3004|MultiPoint (Multi, 3D, Measured), XYZM|
|GeDT_3DMeasuredMultiLineString|3005|MultiLineString (Multi, 3D, Measured), XYZM|
|GeDT_3DMeasuredMultiPolygon|3006|MultiPolygon (Multi, 3D, Measured), XYZM|
|GeDT_3DMeasuredGeometryCollection|3007|GeometryCollection (3D, Measured), XYZM|
|GeDT_3DMeasuredCircularString|3008|CircularString (3D, Measured), XYZM|
|GeDT_3DMeasuredCompoundCurve|3009|CompoundCurve (3D, Measured), XYZM|
|GeDT_3DMeasuredCurvePolygon|3010|CurvePolygon (3D, Measured), XYZM|
|GeDT_3DMeasuredMultiCurve|3011|MultiCurve (Multi, 3D, Measured), XYZM|
|GeDT_3DMeasuredMultiSurface|3012|MultiSurface (Multi, 3D, Measured), XYZM|
|GeDT_3DMeasuredCurve|3013|Curve (3D, Measured), XYZM|
|GeDT_3DMeasuredSurface|3014|Surface (3D, Measured), XYZM|
|GeDT_3DMeasuredPolyhedralSurface|3015|PolyhedralSurface (3D, Measured), XYZM|
|GeDT_3DMeasuredTIN|3016|TIN (3D, Measured), XYZM|
|GeDT_3DMeasuredTriangle|3017|Triangle (3D, Measured), XYZM|

## Raster data types (RaDT_)

Codes 1 to 14. The `default` attribute is the default invalid value (nodata) of each type.

|Constant|name|code|Description|
|---|---|---|---|
|RaDT_Byte|Byte|1|Unsigned 8-bit integer|
|RaDT_UInt16|UInt16|2|Unsigned 16-bit integer|
|RaDT_Int16|Int16|3|Signed 16-bit integer|
|RaDT_UInt32|UInt32|4|Unsigned 32-bit integer|
|RaDT_Int32|Int32|5|Signed 32-bit integer|
|RaDT_Unknown|Int32|5|Unspecified (alias of Int32, code 5)|
|RaDT_Float32|Float32|6|Single precision float|
|RaDT_Float64|Float64|7|Double precision float|
|RaDT_CInt16|CInt16|8|16-bit integer complex|
|RaDT_CInt32|CInt32|9|32-bit integer complex|
|RaDT_CFloat32|CFloat32|10|Single precision complex|
|RaDT_CFloat64|CFloat64|11|Double precision complex|
|RaDT_UInt64|UInt64|12|Unsigned 64-bit integer|
|RaDT_Int64|Int64|13|Signed 64-bit integer|
|RaDT_Int8|Int8|14|Signed 8-bit integer|

## Resample methods (RspM_)

Methods marked `warp only` work in projection transformation only; use the others for scaling interfaces.

|Constant|name|code|Description|
|---|---|---|---|
|RspM_Nearest|near|0|Nearest neighbour, for categorical data|
|RspM_Bilinear|bilinear|1|Bilinear, the usual choice for continuous data|
|RspM_Cubic|cubic|2|Cubic convolution, smoother than bilinear|
|RspM_CubicSpline|cubicspline|3|Cubic spline|
|RspM_Lanczos|lanczos|4|Lanczos window|
|RspM_Average|average|5|Neighbourhood average, for coarsening|
|RspM_Mode|mode|6|Neighbourhood mode, for categorical data|
|RspM_Gauss|Gauss|7|Gauss weights (warp only)|
|RspM_Max|max|8|Neighbourhood maximum (warp only)|
|RspM_Min|min|9|Neighbourhood minimum (warp only)|
|RspM_Median|med|10|Neighbourhood median (warp only)|
|RspM_Q1|q1|11|Neighbourhood first quartile (warp only)|
|RspM_Q3|q3|12|Neighbourhood third quartile (warp only)|
|RspM_Sum|sum|13|Neighbourhood sum (warp only)|
|RspM_RMS|rms|14|Neighbourhood root mean square|

## Examples

A constant reports its own name and code:

```python
from gma import const
print(const.RaDT_Float32.name, const.RaDT_Float32.code)
print(const.GeDT_3DPoint.dim, const.GeDT_3DPoint.level)
print(const.FiDT_String.is_str())
```

```plain
Float32 6
XYZ 1
True
```

Passing constants to raster interfaces is safer than typing strings:

```python
from gma import gio, sample_data, const

ds = gio.open_raster(sample_data.path('lst'))
print('before:', ds.dtype)

ds64 = ds.to_dtype(const.RaDT_Float64)
print('after:', ds64.dtype)

rs = ds.resample(ds.resolution[0], method=const.RspM_Bilinear)
print('resampled:', rs.shape)
```

```plain
before: Float32
after: Float64
resampled: (1, 120, 120)
```

Field constants read exactly like the field definition:

```python
from gma import gio, sample_data, const

ly = gio.open_vector(sample_data.path('counties'))
print(ly.ftypes[1])
print(const.FiDT_String.to_pd_dtype())
```

```plain
"CODE" - Type:"Integer", Width:4, Precision:0
object
```

## Notes

- `FiDT_RealList` currently points to `StringList` (code 5) and has the same value as `FiDT_StringList`; a real list is meant to be a separate entry. This page describes the current state and will follow any fix.
- `RaDT_Unknown` shares code 5 with `RaDT_Int32`: an unspecified type is handled as Int32.
- 3D geometry types use negative codes to stay apart from planar types, and `get_gtype('3DPoint')` returns the same object as `get_gtype(-2147483647)`.
