---
title: Contents
date: 2026-12-20
---

`gma.crs` handles coordinate reference systems. A system can be read from an EPSG code, a WKT string or a PROJ string, inspected part by part, exported back to those formats, used to transform coordinates, and drawn as the area it covers. Geographic, projected and custom systems all arrive as a `CoordinateReferenceSystem` object, so one set of properties and methods works on every one of them.

|Item|Type|Description|
|---|---|---|
|[crs.CoordinateReferenceSystem](/docs/UserGuide/crs/CoordinateReferenceSystem.html)|class|Any coordinate reference system, geographic, projected or custom.|
|[crs.GeographicCoordinateSystem](/docs/UserGuide/crs/GeographicCoordinateSystem.html)|class|A geographic system, built from a unit, a prime meridian and an ellipsoid.|
|[crs.ProjectedCoordinateSystem](/docs/UserGuide/crs/ProjectedCoordinateSystem.html)|class|A projected system, built from a projection method, a linear unit and a geographic system.|
|[crs.Ellipsoid](/docs/UserGuide/crs/Ellipsoid.html)|class|An ellipsoid of a semi-major axis and an inverse flattening.|
|[crs.Datum](/docs/UserGuide/crs/Datum.html)|class|A datum of a name and an ellipsoid.|
|[crs.Ellips](/docs/UserGuide/crs/Ellips.html)|class|The default ellipsoids.|
|[crs.Primems](/docs/UserGuide/crs/Primems.html)|class|The default prime meridians.|
|[crs.AngleUnits](/docs/UserGuide/crs/AngleUnits.html)|class|The default angular units, as factors relative to the radian.|
|[crs.LinearUnits](/docs/UserGuide/crs/LinearUnits.html)|class|The default linear units, as factors relative to the metre.|
|[crs.ProjMethods](/docs/UserGuide/crs/ProjMethods.html)|class|The 34 built-in projection method classes.|

## Example

```python
from gma import crs

# A projected system read from its EPSG code
proj = crs.CoordinateReferenceSystem('EPSG:32646')
print(proj, '|', proj.type, '|', proj.proj_method)
print(proj.area_of_use)

# A geographic system
geo = crs.CoordinateReferenceSystem('EPSG:4326')
print(geo.name, '|', geo.angular_units[1])

# A custom system, with a projection method object
method = crs.ProjMethods.AlbersConicEqualArea(standard_parallel_1=25,
                                              standard_parallel_2=47)
my_crs = crs.ProjectedCoordinateSystem(name='Albers_Asia',
                                       proj_method=method, gcs='EPSG:4326')
print(my_crs, '|', my_crs.proj_method, '|', my_crs.linear_units)
```

```text
<CoordinateReferenceSystem:WGS 84 / UTM zone 46N> | projected | Transverse_Mercator
(90.0, 0.0, 96.0, 84.0)
WGS 84 | degree
<CoordinateReferenceSystem:Albers_Asia> | Albers_Conic_Equal_Area | (1.0, 'metre')
```
