---
title: anusplin
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.interp.anusplin</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">anusplin</span><span style="font-style: italic; color: black;font-size: 120%;">(points, values, bounds = <span style="color:#48566B">None</span>, resolution = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">None</span>, cov_in = <span style="color:#48566B">None</span>, cov_out_ds = <span style="color:#48566B">None</span>, order = <span style="color:#48566B">2</span>, n_knots = <span style="color:#48566B">None</span>, rho = <span style="color:#48566B">None</span>, rho0 = <span style="color:#48566B">None</span>, coord_scale = <span style="color:#48566B">"auto"</span>, x_transform = <span style="color:#48566B">None</span>, z_transform = <span style="color:#48566B">None</span>, se = <span style="color:#48566B">False</span>):</span></span>

<p>Use ANUSPLIN thin plate spline method to interpolate points into a 2D array.</p>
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
<p style="margin-left: 2em;"><b>cov_in </b> = <code style="text-indent: 0em;">array</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Covariate at each input point, one row per point and one column per covariate. The fitted model is spline(lon, lat) + cov_in @ coefficient. It is never sampled automatically; without it the model has no covariate.</p>
<p style="margin-left: 2em;"><b>cov_out_ds </b> = <code style="text-indent: 0em;">Dataset||list</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Raster covariates used to sample the covariate at output points. All bands of all Datasets are taken in order, so the band count must equal the number of covariate columns. Required when cov_in is set.</p>
<p style="margin-left: 2em;"><b>order </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 2</span>. </p>
<p style="margin-left: 4em;">Thin plate spline order. The polynomial part contains all monomials with total degree below this order.</p>
<p style="margin-left: 2em;"><b>n_knots </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Number of spline knots. The default (None) reads anusplin.n_knots from the environment and falls back to 150; an input with fewer points uses all points.</p>
<p style="margin-left: 2em;"><b>rho </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Smoothing parameter in the original coordinate units of the model. The default (None) minimizes GCV to select rho automatically.</p>
<p style="margin-left: 2em;"><b>rho0 </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Starting rho for GCV, in the original coordinate units. The default (None) reads anusplin.rho0_2d in planar mode or anusplin.rho0_3d in spherical mode.</p>
<p style="margin-left: 2em;"><b>coord_scale </b> = <code style="text-indent: 0em;">float||str</code>. <span style="color:#48566B;"> Default 'auto'</span>. </p>
<p style="margin-left: 4em;">Characteristic length used to normalize the planar coordinates before fitting. It only improves the conditioning and does not change the surface. 'auto' takes the larger standard deviation of the input coordinates, a positive number fixes it, 1 fits in the original coordinates. Spherical mode ignores it.</p>
<p style="margin-left: 2em;"><b>x_transform </b> = <code style="text-indent: 0em;">int||tuple</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Transform of the spline variables, given as (code, params) and applied to the fitting and to the prediction points alike:</p>
<p style="margin-left: 6em;">0, 7, 8: keep the values; 1: x / p0; 2: x * p0; 3: p0 * log(x + p1); 4: sqrt(x); 5: p0 * exp(p1 * x); 6: p0 * asinh(x / p1).</p>
<p style="margin-left: 2em;"><b>z_transform </b> = <code style="text-indent: 0em;">int||tuple</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Dependent-variable transform and its restore, given as (code, msr): 0 keeps the values, 1 fits log(value) and restores exp(z), 2 fits sqrt(value - msr) and restores z ** 2 + msr.</p>
<p style="margin-left: 2em;"><b>se </b> = <code style="text-indent: 0em;">bool||str</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to compute the prediction standard error. False skips the variance solve and fills sigma with NaN, which is much faster on large grids; True (or 'observed') takes model plus data error variance, 'fitted' takes model variance only.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\min_{f}\ \sum_{i=1}^{n}\left(z_i-f(\mathbf x_i)\right)^{2}
+\rho\,J_{m}(f)
$$

$$
J_{2}(f)=\iint\left(f_{xx}^{2}+2f_{xy}^{2}+f_{yy}^{2}\right)dx\,dy
$$

$$
f(\mathbf x)=\sum_{j=1}^{k}\alpha_{j}\,\phi\left(\left\|\mathbf x-\mathbf t_{j}\right\|\right)
+\sum_{l=1}^{M}\beta_{l}\,p_{l}(\mathbf x),
\qquad
\phi(r)=r^{2}\log r
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: sample value; <b>f(x<sub>i</sub>)</b>: fitted surface.</p>
<p style="margin-left: 2em;"><b>J<sub>2</sub>(f)</b>: bending energy of the surface, penalized by the
smoothing parameter rho.</p>
<p style="margin-left: 2em;"><b>t<sub>j</sub></b>: the k spline knots; <b>p<sub>l</sub></b>: the M monomials
with total degree below order.</p>
<p style="margin-left: 2em;">A geographic CRS fits with the spherical thin plate kernel on the
unit sphere, a projected CRS with the planar kernel.</p>
<p style="margin-left: 2em;">The knot count, the GCV starting rho and the series truncation come
from env.Interp['anusplin.*'] when they are not given.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">Contains data (data), prediction standard error (sigma), fitted smoothing parameter (rho), effective degrees of freedom (edf), number of knots (n_knots) and affine transformation (geo_transform).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">[1] Hutchinson, M.F. ANUSPLIN Version 4.3 User Guide. Centre for Resource and Environmental Studies, Australian National University, 2000.</p>
<p style="text-indent: 2em;">[2] Wahba, G. Spline Models for Observational Data. SIAM, 1990.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.smc import interp

sites = sample_data.get('sites')
pts = list(zip(sites.data['x'], sites.data['y']))
pr = list(sites.data['pr'])
extent = (584000, 4371000, 588000, 4374600)
grid = interp.anusplin(pts, pr, bounds = extent,
                       resolution = 10,
                       crs = 'EPSG:32646', n_knots = 10)
print(grid.data.shape)
print(grid.data[180, 200:203].round(1))
```

```text
(360, 400)
[257.9 257.8 257.7]
```
