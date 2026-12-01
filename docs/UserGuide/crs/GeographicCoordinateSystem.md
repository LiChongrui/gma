---
title: GeographicCoordinateSystem
date: 2026-11-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.GeographicCoordinateSystem</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GeographicCoordinateSystem</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"GMA GCS"</span>, angular_unit = <span style="color:#48566B">"degree"</span>, primem = <span style="color:#48566B">"Greenwich"</span>, ellipsoid = <span style="color:#48566B">"WGS_84"</span>, datum = <span style="color:#48566B">None</span>):</span></span>

<p>Create a geographic coordinate system!</p>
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

### name

<p style="margin-left: 2em;">Name of the coordinate system. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().name)
print(crs.GeographicCoordinateSystem(name='GDA94').name)
```

```text
GMA GCS
GDA94
```


### type

<p style="margin-left: 2em;">Space Reference Type. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().type)
```

```text
geographic
```


### angular_units

<p style="margin-left: 2em;">Angular units. --> <code style="text-indent: 0em;">tuple(float, str)</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

value, unit = crs.GeographicCoordinateSystem().angular_units

print('value:', value)
print('unit :', unit)
print('arc second:', crs.AngleUnits.ARC_SECOND)
```

```text
value: 0.017453292519943295
unit : degree
arc second: 4.848136811095355e-06
```


### primem

<p style="margin-left: 2em;">The prime meridian and name. --> <code style="text-indent: 0em;">tuple(float, str)</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

value, name = crs.GeographicCoordinateSystem().primem

print('value:', value)
print('name :', name)
print('Luoyang:', crs.Primems.Luoyang)
```

```text
value: 0.0
name : Greenwich
Luoyang: 112.5522641
```


### datum_name

<p style="margin-left: 2em;">Datum name. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().datum_name)
print(crs.GeographicCoordinateSystem(ellipsoid='GRS_1980').datum_name)
```

```text
WGS_1984
GRS_1980
```


### spheroid_name

<p style="margin-left: 2em;">Spheroid name. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().spheroid_name)
print(crs.GeographicCoordinateSystem(ellipsoid='GRS_1980').spheroid_name)
```

```text
WGS_84
GRS_1980
```


### central_longitude

<p style="margin-left: 2em;">Get the longitude of the central meridian. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().central_longitude)
print(crs.GeographicCoordinateSystem(primem=crs.Primems.Luoyang).central_longitude)
```

```text
0.0
112.5522641
```


### area_of_use

<p style="margin-left: 2em;">Get the area where the coordinate system is used. --> <code style="text-indent: 0em;">tuple(West, South, East, North in degree).</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().area_of_use)
```

```text
(-180.0, -90, 180.0, 90)
```


### semi_major

<p style="margin-left: 2em;">Semi-major axis. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().semi_major)
```

```text
6378137.0
```


### inv_flattening

<p style="margin-left: 2em;">Inverse flattening. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.GeographicCoordinateSystem().inv_flattening)
```

```text
298.2572236
```


### gcs

<p style="margin-left: 2em;">The geographic coordinate system. --> <code style="text-indent: 0em;">CoordinateReferenceSystem</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

gcs = crs.GeographicCoordinateSystem().gcs

print('type:', type(gcs).__name__)
print('name:', gcs.name)
```

```text
type: CoordinateReferenceSystem
name: GMA GCS
```

<div class="inherit-card">
<div class="inherit-card__label">Inheritance</div>
<div class="inherit-card__body">
<p style="margin: 0 0 0.35rem;">All properties and methods of <b>GeographicCoordinateSystem</b> are inherited from <b>CoordinateReferenceSystem</b> - they are not repeated on this page. See the parent class documentation for details.</p>
<a class="inherit-card__btn" href="/docs/UserGuide/crs/CoordinateReferenceSystem.html">gma.crs.CoordinateReferenceSystem &rarr;</a>
</div>
</div>
