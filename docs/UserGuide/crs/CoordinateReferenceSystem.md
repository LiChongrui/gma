---
title: CoordinateReferenceSystem
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.CoordinateReferenceSystem</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CoordinateReferenceSystem</span><span style="font-style: italic; color: black;font-size: 130%;">(crs = <span style="color:#48566B">"WGS84"</span>):</span></span>

<p>A coordinate reference system of any type.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'WGS84'</span>. </p>
<p style="margin-left: 4em;">Coordinate system. Can be EPSG, WKT, Proj4 and other types of coordinate characters, or a CoordinateReferenceSystem object.</p>

## Example

```python
from gma import crs

# A geographic system, from its EPSG code
geo = crs.CoordinateReferenceSystem('EPSG:4326')
print(geo)
print(geo.name, '|', geo.type)

# A projected one, the system of the sample data
proj = crs.CoordinateReferenceSystem('EPSG:32646')
print(proj.name, '|', proj.type)
```

```text
<CoordinateReferenceSystem:WGS 84>
WGS 84 | geographic
WGS 84 / UTM zone 46N | projected
```

## Method

### copy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Clone crs. -> <code style="text-indent: 0em;">CoordinateReferenceSystem</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">CoordinateReferenceSystem</code>. </p>
<p style="margin-left: 4em;">A clone of the coordinate reference system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

crs_obj = crs.CoordinateReferenceSystem('EPSG:32646')

clone = crs_obj.copy()

print('clone :', clone)
print('name  :', clone.name)
print('same object?', clone is crs_obj)
```

```text
clone : <CoordinateReferenceSystem:WGS 84 / UTM zone 46N>
name  : WGS 84 / UTM zone 46N
same object? False
```


### get_proj_parms<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Get projection parameters.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">dict</code>. </p>
<p style="margin-left: 4em;">The projection parameters. Empty for a geographic coordinate system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

# A geographic CRS has no projection parameters
print(crs.CoordinateReferenceSystem('EPSG:4326').get_proj_parms())

# A projected CRS does
parms = crs.CoordinateReferenceSystem('EPSG:32654').get_proj_parms()

for key, value in parms.items():
    print(f'{key:32s} = {value["value"]} {value["unit"]}')
```

```text
{}
Latitude of natural origin       = 0 degree
Longitude of natural origin      = 141 degree
Scale factor at natural origin   = 0.9996 unity
False easting                    = 500000 metre
False northing                   = 0 metre
```


### plot<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ax=None, **kwargs)</span>

<p>Make area of use of the CoordinateReferenceSystem in world.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">None or matplotlib.axes.Axes</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">A matplotlib subplot. If None, a default axes will be created.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other plotting parameters of CoordinateReferenceSystem's geometry. For more, see:</p>
<p style="margin-left: 4em;">matplotlib.collections.PolyCollection.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.axes.Axes</code>. </p>
<p style="margin-left: 4em;">The axes with the area of use drawn on a world map.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs
import matplotlib.pyplot as plt

fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))

# The area of use of a global CRS ...
crs.CoordinateReferenceSystem('EPSG:4326').plot(ax=axs[0])

# ... and of a regional one
crs.CoordinateReferenceSystem('EPSG:32646').plot(ax=axs[1])

print('axes:', type(axs[0]).__name__)
```

```text
axes: Axes
```

![Area of use of a projected coordinate system](/img/crs/coordinatereferencesystem_plot.png)


### to_str<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ctype = "Wkt")</span>

<p>Export projection to string.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ctype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Wkt'</span>. </p>
<p style="margin-left: 4em;">Export format. Can be 'MICoordSys', 'PrettyWkt',</p>
<p style="margin-left: 4em;">'Proj4', 'Wkt', 'XML'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The coordinate system exported in the requested format.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

c = crs.CoordinateReferenceSystem('EPSG:32654')

print('--- Proj4 ---')
print(c.to_str('Proj4'))
print('--- Wkt ---')
print(c.to_str('Wkt'))
print('--- MICoordSys ---')
print(c.to_str('MICoordSys'))
```

```text
--- Proj4 ---
+proj=utm +zone=54 +datum=WGS84 +units=m +no_defs
--- Wkt ---
PROJCS["WGS 84 / UTM zone 54N",GEOGCS["WGS 84",DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563,AUTHORITY["EPSG","7030"]],AUTHORITY["EPSG","6326"]],PRIMEM["Greenwich",0,AUTHORITY["EPSG","8901"]],UNIT["degree",0.0174532925199433,AUTHORITY["EPSG","9122"]],AUTHORITY["EPSG","4326"]],PROJECTION["Transverse_Mercator"],PARAMETER["latitude_of_origin",0],PARAMETER["central_meridian",141],PARAMETER["scale_factor",0.9996],PARAMETER["false_easting",500000],PARAMETER["false_northing",0],UNIT["metre",1,AUTHORITY["EPSG","9001"]],AXIS["Easting",EAST],AXIS["Northing",NORTH],AUTHORITY["EPSG","32654"]]
--- MICoordSys ---
Earth Projection 8, 104, "m", 141, 0, 0.9996, 500000, 0
```


