---
title: ProjMethods
date: 2026-11-20
---

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[const] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">ProjMethods</span></span>

<p>The projection methods container. All supported projection methods are mounted as attributes - each attribute is a projection method class, and instantiating it creates a projection method object which holds the parameters and renders the <code style="text-indent: 0em;">PROJECTION</code> fragment of WKT (attributes: <b>name</b>, <b>pars</b>).</p>



## Parameters

<p>Parameters shared by projection methods. The default value of each parameter depends on the method and is shown in each method signature below. Values outside the range raise an error.</p>

| Parameter | Range | Description |
| --- | --- | --- |
| <code style="text-indent: 0em;">central_meridian</code> | [-180°, 180°] | The central meridian. |
| <code style="text-indent: 0em;">false_easting</code> | — | X offset from planar origin. |
| <code style="text-indent: 0em;">false_northing</code> | — | Y offset from planar origin. |
| <code style="text-indent: 0em;">latitude_of_center</code> | [-90°, 90°] | The central latitude. |
| <code style="text-indent: 0em;">latitude_of_origin</code> | [-90°, 90°] | The origin latitude. |
| <code style="text-indent: 0em;">longitude_of_center</code> | [-180°, 180°] | The central longitude. |
| <code style="text-indent: 0em;">scale_factor</code> | — | The scale factor. |
| <code style="text-indent: 0em;">standard_parallel_1</code> | [-90°, 90°] | The first standard parallels latitude of correct scale. |
| <code style="text-indent: 0em;">standard_parallel_2</code> | [-90°, 90°] | The second standard parallels latitude of correct scale. |

## Example

```python
from gma import crs

# All projection methods shipped with gma
methods = [n for n in dir(crs.ProjMethods) if not n.startswith('_')]

print(len(methods))
print(methods[:8])

# A projection method object holds its name and its parameters
method = crs.ProjMethods.Mercator(central_meridian=135)

print(method.name)
print(method.pars)
```

```text
34
['Aitoff', 'AlbersConicEqualArea', 'AzimuthalEquidistant', 'Bonne', 'CassiniSoldner', 'CompactMiller', 'CylindricalEqualArea', 'EckertI']
Mercator
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0, 'scale_factor': 1}
```

<p>Every method below is demonstrated with parameters chosen for Australia (central meridian 135&deg;E, standard parallels 18&deg;S / 36&deg;S), so that the returned parameters can be read as a real projection setup.</p>

![The sample data in six different projection methods](/img/crs/projmethods_methods.png)

## Method

