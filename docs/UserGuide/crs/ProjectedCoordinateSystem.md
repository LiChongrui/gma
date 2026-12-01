---
title: ProjectedCoordinateSystem
date: 2026-11-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjectedCoordinateSystem</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ProjectedCoordinateSystem</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"GMA PCS"</span>, linear_unit = <span style="color:#48566B">"metre"</span>, proj_method = <span style="color:#48566B">"AlbersConicEqualArea"</span>, gcs = <span style="color:#48566B">"WGS84"</span>):</span></span>

<p>Create a projected coordinate system!</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'GMA PCS'</span>. </p>
<p style="margin-left: 4em;">name of the new projected coordinate system.</p>
<p style="margin-left: 2em;"><b>linear_unit</b> = <code style="text-indent: 0em;">float or str</code>. <span style="color:#48566B;"> Default 'metre'</span>. </p>
<p style="margin-left: 4em;">Linear unit value. See more default linear units: LinearUnits class!</p>
<p style="margin-left: 4em;">If you need to customize the linear unit, you can enter a real number.</p>
<p style="margin-left: 2em;"><b>proj_method</b> = <code style="text-indent: 0em;">a class of a default projection method or str(class name)</code>. <span style="color:#48566B;"> Default 'AlbersConicEqualArea'</span>. </p>
<p style="margin-left: 4em;">Projection method. If it is the name of a projection method class, it will refer</p>
<p style="margin-left: 4em;">to the default projection parameters of the projection method. See more projection</p>
<p style="margin-left: 4em;">method class: projection module!</p>
<p style="margin-left: 2em;"><b>gcs</b> = <code style="text-indent: 0em;">str, int or CoordinateReferenceSystem</code>. <span style="color:#48566B;"> Default 'WGS84'</span>. </p>
<p style="margin-left: 4em;">Geographic coordinate system in the projected coordinate system. Can be EPSG, WKT, Proj4,</p>
<p style="margin-left: 4em;">and other types of coordinate characters or a CoordinateReferenceSystem class.</p>

<div class="inherit-card">
<div class="inherit-card__label">Inheritance</div>
<div class="inherit-card__body">
<p style="margin: 0 0 0.35rem;">All properties and methods of <b>ProjectedCoordinateSystem</b> are inherited from <b>CoordinateReferenceSystem</b> - they are not repeated on this page. See the parent class documentation for details.</p>
<a class="inherit-card__btn" href="/docs/UserGuide/crs/CoordinateReferenceSystem.html">gma.crs.CoordinateReferenceSystem &rarr;</a>
</div>
</div>

## Example

```python
from gma import crs, gio

# A projected coordinate system defined with gma.crs
pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

print(pcs)
print(pcs.name, '|', pcs.type)
print(pcs.proj_method)
print(pcs.linear_units)

# The sample data can be transformed into it
ly = gio.open_vector('Australia.shp')
print(ly.to_crs(pcs).bounds)
```

```text
<CoordinateReferenceSystem:Aus_Albers>
Aus_Albers | projected
Albers_Conic_Equal_Area
(1.0, 'metre')
(13218753.031968186, 6403165.15933539, 15948117.232473277, 12282433.41044607)
```

## Method

### get_proj_parms<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Get projection parameters.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

for key, value in pcs.get_proj_parms().items():
    print(f'{key:32s} = {value["value"]} {value["unit"]}')
```

```text
Longitude of false origin        = 0 degree
Latitude of false origin         = 0 degree
Easting at false origin          = 0 metre
Northing at false origin         = 0 metre
Latitude of 1st standard parallel = 25 degree
Latitude of 2nd standard parallel = 47 degree
```


### to_str<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ctype = "Wkt")</span>

<p>Export projection to string.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ctype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Wkt'</span>. </p>
<p style="margin-left: 4em;">Export format. Can be 'MICoordSys', 'PrettyWkt', 'Proj4', 'Wkt', 'XML'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
import re
from gma import crs

pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

wkt = pcs.to_str('Wkt')

print(re.search(r'PROJECTION\[[^\]]*\]', wkt).group(0))
print(pcs.to_str('Proj4'))
```

```text
PROJECTION["Albers_Conic_Equal_Area"]
+proj=aea +lat_0=0 +lon_0=0 +lat_1=25 +lat_2=47 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs
```


### copy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>

<p>Clone crs. --> <code style="text-indent: 0em;">CoordinateReferenceSystem</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

clone = pcs.copy()

print('clone:', clone)
print('name :', clone.name)
print('same object?', clone is pcs)
```

```text
clone: <CoordinateReferenceSystem:Aus_Albers>
name : Aus_Albers
same object? False
```


## Property

### name

<p style="margin-left: 2em;">Name of the coordinate system. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.ProjectedCoordinateSystem().name)
print(crs.ProjectedCoordinateSystem(name='Aus_Albers').name)
```

```text
GMA PCS
Aus_Albers
```


### type

<p style="margin-left: 2em;">Space Reference Type. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.ProjectedCoordinateSystem().type)
```

```text
projected
```


### proj_method

<p style="margin-left: 2em;">The project method name. --> <code style="text-indent: 0em;">str</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.ProjectedCoordinateSystem().proj_method)
print(crs.ProjectedCoordinateSystem(proj_method='Mercator').proj_method)
```

```text
Albers_Conic_Equal_Area
Mercator_1SP
```


### linear_units

<p style="margin-left: 2em;">Linear units and name. --> <code style="text-indent: 0em;">tuple(float, str).</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

value, unit = crs.ProjectedCoordinateSystem().linear_units

print('value:', value)
print('unit :', unit)
print('foot :', crs.ProjectedCoordinateSystem(linear_unit=crs.LinearUnits.FOOT).linear_units)
```

```text
value: 1.0
unit : metre
foot : (0.3048, 'meter')
```


### central_longitude

<p style="margin-left: 2em;">Get the longitude of the central meridian. --> <code style="text-indent: 0em;">float</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.ProjectedCoordinateSystem().central_longitude)
print(crs.ProjectedCoordinateSystem(proj_method=crs.ProjMethods.Mercator(central_meridian=135)).central_longitude)
```

```text
0
135
```


### gcs

<p style="margin-left: 2em;">The geographic coordinate system. --> <code style="text-indent: 0em;">CoordinateReferenceSystem</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

gcs = crs.ProjectedCoordinateSystem().gcs

print('type:', type(gcs).__name__)
print('name:', gcs.name)
```

```text
type: CoordinateReferenceSystem
name: WGS 84
```


### area_of_use

<p style="margin-left: 2em;">Get the area where the coordinate system is used. --> <code style="text-indent: 0em;">tuple(West, South, East, North in degree).</code></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.ProjectedCoordinateSystem().area_of_use)
print(crs.CoordinateReferenceSystem('EPSG:32654').area_of_use)
```

```text
(-180, -90, 180, 90)
(138.0, 0.0, 144.0, 84.0)
```

<div class="inherit-card">
<div class="inherit-card__label">Inheritance</div>
<div class="inherit-card__body">
<p style="margin: 0 0 0.35rem;">All properties and methods of <b>ProjectedCoordinateSystem</b> are inherited from <b>CoordinateReferenceSystem</b> - they are not repeated on this page. See the parent class documentation for details.</p>
<a class="inherit-card__btn" href="/docs/UserGuide/crs/CoordinateReferenceSystem.html">gma.crs.CoordinateReferenceSystem &rarr;</a>
</div>
</div>