### to_list<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ctype = "PCI")</span>

<p>Export projection to list.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ctype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'PCI'</span>. </p>
<p style="margin-left: 4em;">Export format. Can be 'PCI', 'USGS'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">list</code>. </p>
<p style="margin-left: 4em;">The coordinate system exported as a list.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

c = crs.CoordinateReferenceSystem('EPSG:32654')

print('PCI :', c.to_list('PCI'))
print('USGS:', c.to_list('USGS'))
```

```text
PCI : ['UTM    54   D000', 'METRE', (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)]
USGS: [1, 54, (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), 12]
```


### to_dict<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Export projection to dict(json).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">dict</code>. </p>
<p style="margin-left: 4em;">The coordinate system exported as a ProjJSON dictionary.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import json
from gma import crs

d = crs.CoordinateReferenceSystem('EPSG:32654').to_dict()

print('schema:', d['$schema'])
print('type  :', d['type'])
print('name  :', d['name'])
print('keys  :', list(d.keys()))
print(json.dumps(d['base_crs']['datum'], indent=2))
```

```text
schema: https://proj.org/schemas/v0.7/projjson.schema.json
type  : ProjectedCRS
name  : WGS 84 / UTM zone 54N
keys  : ['$schema', 'type', 'name', 'base_crs', 'conversion', 'coordinate_system', 'id']
{
  "type": "GeodeticReferenceFrame",
  "name": "World Geodetic System 1984",
  "ellipsoid": {
    "name": "WGS 84",
    "semi_major_axis": 6378137,
    "inverse_flattening": 298.257223563
  }
}
```


## Property

|Property|Type|Description|
| --- | --- | --- |
| `angular_units` | tuple(float, str) | Angular unit factor and its name |
| `area_of_use` | tuple(West, South, East, North in degree) | Get the area where the coordinate system is used |
| `area_of_interest` | Geometry | The area of use's geometry of the crs in WGS84 |
| `axes_count` | int | Number of coordinate axes |
| `central_longitude` | float | Longitude of the central meridian, in degree |
| `change_longitude` | float | Offset from the central meridian to the date line, in degree |
| `datum_name` | str | Datum name |
| `gcs` | CoordinateReferenceSystem | The geographic coordinate system the projected one is based on |
| `inv_flattening` | float | Inverse flattening |
| `linear_units` | tuple(float, str) | Linear unit factor and its name |
| `name` | str | Name of the coordinate system |
| `planet` | str | The planet of the coordinate system |
| `primem` | tuple(float, str) | The prime meridian and name |
| `proj_method` | str | The projection method name |
| `radius` | float | Mean radius of the ellipsoid, in metre |
| `semi_major` | float | Semi-major axis |
| `semi_minor` | float | Semi-minor axis |
| `spheroid_name` | str | Spheroid name |
| `type` | str | Type of the coordinate system: geographic, projected or custom |
| `WKID` | tuple(str, str) | Well-known ID code and its authority |

```python
from gma import crs

crs_obj = crs.CoordinateReferenceSystem('EPSG:32646')

print('name   :', crs_obj.name)
print('type   :', crs_obj.type)
print('WKID   :', crs_obj.WKID)
print('area   :', crs_obj.area_of_use)
print('axes   :', crs_obj.axes_count, crs_obj.central_longitude)
print('units  :', crs_obj.linear_units, crs_obj.angular_units)
print('proj   :', crs_obj.proj_method, crs_obj.change_longitude)
print('datum  :', crs_obj.datum_name, crs_obj.spheroid_name)
print('ellipse:', crs_obj.semi_major, crs_obj.inv_flattening)
print('minor  :', crs_obj.semi_minor)
print('planet :', crs_obj.planet, crs_obj.radius)
print('gcs    :', crs_obj.gcs)
print('primem :', crs_obj.primem)
print('aoi    :', crs_obj.area_of_interest.gtype)
print('bounds :', crs_obj.area_of_interest.bounds)
```

```text
name   : WGS 84 / UTM zone 46N
type   : projected
WKID   : ('32646', 'EPSG')
area   : (90.0, 0.0, 96.0, 84.0)
axes   : 2 93
units  : (1.0, 'metre') (0.017453292519943295, 'degree')
proj   : Transverse_Mercator -87
datum  : WGS_1984 WGS 84
ellipse: 6378137.0 298.257223563
minor  : 6356752.314245179
planet : Earth 6367444.65712259
gcs    : <CoordinateReferenceSystem:WGS 84>
primem : (0.0, 'Greenwich')
aoi    : Polygon
bounds : (90.0, 0.0, 96.0, 84.0)
```
