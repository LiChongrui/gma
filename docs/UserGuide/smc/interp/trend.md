---
title: trend
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.interp.trend</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">trend</span><span style="font-style: italic; color: black;font-size: 120%;">(points, values, bounds = <span style="color:#48566B">None</span>, resolution = <span style="color:#48566B">None</span>, order = <span style="color:#48566B">1</span>, crs = <span style="color:#48566B">None</span>, **kwargs):</span></span>

<p>Use Trend method (Global Polynomial Interpolation) to interpolate points into a 2D array.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>points</b>: <code style="text-indent: 0em;">list||tuple||array</code>. </p>
<p style="margin-left: 4em;">Interpolate point X (longitude), Y (latitude) coordinates. There must be at least 4 coordinate points.</p>
<p style="margin-left: 2em;"><b>values</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">The data value corresponding to the coordinate point, which is the same as the number of points.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>bounds </b> = <code style="text-indent: 0em;">tuple</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The four boundaries of the interpolation result are the minimum longitude (left), the minimum latitude (bottom), the maximum longitude (right), and the maximum latitude (top). The default (None) is to extract the range from the input coordinate points.</p>
<p style="margin-left: 2em;"><b>resolution </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The resolution of the interpolation result. The default (None) is 1/10 of the minimum bounds X and Y difference.</p>
<p style="margin-left: 2em;"><b>order </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Polynomial order.</p>
<p style="margin-left: 2em;"><b>crs </b> = <code style="text-indent: 0em;">str||int||CoordinateReferenceSystem</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate system. Can be EPSG, WKT, Proj4, and other types of coordinate characters or CoordinateReferenceSystem.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
z(x,y)=c_0+\sum_{d=1}^{p}\sum_{a=0}^{d}c_{a,d-a}\,x^{a}y^{\,d-a}
$$

$$
z(X,Y,Z)=c_0+\sum_{d=1}^{p}\sum_{a=0}^{d}\sum_{b=0}^{d-a}
c_{a,b,d-a-b}\,X^{a}Y^{b}Z^{\,d-a-b}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>, <b>y</b>: planar coordinates.</p>
<p style="margin-left: 2em;"><b>p</b>: polynomial order (order).</p>
<p style="margin-left: 2em;"><b>c<sub>0</sub></b>, <b>c<sub>a,d-a</sub></b>: polynomial
coefficients fitted by least squares.</p>
<p style="margin-left: 2em;">For a geographic CRS, three-dimensional Cartesian coordinates
are used:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">Contains data (data), affine transformation (geo_transform) and the estimated covariance (PCOV) of the polynomial coefficients.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">[1] K. Vugrin et al. Confidence region estimation techniques for nonlinear regression in groundwater flow: Three case studies. Water Resources Research, Vol. 43, W03423, doi:10.1029/2005WR004804.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.smc import interp

sites = sample_data.get('sites')
pts = list(zip(sites.data['x'], sites.data['y']))
pr = list(sites.data['pr'])
extent = (584000, 4371000, 588000, 4374600)
grid = interp.trend(pts, pr, bounds = extent,
                    resolution = 10, crs = 'EPSG:32646')
print(grid.data.shape)
print(grid.data[180, 200:203].round(1))
```

```text
(360, 400)
[260.8 260.8 260.8]
```
