---
title: natural_neighbor
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.interp.natural_neighbor</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">natural_neighbor</span><span style="font-style: italic; color: black;font-size: 120%;">(points, values, bounds = <span style="color:#48566B">None</span>, resolution = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">None</span>):</span></span>

<p>Use Natural Neighbor method to interpolate points into a 2D array.</p>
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
<p style="margin-left: 2em;"><b>crs </b> = <code style="text-indent: 0em;">str||int||CoordinateReferenceSystem</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate system. Can be EPSG, WKT, Proj4, and other types of coordinate characters or CoordinateReferenceSystem.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\hat z(s_0)=\frac{\displaystyle\sum_{i=1}^{n}A_i z_i}
{\displaystyle\sum_{i=1}^{n}A_i},
\qquad
A_i=\operatorname{area}\!\left(V(s_0)\cap V_i\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>V<sub>i</sub></b>: Voronoi cell of input sample i.</p>
<p style="margin-left: 2em;"><b>V(s<sub>0</sub>)</b>: cell formed around the inserted prediction
point by the new Voronoi vertices.</p>
<p style="margin-left: 2em;"><b>A<sub>i</sub></b>: area of the intersection of V(s<sub>0</sub>)
and V<sub>i</sub>.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: sample value;
<b>z&#770;(s<sub>0</sub>)</b>: interpolated value.</p>
<p style="margin-left: 2em;">Grid points outside the convex hull of the input points, and points on
degenerate triangles, are set to NaN.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">Contains data (data) and affine transformation (geo_transform).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">[1] Sibson, R. (1981). A brief description of natural neighbor interpolation (Chapter 2). In V. Barnett (ed.). Interpolating Multivariate Data. Chichester: John Wiley. pp. 21-36.</p>
<p style="text-indent: 2em;">[2] V.V. Belikov; V.D. Ivanov; V.K. Kontorovich; S.A. Korytnik; A.Y. Semenov (1997). The non-Sibsonian interpolation: A new method of interpolation of the values of a function on an arbitrary set of points. Computational mathematics and mathematical physics. 37 (1): 9-15.</p>
<p style="text-indent: 2em;">[3] N.H. Christ; R. Friedberg, R.; T.D. Lee (1982). weights of links and plaquettes in a random lattice. Nuclear Physics B. 210 (3): 337-346.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.smc import interp

sites = sample_data.get('sites')
pts = list(zip(sites.data['x'], sites.data['y']))
pr = list(sites.data['pr'])
grid = interp.natural_neighbor(pts, pr, resolution = 10,
                               crs = 'EPSG:32646')
print(grid.data.shape)
print(grid.data[150, 160:163].round(1))
```

```text
(312, 337)
[254.7 254.9 255. ]
```
