---
title: Ellipsoid
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.crs.Ellipsoid</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Ellipsoid</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">"GMA Ellipsoid"</span>, semi_major = <span style="color:#48566B">6378137.0</span>, inv_flattening = <span style="color:#48566B">298.2572236</span>):</span></span>

<p>An ellipsoid of a semi-major axis and an inverse flattening.</p>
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

|Property|Type|Description|
| --- | --- | --- |
| `ellipsoid_name` | str | Name of the ellipsoid |
| `semi_major` | float | Semi-major axis in metre |
| `inv_flattening` | float | Inverse flattening |

```python
from gma import crs

el = crs.Ellipsoid('WGS 84', 6378137.0, 298.257223563)

print(el.ellipsoid_name)
print(el.semi_major, el.inv_flattening)
```

```text
WGS 84
6378137.0 298.257223563
```
