---
title: GeographicCoordinateSystem
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.GeographicCoordinateSystem</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GeographicCoordinateSystem</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"GMA GCS"</span>, angular_unit = <span style="color:#48566B">"degree"</span>, primem = <span style="color:#48566B">"Greenwich"</span>, ellipsoid = <span style="color:#48566B">"WGS_84"</span>, datum = <span style="color:#48566B">None</span>):</span></span>

<p>A geographic coordinate system, built from a unit, a prime meridian and an ellipsoid.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'GMA GCS'</span>. </p>
<p style="margin-left: 4em;">Name of the new geographical coordinate system.</p>
<p style="margin-left: 2em;"><b>angular_unit</b> = <code style="text-indent: 0em;">float or str</code>. <span style="color:#48566B;"> Default 'Degree'</span>. </p>
<p style="margin-left: 4em;">Angular unit value. See more default angular units: AngularUnits class!</p>
<p style="margin-left: 4em;">If you need to customize the angle unit, you can enter a real number.</p>
<p style="margin-left: 2em;"><b>primem</b> = <code style="text-indent: 0em;">float or str</code>. <span style="color:#48566B;"> Default 'Greenwich'</span>. </p>
<p style="margin-left: 4em;">Prime meridian. See more default prime meridians: PRIMEMs class!</p>
<p style="margin-left: 4em;">If you need to customize the prime meridian, you can enter a real number.</p>
<p style="margin-left: 2em;"><b>ellipsoid</b> = <code style="text-indent: 0em;">str or a class of Ellipsoid</code>. <span style="color:#48566B;"> Default 'WGS84'</span>. </p>
<p style="margin-left: 4em;">Ellipsoid. See more default prime ellipsoids: Ellips class!</p>
<p style="margin-left: 4em;">If you need to customize the ellipsoid, please use the Ellipsoid class to initialize.</p>
<p style="margin-left: 2em;"><b>datum</b> = <code style="text-indent: 0em;">None or a class of Datum</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Datum. If None, the ellipsoid is automatically configured based on the datum.</p>
<p style="margin-left: 4em;">If it is a class of Datum, the parameter of Ellipsoid will be ignored.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">CoordinateReferenceSystem</code>. </p>

<div class="inherit-card">
<div class="inherit-card__label">Inheritance</div>
<div class="inherit-card__body">
<p style="margin: 0 0 0.35rem;">All properties and methods of <b>GeographicCoordinateSystem</b> are inherited from <b>CoordinateReferenceSystem</b> - they are not repeated on this page. See the parent class documentation for details.</p>
<a class="inherit-card__btn" href="/docs/UserGuide/crs/CoordinateReferenceSystem.html">gma.crs.CoordinateReferenceSystem &rarr;</a>
</div>
</div>

## Example

```python
from gma import crs

gcs = crs.GeographicCoordinateSystem()

print(gcs)
print(gcs.name, '|', gcs.type)
print(gcs.angular_units)
print(gcs.primem)
```

```text
<CoordinateReferenceSystem:GMA GCS>
GMA GCS | geographic
(0.017453292519943295, 'degree')
(0.0, 'Greenwich')
```

## Method

### to_str<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ctype = "Wkt")</span>

<p>Export projection to string.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ctype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Wkt'</span>. </p>
<p style="margin-left: 4em;">Export format. Can be 'MICoordSys', 'PrettyWkt', 'Proj4', 'Wkt', 'XML'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

gcs = crs.GeographicCoordinateSystem(name='GDA94', ellipsoid='GRS_1980')

print(gcs.to_str('Wkt'))
print(gcs.to_str('Proj4'))
```

```text
GEOGCS["GDA94",DATUM["GRS_1980",SPHEROID["GRS_1980",6378137,298.2572236]],PRIMEM["Greenwich",0],UNIT["degree",0.0174532925199433],AXIS["Longitude",EAST],AXIS["Latitude",NORTH]]
+proj=longlat +a=6378137 +rf=298.2572236 +no_defs
```


### to_dict<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Export projection to dict(json).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

d = crs.GeographicCoordinateSystem(name='GDA94', ellipsoid='GRS_1980').to_dict()

print('type:', d['type'])
print('name:', d['name'])
print('datum:', d['datum']['name'])
```

```text
type: GeographicCRS
name: GDA94
datum: GRS_1980
```


### get_proj_parms<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Get projection parameters.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().get_proj_parms())
```

```text
{}
```


## Property

|Property|Type|Description|
| --- | --- | --- |
| `name` | str | Name of the coordinate system |
| `type` | str | Type of the coordinate system: geographic, projected or custom |
| `angular_units` | tuple(float, str) | Angular unit factor and its name |
| `primem` | tuple(float, str) | The prime meridian and name |
| `datum_name` | str | Datum name |
| `spheroid_name` | str | Spheroid name |
| `central_longitude` | float | Longitude of the central meridian, in degree |
| `area_of_use` | tuple(West, South, East, North in degree) | Get the area where the coordinate system is used |
| `semi_major` | float | Semi-major axis |
| `inv_flattening` | float | Inverse flattening |
| `gcs` | CoordinateReferenceSystem | The geographic coordinate system the projected one is based on |

```python
from gma import crs

gcs = crs.GeographicCoordinateSystem(name='WGS 84',
                                     angular_unit='degree',
                                     primem='Greenwich',
                                     ellipsoid='WGS_84')

print('name  :', gcs.name)
print('type  :', gcs.type)
print('units :', gcs.angular_units)
print('primem:', gcs.primem)
print('datum :', gcs.datum_name, gcs.spheroid_name)
print('lon   :', gcs.central_longitude)
print('area  :', gcs.area_of_use)
print('axes  :', gcs.semi_major, gcs.inv_flattening)
print('gcs   :', gcs.gcs)
```

```text
name  : WGS 84
type  : geographic
units : (0.017453292519943295, 'degree')
primem: (0.0, 'Greenwich')
datum : WGS_1984 WGS_84
lon   : 0.0
area  : (-180.0, -90, 180.0, 90)
axes  : 6378137.0 298.2572236
gcs   : <CoordinateReferenceSystem:WGS 84>
```
