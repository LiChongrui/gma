---
title: ProjMethods
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ProjMethods</span></span>

<p>The container of the 34 built-in projection method classes. Each method is a nested class mounted as an attribute, so it is instantiated as <code style="text-indent: 0em;">crs.ProjMethods.Aitoff(...)</code>. The instance holds the parameters and renders the <code style="text-indent: 0em;">PROJECTION</code> fragment of the WKT, and it can be passed to a projected coordinate system as its <code style="text-indent: 0em;">proj_method</code>.</p>

## Example

```python
from gma import crs

# The built-in projection methods
methods = [n for n in dir(crs.ProjMethods) if not n.startswith('_')]
print(len(methods), methods[:5])

# An instance keeps the parameters of the method
method = crs.ProjMethods.AlbersConicEqualArea(standard_parallel_1=25,
                                              standard_parallel_2=47)
print(method)
print(method.pars)

# And builds a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Albers_Asia',
                                    proj_method=method, gcs='EPSG:4326')
print(pcs.proj_method)
```

```text
34 ['Aitoff', 'AlbersConicEqualArea', 'AzimuthalEquidistant', 'Bonne', 'CassiniSoldner']
<ProjMethod:AlbersConicEqualArea>
{'longitude_of_center': 0, 'latitude_of_center': 0, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': 25, 'standard_parallel_2': 47}
Albers_Conic_Equal_Area
```

## Parameters

<p>The parameters shared by the methods, in alphabetical order. Every one of them is optional, the default value is listed in the signature of each method, and a value outside the range raises <code style="text-indent: 0em;">ProjError</code>.</p>

|Parameter|Range|Description|
|---|---|---|
|<code style="text-indent: 0em;">central_meridian</code>|[-180°, 180°]|The central meridian.|
|<code style="text-indent: 0em;">false_easting</code>|—|X offset from planar origin.|
|<code style="text-indent: 0em;">false_northing</code>|—|Y offset from planar origin.|
|<code style="text-indent: 0em;">latitude_of_center</code>|[-90°, 90°]|The central latitude.|
|<code style="text-indent: 0em;">latitude_of_origin</code>|[-90°, 90°]|The origin latitude.|
|<code style="text-indent: 0em;">longitude_of_center</code>|[-180°, 180°]|The central longitude.|
|<code style="text-indent: 0em;">scale_factor</code>|—|The scale factor.|
|<code style="text-indent: 0em;">standard_parallel_1</code>|[-90°, 90°]|The first standard parallels latitude of correct scale.|
|<code style="text-indent: 0em;">standard_parallel_2</code>|[-90°, 90°]|The second standard parallels latitude of correct scale.|

## Method

### Aitoff

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Aitoff</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Aitoff</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Aitoff projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Aitoff(central_meridian=105,
                                false_easting=500000)

print(method.name)
print(method.pars)
```

```text
Aitoff
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### AlbersConicEqualArea

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.AlbersConicEqualArea</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">AlbersConicEqualArea</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">25</span>, standard_parallel_2 = <span style="color:#48566B">47</span>):</span></span>

<p>Albers Conic Equal Area projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>latitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 25</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>standard_parallel_2</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 47</span>. </p>
<p style="margin-left: 4em;">The second standard parallels latitude of correct scale.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center=105,
                                              latitude_of_center=25)

