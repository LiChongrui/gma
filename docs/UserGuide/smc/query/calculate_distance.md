---
title: calculate_distance
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.query.calculate_distance</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">calculate_distance</span><span style="font-style: italic; color: black;font-size: 120%;">(points, in_crs = <span style="color:#48566B">"WGS84"</span>, unit = <span style="color:#48566B">"meter"</span>):</span></span>

<p>Calculate the distance between two or more input points.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>points</b>: <code style="text-indent: 0em;">list||tuple||array</code>. </p>
<p style="margin-left: 4em;">The X (longitude), Y (latitude) coordinates of two points (or multiple points) for which distances need to be calculated.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>in_crs </b> = <code style="text-indent: 0em;">str||int||CoordinateReferenceSystem</code>. <span style="color:#48566B;"> Default 'WGS84'</span>. </p>
<p style="margin-left: 4em;">Coordinate system. Can be EPSG, WKT, Proj4, and other types of coordinate characters or CoordinateReferenceSystem class.</p>
<p style="margin-left: 2em;"><b>unit </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'meter'</span>. </p>
<p style="margin-left: 4em;">The unit in which to calculate the distance result.</p>
<p style="margin-left: 4em;">Other supported units: 'decimeter', 'centimeter', 'millimeter', 'micron', 'picometer', 'fermi', 'kilometer', 'inch', 'foot', 'yard', 'mile', 'mil', 'point', 'survey foot', 'survey mile', 'nautical mile', 'angstrom', 'astronomical unit', 'light year', 'parsec'.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
D_{\mathrm{proj}}=\sum_{i=1}^{n-1}
\sqrt{\left(x_{i+1}-x_i\right)^2+\left(y_{i+1}-y_i\right)^2}
$$

$$
D_{\mathrm{geo}}=\sum_{i=1}^{n-1}2r\arcsin\sqrt{
\sin^{2}\frac{\varphi_{i+1}-\varphi_i}{2}
+\cos\varphi_i\cos\varphi_{i+1}
\sin^{2}\frac{\lambda_{i+1}-\lambda_i}{2}}
$$

$$
D_{\mathrm{out}}=\frac{D}{u_L}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x<sub>i</sub></b>, <b>y<sub>i</sub></b>: projected coordinates
of point i.</p>
<p style="margin-left: 2em;"><b>n</b>: number of input points; consecutive points form a
polyline.</p>
<p style="margin-left: 2em;">For a geographic CRS the great-circle distance is used:</p>

<p style="margin-left: 2em;"><b>&lambda;<sub>i</sub></b>, <b>&phi;<sub>i</sub></b>: longitude
and latitude in radians.</p>
<p style="margin-left: 2em;"><b>r</b>: mean radius derived from the CRS semi-major and
semi-minor axes.</p>
<p style="margin-left: 2em;">The result is converted to the requested unit by dividing by
the meters per unit:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.smc import query

pts = [(93.98, 39.49), (94.01, 39.49)]
dist = query.calculate_distance(pts)
print(round(dist, 1), 'm')
```

```text
2573.0 m
```
