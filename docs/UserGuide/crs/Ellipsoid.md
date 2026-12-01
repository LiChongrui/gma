---
title: Ellipsoid
date: 2026-11-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.Ellipsoid</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Ellipsoid</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"GMA Ellipsoid"</span>, semi_major = <span style="color:#48566B">6378137.0</span>, inv_flattening = <span style="color:#48566B">298.2572236</span>):</span></span>

<p>Define an ellipsoid</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'GMA Ellipsoid'</span>. </p>
<p style="margin-left: 4em;">Name of the new ellipsoid.</p>
<p style="margin-left: 2em;"><b>semi_major</b> = <code style="text-indent: 0em;">float or None</code>. <span style="color:#48566B;"> Default 6378137.0</span>. </p>
<p style="margin-left: 4em;">The semi-major axis of the ellipsoid.</p>
<p style="margin-left: 2em;"><b>inv_flattening</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 298.2572236</span>. </p>
<p style="margin-left: 4em;">The inverse flattening of the ellipsoid.</p>

## Example

```python
from gma import crs

ellipsoid = crs.Ellipsoid()

print(ellipsoid.ellipsoid_name)
print(ellipsoid.semi_major, ellipsoid.inv_flattening)
```

```text
GMA Ellipsoid
6378137.0 298.2572236
```



## Property

### ellipsoid_name

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.Ellipsoid().ellipsoid_name)
print(crs.Ellipsoid('GRS80').ellipsoid_name)
```

```text
GMA Ellipsoid
GRS80
```


### semi_major

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.Ellipsoid().semi_major)
print(crs.Ellipsoid('GRS80', 6378137.0).semi_major)
```

```text
6378137.0
6378137.0
```


### inv_flattening

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import crs

print(crs.Ellipsoid().inv_flattening)
print(crs.Ellipsoid('Custom', 6378137.0, 298.257222101).inv_flattening)
```

```text
298.2572236
298.257222101
```