print(method.name)
print(method.pars)
```

```text
AlbersConicEqualArea
{'longitude_of_center': 105, 'latitude_of_center': 25, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': 25, 'standard_parallel_2': 47}
```

### AzimuthalEquidistant

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.AzimuthalEquidistant</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">AzimuthalEquidistant</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">90</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Azimuthal equidistant projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>latitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 90</span>. </p>
<p style="margin-left: 4em;">The central latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.AzimuthalEquidistant(longitude_of_center=105,
                                              latitude_of_center=25)

print(method.name)
print(method.pars)
```

```text
AzimuthalEquidistant
{'longitude_of_center': 105, 'latitude_of_center': 25, 'false_easting': 0, 'false_northing': 0}
```

### Bonne

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Bonne</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Bonne</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Bonne projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Bonne(central_meridian=105,
                               standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
Bonne
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```

### CassiniSoldner

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.CassiniSoldner</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CassiniSoldner</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Cassini soldner projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>latitude_of_origin</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The origin latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.CassiniSoldner(central_meridian=105,
                                        latitude_of_origin=25)

print(method.name)
print(method.pars)
```

```text
CassiniSoldner
{'latitude_of_origin': 25, 'central_meridian': 105, 'false_easting': 0, 'false_northing': 0}
```

### CompactMiller

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.CompactMiller</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CompactMiller</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Compact Miller projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.CompactMiller(central_meridian=105,
                                       false_easting=500000)

print(method.name)
print(method.pars)
```

```text
CompactMiller
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### CylindricalEqualArea

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.CylindricalEqualArea</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CylindricalEqualArea</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">30</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Cylindrical equal area projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 30</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.CylindricalEqualArea(central_meridian=105,
                                              standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
CylindricalEqualArea
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```

### EckertI

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertI</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertI</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert I projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertI(central_meridian=105,
                                 false_easting=500000)

print(method.name)
print(method.pars)
```

```text
EckertI
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### EckertII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert II projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertII(central_meridian=105,
                                  false_easting=500000)

print(method.name)
print(method.pars)
```

```text
EckertII
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### EckertIII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertIII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertIII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert III projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertIII(central_meridian=105,
                                   false_easting=500000)

print(method.name)
print(method.pars)
```

```text
EckertIII
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### EckertIV

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertIV</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertIV</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert IV projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertIV(central_meridian=105,
                                  false_easting=500000)

print(method.name)
print(method.pars)
```

```text
EckertIV
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### EckertV

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertV</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertV</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert V projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertV(central_meridian=105,
                                 false_easting=500000)

print(method.name)
print(method.pars)
```

```text
EckertV
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### EckertVI

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertVI</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertVI</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert VI projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertVI(central_meridian=105,
                                  false_easting=500000)

print(method.name)
print(method.pars)
```

```text
EckertVI
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### EquidistantConic

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EquidistantConic</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EquidistantConic</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, standard_parallel_2 = <span style="color:#48566B">60</span>):</span></span>

<p>Equidistant Conic projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>latitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>standard_parallel_2</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The second standard parallels latitude of correct scale.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EquidistantConic(longitude_of_center=105,
                                          latitude_of_center=25)

print(method.name)
print(method.pars)
```

```text
EquidistantConic
{'longitude_of_center': 105, 'latitude_of_center': 25, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': 60, 'standard_parallel_2': 60}
```

### Equirectangular

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Equirectangular</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Equirectangular</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Equirectangular projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Equirectangular(central_meridian=105,
                                         standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
Equirectangular
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```

### GallStereographic

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.GallStereographic</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GallStereographic</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Gall Stereographic projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.GallStereographic(central_meridian=105,
                                           false_easting=500000)

print(method.name)
print(method.pars)
```

```text
GallStereographic
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### GoodeHomolosine

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.GoodeHomolosine</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GoodeHomolosine</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Goode Homolosine projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.GoodeHomolosine(central_meridian=105,
                                         false_easting=500000)

print(method.name)
print(method.pars)
```

```text
GoodeHomolosine
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### LambertAzimuthalEqualArea

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.LambertAzimuthalEqualArea</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">LambertAzimuthalEqualArea</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">90</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Lambert Azimuthal Equal Area projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>latitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 90</span>. </p>
<p style="margin-left: 4em;">The central latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.LambertAzimuthalEqualArea(longitude_of_center=105,
                                                   latitude_of_center=25)

print(method.name)
print(method.pars)
```

```text
LambertAzimuthalEqualArea
{'longitude_of_center': 105, 'latitude_of_center': 25, 'false_easting': 0, 'false_northing': 0}
```

### LambertConformalConic2SP

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.LambertConformalConic2SP</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">LambertConformalConic2SP</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, standard_parallel_2 = <span style="color:#48566B">60</span>):</span></span>

<p>Lambert Conformal Conic 2SP projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>latitude_of_origin</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The origin latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>standard_parallel_2</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The second standard parallels latitude of correct scale.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.LambertConformalConic2SP(central_meridian=105,
                                                  latitude_of_origin=25)

print(method.name)
print(method.pars)
```

```text
LambertConformalConic2SP
{'central_meridian': 105, 'latitude_of_origin': 25, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': 60, 'standard_parallel_2': 60}
```

### Loximuthal

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Loximuthal</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Loximuthal</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Loximuthal projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>latitude_of_origin</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The origin latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Loximuthal(central_meridian=105,
                                    latitude_of_origin=25)

print(method.name)
print(method.pars)
```

```text
Loximuthal
{'central_meridian': 105, 'latitude_of_origin': 25, 'false_easting': 0, 'false_northing': 0}
```

### Mercator

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Mercator</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Mercator</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, scale_factor = <span style="color:#48566B">1</span>):</span></span>

<p>Mercator 1sp projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>
<p style="margin-left: 2em;"><b>scale_factor</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The scale factor.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Mercator(central_meridian=105,
                                  false_easting=500000)

print(method.name)
print(method.pars)
```

```text
Mercator
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0, 'scale_factor': 1}
```

### Mercator2SP

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Mercator2SP</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Mercator2SP</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Mercator 2SP projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Mercator2SP(central_meridian=105,
                                     standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
Mercator2SP
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```

### Mollweide

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Mollweide</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Mollweide</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Mollweide projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Mollweide(longitude_of_center=105,
                                   false_easting=500000)

print(method.name)
print(method.pars)
```

```text
Mollweide
{'longitude_of_center': 105, 'false_easting': 500000, 'false_northing': 0}
```

### NaturalEarth

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.NaturalEarth</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">NaturalEarth</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Natural earth projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.NaturalEarth(central_meridian=105,
                                      false_easting=500000)

print(method.name)
print(method.pars)
```

```text
NaturalEarth
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### NaturalEarthII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.NaturalEarthII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">NaturalEarthII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Natural earth II projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.NaturalEarthII(central_meridian=105,
                                        false_easting=500000)

print(method.name)
print(method.pars)
```

```text
NaturalEarthII
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### Polyconic

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Polyconic</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Polyconic</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Polyconic projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>latitude_of_origin</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The origin latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Polyconic(central_meridian=105,
                                   latitude_of_origin=25)

print(method.name)
print(method.pars)
```

```text
Polyconic
{'latitude_of_origin': 25, 'central_meridian': 105, 'false_easting': 0, 'false_northing': 0}
```

### Robinson

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Robinson</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Robinson</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Robinson projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Robinson(longitude_of_center=105,
                                  false_easting=500000)

print(method.name)
print(method.pars)
```

```text
Robinson
{'longitude_of_center': 105, 'false_easting': 500000, 'false_northing': 0}
```

### Sinusoidal

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Sinusoidal</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Sinusoidal</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Sinusoidal projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>longitude_of_center</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central longitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Sinusoidal(longitude_of_center=105,
                                    false_easting=500000)

print(method.name)
print(method.pars)
```

```text
Sinusoidal
{'longitude_of_center': 105, 'false_easting': 500000, 'false_northing': 0}
```

### Times

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Times</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Times</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Times projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Times(central_meridian=105,
                               false_easting=500000)

print(method.name)
print(method.pars)
```

```text
Times
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### TransverseMercator

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.TransverseMercator</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">TransverseMercator</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, scale_factor = <span style="color:#48566B">1</span>):</span></span>

<p>Transverse Mercator projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>latitude_of_origin</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The origin latitude.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>
<p style="margin-left: 2em;"><b>scale_factor</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The scale factor.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.TransverseMercator(central_meridian=105,
                                            latitude_of_origin=25)

print(method.name)
print(method.pars)
```

```text
TransverseMercator
{'latitude_of_origin': 25, 'central_meridian': 105, 'false_easting': 0, 'false_northing': 0, 'scale_factor': 1}
```

### VanDerGrinten

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.VanDerGrinten</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">VanDerGrinten</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Van der Grinten projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.VanDerGrinten(central_meridian=105,
                                       false_easting=500000)

print(method.name)
print(method.pars)
```

```text
VanDerGrinten
{'central_meridian': 105, 'false_easting': 500000, 'false_northing': 0}
```

### WinkelI

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.WinkelI</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WinkelI</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Winkel I projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.WinkelI(central_meridian=105,
                                 standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
WinkelI
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```

### WinkelII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.WinkelII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WinkelII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Winkel II projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.WinkelII(central_meridian=105,
                                  standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
WinkelII
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```

### WinkelTripel

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.WinkelTripel</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WinkelTripel</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Winkel Tripel projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>

<p style="margin-left: 2em;"><b>central_meridian</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The central meridian.</p>
<p style="margin-left: 2em;"><b>standard_parallel_1</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 60</span>. </p>
<p style="margin-left: 4em;">The first standard parallels latitude of correct scale.</p>
<p style="margin-left: 2em;"><b>false_easting</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">X offset from planar origin.</p>
<p style="margin-left: 2em;"><b>false_northing</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Y offset from planar origin.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.WinkelTripel(central_meridian=105,
                                      standard_parallel_1=25)

print(method.name)
print(method.pars)
```

```text
WinkelTripel
{'central_meridian': 105, 'standard_parallel_1': 25, 'false_easting': 0, 'false_northing': 0}
```
