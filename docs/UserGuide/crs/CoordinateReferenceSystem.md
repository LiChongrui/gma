---
title: CoordinateReferenceSystem
date: 2026-11-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.CoordinateReferenceSystem</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CoordinateReferenceSystem</span><span style="font-style: italic; color: black;font-size: 130%;">(crs = <span style="color:#48566B">"WGS84"</span>):</span></span>

<p>Coordinate system!</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'WGS84'</span>. </p>
<p style="margin-left: 4em;">Coordinate system. Can be EPSG, WKT, Proj4 and other types of coordinate characters, or a CoordinateReferenceSystem object.</p>

## Example

```python
from gma import crs, gio

# The CRS carried by the sample data
ly = gio.open_vector('Australia.shp')
crs_obj = ly.crs

print(crs_obj)
print(crs_obj.name, '|', crs_obj.type)
```

```text
<CoordinateReferenceSystem:WGS 84>
WGS 84 | geographic
```

## Method

### copy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Clone crs. --> <code style="text-indent: 0em;">CoordinateReferenceSystem</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">CoordinateReferenceSystem</code>. </p>
<p style="margin-left: 4em;">A clone of the coordinate reference system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs, gio

ly = gio.open_vector('Australia.shp')
crs_obj = ly.crs

clone = crs_obj.copy()

print('clone :', clone)
print('name  :', clone.name)
print('same object?', clone is crs_obj)
```

```text
clone : <CoordinateReferenceSystem:WGS 84>
name  : WGS 84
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


### plot<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ax = None)</span>

<p>Make area of use of the CoordinateReferenceSystem in world.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">None or matplotlib.~.AxesSubplot</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">A matplotlib subplot. If None, a default axes will be created.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other plotting parameters of CoordinateReferenceSystem's geometry. For more, see:</p>
<p style="margin-left: 4em;">~.carto.utils.PolyCollection.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.~.AxesSubplot</code>. </p>
<p style="margin-left: 4em;">The axes with the area of use drawn on a world map.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import matplotlib.pyplot as plt
from gma import crs, gio

fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))

# The area of use of a global CRS ...
crs.CoordinateReferenceSystem('EPSG:4326').plot(ax=axs[0])

# ... and of a regional one, with the sample data on top
crs.CoordinateReferenceSystem('EPSG:32654').plot(ax=axs[1])
gio.open_vector('Australia.shp').plot(ax=axs[1], facecolor='none',
                                       edgecolor='#d7301f', linewidth=1.2)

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

### angular_units

<p style="margin-left: 2em;">Angular units. --> <code style="text-indent: 0em;">tuple(float, str)</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

value, unit = crs.CoordinateReferenceSystem('EPSG:4326').angular_units

print('value:', value)
print('unit :', unit)
```

```text
value: 0.017453292519943295
unit : degree
```


### area_of_use

<p style="margin-left: 2em;">Get the area where the coordinate system is used. --> <code style="text-indent: 0em;">tuple(West, South, East, North in degree).</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

west, south, east, north = crs.CoordinateReferenceSystem('EPSG:32654').area_of_use

print('west :', west)
print('south:', south)
print('east :', east)
print('north:', north)
```

```text
west : 138.0
south: 0.0
east : 144.0
north: 84.0
```


### area_of_interest

<p style="margin-left: 2em;">The area of use's geometry of the crs in WGS84. --> <code style="text-indent: 0em;">Geometry.</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

aoi = crs.CoordinateReferenceSystem('EPSG:32654').area_of_interest

print('type  :', type(aoi).__name__)
print('gtype :', aoi.gtype)
print('bounds:', aoi.bounds)
```

```text
type  : Geometry
gtype : Polygon
bounds: (138.0, 0.0, 144.0, 84.0)
```


### axes_count

<p style="margin-left: 2em;">Number of coordinate axes. --> <code style="text-indent: 0em;">int</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').axes_count)
print(crs.CoordinateReferenceSystem('EPSG:32654').axes_count)
```

```text
2
2
```


### central_longitude

<p style="margin-left: 2em;">Get the longitude of the central meridian. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').central_longitude)
print(crs.CoordinateReferenceSystem('EPSG:32654').central_longitude)
```

```text
0.0
141
```


### change_longitude

<p style="margin-left: 2em;">Date Line --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').change_longitude)
```

```text
180.0
```


### datum_name

<p style="margin-left: 2em;">Datum name. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').datum_name)
print(crs.CoordinateReferenceSystem('EPSG:32654').datum_name)
```

```text
WGS_1984
WGS_1984
```


### gcs

<p style="margin-left: 2em;">Get projection parameters. --> <code style="text-indent: 0em;">CoordinateReferenceSystem</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

gcs = crs.CoordinateReferenceSystem('EPSG:32654').gcs

print('type:', type(gcs).__name__)
print('name:', gcs.name)
```

```text
type: CoordinateReferenceSystem
name: WGS 84
```


### inv_flattening

<p style="margin-left: 2em;">Inverse flattening. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').inv_flattening)
```

```text
298.257223563
```


### linear_units

<p style="margin-left: 2em;">Linear units and name. --> <code style="text-indent: 0em;">tuple(float, str).</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

value, unit = crs.CoordinateReferenceSystem('EPSG:32654').linear_units

print('value:', value)
print('unit :', unit)
```

```text
value: 1.0
unit : metre
```


### name

<p style="margin-left: 2em;">Name of the coordinate system. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').name)
print(crs.CoordinateReferenceSystem('EPSG:32654').name)
```

```text
WGS 84
WGS 84 / UTM zone 54N
```


### planet

<p style="margin-left: 2em;">The planet of the coordinate system. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').planet)
```

```text
Earth
```


### primem

<p style="margin-left: 2em;">The prime meridian and name. --> <code style="text-indent: 0em;">tuple(float, str)</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

value, name = crs.CoordinateReferenceSystem('EPSG:4326').primem

print('value:', value)
print('name :', name)
```

```text
value: 0.0
name : Greenwich
```


### proj_method

<p style="margin-left: 2em;">The project method name. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').proj_method)
print(crs.CoordinateReferenceSystem('EPSG:32654').proj_method)
```

```text
None
Transverse_Mercator
```


### radius

<p style="margin-left: 2em;">Ellipsoid radius. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').radius)
```

```text
6367444.65712259
```


### semi_major

<p style="margin-left: 2em;">Semi-major axis. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').semi_major)
```

```text
6378137.0
```


### semi_minor

<p style="margin-left: 2em;">Semi-minor axis. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').semi_minor)
```

```text
6356752.314245179
```


### spheroid_name

<p style="margin-left: 2em;">Spheroid name. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').spheroid_name)
```

```text
WGS 84
```


### type

<p style="margin-left: 2em;">Space Reference Type. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').type)
print(crs.CoordinateReferenceSystem('EPSG:32654').type)
```

```text
geographic
projected
```


### WKID

<p style="margin-left: 2em;">Well-known ID Code and name. --> <code style="text-indent: 0em;">tuple(float, str)</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

code, authority = crs.CoordinateReferenceSystem('EPSG:32654').WKID

print('code     :', code)
print('authority:', authority)
```

```text
code     : 32654
authority: EPSG
```