### Aitoff

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Aitoff</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Aitoff</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Aitoff projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Aitoff(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Aitoff', proj_method=method)

print(pcs.proj_method)
```

```text
Aitoff
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Aitoff
```


### AlbersConicEqualArea

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.AlbersConicEqualArea</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">AlbersConicEqualArea</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">25</span>, standard_parallel_2 = <span style="color:#48566B">47</span>):</span></span>

<p>Albers Conic Equal Area projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center=135, latitude_of_center=-25, standard_parallel_1=-18, standard_parallel_2=-36)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_AlbersConicEqualArea', proj_method=method)

print(pcs.proj_method)
```

```text
AlbersConicEqualArea
{'longitude_of_center': 135, 'latitude_of_center': -25, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': -18, 'standard_parallel_2': -36}
Albers_Conic_Equal_Area
```


### AzimuthalEquidistant

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.AzimuthalEquidistant</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">AzimuthalEquidistant</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">90</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Azimuthal equidistant projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.AzimuthalEquidistant(longitude_of_center=135, latitude_of_center=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_AzimuthalEquidistant', proj_method=method)

print(pcs.proj_method)
```

```text
AzimuthalEquidistant
{'longitude_of_center': 135, 'latitude_of_center': -25, 'false_easting': 0, 'false_northing': 0}
Azimuthal_Equidistant
```


### Bonne

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Bonne</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Bonne</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Bonne projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Bonne(central_meridian=135, standard_parallel_1=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Bonne', proj_method=method)

print(pcs.proj_method)
```

```text
Bonne
{'central_meridian': 135, 'standard_parallel_1': -25, 'false_easting': 0, 'false_northing': 0}
Bonne
```


### CassiniSoldner

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.CassiniSoldner</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CassiniSoldner</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Cassini soldner projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.CassiniSoldner(central_meridian=135, latitude_of_origin=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_CassiniSoldner', proj_method=method)

print(pcs.proj_method)
```

```text
CassiniSoldner
{'latitude_of_origin': -25, 'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Cassini_Soldner
```


### CompactMiller

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.CompactMiller</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CompactMiller</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Compact Miller projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.CompactMiller(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_CompactMiller', proj_method=method)

print(pcs.proj_method)
```

```text
CompactMiller
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Compact_Miller
```


### CylindricalEqualArea

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.CylindricalEqualArea</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CylindricalEqualArea</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">30</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Cylindrical equal area projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.CylindricalEqualArea(central_meridian=135, standard_parallel_1=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_CylindricalEqualArea', proj_method=method)

print(pcs.proj_method)
```

```text
CylindricalEqualArea
{'central_meridian': 135, 'standard_parallel_1': -25, 'false_easting': 0, 'false_northing': 0}
Cylindrical_Equal_Area
```


### EckertI

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertI</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertI</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert I projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertI(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EckertI', proj_method=method)

print(pcs.proj_method)
```

```text
EckertI
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Eckert_I
```


### EckertII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert II projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertII(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EckertII', proj_method=method)

print(pcs.proj_method)
```

```text
EckertII
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Eckert_II
```


### EckertIII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertIII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertIII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert III projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertIII(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EckertIII', proj_method=method)

print(pcs.proj_method)
```

```text
EckertIII
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Eckert_III
```


### EckertIV

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertIV</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertIV</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert IV projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertIV(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EckertIV', proj_method=method)

print(pcs.proj_method)
```

```text
EckertIV
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Eckert_IV
```


### EckertV

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertV</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertV</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert V projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertV(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EckertV', proj_method=method)

print(pcs.proj_method)
```

```text
EckertV
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Eckert_V
```


### EckertVI

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EckertVI</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EckertVI</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Eckert VI projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EckertVI(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EckertVI', proj_method=method)

print(pcs.proj_method)
```

```text
EckertVI
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Eckert_VI
```


### EquidistantConic

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.EquidistantConic</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">EquidistantConic</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, standard_parallel_2 = <span style="color:#48566B">60</span>):</span></span>

<p>Equidistant Conic projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.EquidistantConic(longitude_of_center=135, latitude_of_center=-25, standard_parallel_1=-18, standard_parallel_2=-36)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_EquidistantConic', proj_method=method)

print(pcs.proj_method)
```

```text
EquidistantConic
{'longitude_of_center': 135, 'latitude_of_center': -25, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': -18, 'standard_parallel_2': -36}
Equidistant_Conic
```


### Equirectangular

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Equirectangular</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Equirectangular</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Equirectangular projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Equirectangular(central_meridian=135, standard_parallel_1=0)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Equirectangular', proj_method=method)

print(pcs.proj_method)
```

```text
Equirectangular
{'central_meridian': 135, 'standard_parallel_1': 0, 'false_easting': 0, 'false_northing': 0}
Equirectangular
```


### GallStereographic

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.GallStereographic</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GallStereographic</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Gall Stereographic projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.GallStereographic(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_GallStereographic', proj_method=method)

print(pcs.proj_method)
```

```text
GallStereographic
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Gall_Stereographic
```


### GoodeHomolosine

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.GoodeHomolosine</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">GoodeHomolosine</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Goode Homolosine projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.GoodeHomolosine(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_GoodeHomolosine', proj_method=method)

print(pcs.proj_method)
```

```text
GoodeHomolosine
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Goode_Homolosine
```


### LambertAzimuthalEqualArea

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.LambertAzimuthalEqualArea</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">LambertAzimuthalEqualArea</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, latitude_of_center = <span style="color:#48566B">90</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Lambert Azimuthal Equal Area projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.LambertAzimuthalEqualArea(longitude_of_center=135, latitude_of_center=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_LambertAzimuthalEqualArea', proj_method=method)

print(pcs.proj_method)
```

```text
LambertAzimuthalEqualArea
{'longitude_of_center': 135, 'latitude_of_center': -25, 'false_easting': 0, 'false_northing': 0}
Lambert_Azimuthal_Equal_Area
```


### LambertConformalConic2SP

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.LambertConformalConic2SP</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">LambertConformalConic2SP</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, standard_parallel_2 = <span style="color:#48566B">60</span>):</span></span>

<p>Lambert Conformal Conic 2SP projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.LambertConformalConic2SP(central_meridian=135, latitude_of_origin=-25, standard_parallel_1=-18, standard_parallel_2=-36)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_LambertConformalConic2SP', proj_method=method)

print(pcs.proj_method)
```

```text
LambertConformalConic2SP
{'central_meridian': 135, 'latitude_of_origin': -25, 'false_easting': 0, 'false_northing': 0, 'standard_parallel_1': -18, 'standard_parallel_2': -36}
Lambert_Conformal_Conic_2SP
```


### Loximuthal

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Loximuthal</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Loximuthal</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Loximuthal projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Loximuthal(central_meridian=135, latitude_of_origin=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Loximuthal', proj_method=method)

print(pcs.proj_method)
```

```text
Loximuthal
{'central_meridian': 135, 'latitude_of_origin': -25, 'false_easting': 0, 'false_northing': 0}
Loximuthal
```


### Mercator

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Mercator</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Mercator</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, scale_factor = <span style="color:#48566B">1</span>):</span></span>

<p>Mercator 1sp projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Mercator(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Mercator', proj_method=method)

print(pcs.proj_method)
```

```text
Mercator
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0, 'scale_factor': 1}
Mercator_1SP
```


### Mercator2SP

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Mercator2SP</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Mercator2SP</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Mercator 2SP projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Mercator2SP(central_meridian=135, standard_parallel_1=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Mercator2SP', proj_method=method)

print(pcs.proj_method)
```

```text
Mercator2SP
{'central_meridian': 135, 'standard_parallel_1': -25, 'false_easting': 0, 'false_northing': 0}
Mercator_2SP
```


### Mollweide

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Mollweide</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Mollweide</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Mollweide projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Mollweide(longitude_of_center=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Mollweide', proj_method=method)

print(pcs.proj_method)
```

```text
Mollweide
{'longitude_of_center': 135, 'false_easting': 0, 'false_northing': 0}
Mollweide
```


### NaturalEarth

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.NaturalEarth</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">NaturalEarth</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Natural earth projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.NaturalEarth(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_NaturalEarth', proj_method=method)

print(pcs.proj_method)
```

```text
NaturalEarth
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Natural_Earth
```


### NaturalEarthII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.NaturalEarthII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">NaturalEarthII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Natural earth II projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.NaturalEarthII(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_NaturalEarthII', proj_method=method)

print(pcs.proj_method)
```

```text
NaturalEarthII
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Natural_Earth_II
```


### Polyconic

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Polyconic</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Polyconic</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Polyconic projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Polyconic(central_meridian=135, latitude_of_origin=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Polyconic', proj_method=method)

print(pcs.proj_method)
```

```text
Polyconic
{'latitude_of_origin': -25, 'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Polyconic
```


### Robinson

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Robinson</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Robinson</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Robinson projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Robinson(longitude_of_center=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Robinson', proj_method=method)

print(pcs.proj_method)
```

```text
Robinson
{'longitude_of_center': 135, 'false_easting': 0, 'false_northing': 0}
Robinson
```


### Sinusoidal

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Sinusoidal</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Sinusoidal</span><span style="font-style: italic; color: black;font-size: 130%;">(longitude_of_center = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Sinusoidal projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Sinusoidal(longitude_of_center=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Sinusoidal', proj_method=method)

print(pcs.proj_method)
```

```text
Sinusoidal
{'longitude_of_center': 135, 'false_easting': 0, 'false_northing': 0}
Sinusoidal
```


### Times

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.Times</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Times</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Times projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.Times(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_Times', proj_method=method)

print(pcs.proj_method)
```

```text
Times
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
Times
```


### TransverseMercator

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.TransverseMercator</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">TransverseMercator</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, latitude_of_origin = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>, scale_factor = <span style="color:#48566B">1</span>):</span></span>

<p>Transverse Mercator projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.TransverseMercator(central_meridian=135, latitude_of_origin=0, scale_factor=0.9996)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_TransverseMercator', proj_method=method)

print(pcs.proj_method)
```

```text
TransverseMercator
{'latitude_of_origin': 0, 'central_meridian': 135, 'false_easting': 0, 'false_northing': 0, 'scale_factor': 0.9996}
Transverse_Mercator
```


### VanDerGrinten

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.VanDerGrinten</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">VanDerGrinten</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Van der Grinten projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.VanDerGrinten(central_meridian=135)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_VanDerGrinten', proj_method=method)

print(pcs.proj_method)
```

```text
VanDerGrinten
{'central_meridian': 135, 'false_easting': 0, 'false_northing': 0}
VanDerGrinten
```


### WinkelI

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.WinkelI</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WinkelI</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Winkel I projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.WinkelI(central_meridian=135, standard_parallel_1=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_WinkelI', proj_method=method)

print(pcs.proj_method)
```

```text
WinkelI
{'central_meridian': 135, 'standard_parallel_1': -25, 'false_easting': 0, 'false_northing': 0}
Winkel_I
```


### WinkelII

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.WinkelII</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WinkelII</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Winkel II projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.WinkelII(central_meridian=135, standard_parallel_1=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_WinkelII', proj_method=method)

print(pcs.proj_method)
```

```text
WinkelII
{'central_meridian': 135, 'standard_parallel_1': -25, 'false_easting': 0, 'false_northing': 0}
Winkel_II
```


### WinkelTripel

<p style="font-size: 120%;font-weight: bold;">gma.crs.ProjMethods.WinkelTripel</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">WinkelTripel</span><span style="font-style: italic; color: black;font-size: 130%;">(central_meridian = <span style="color:#48566B">0</span>, standard_parallel_1 = <span style="color:#48566B">60</span>, false_easting = <span style="color:#48566B">0</span>, false_northing = <span style="color:#48566B">0</span>):</span></span>

<p>Winkel Tripel projection method.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

method = crs.ProjMethods.WinkelTripel(central_meridian=135, standard_parallel_1=-25)

print(method.name)
print(method.pars)

# The method can be used to build a projected coordinate system
pcs = crs.ProjectedCoordinateSystem(name='Aus_WinkelTripel', proj_method=method)

print(pcs.proj_method)
```

```text
WinkelTripel
{'central_meridian': 135, 'standard_parallel_1': -25, 'false_easting': 0, 'false_northing': 0}
Winkel_Tripel
```
