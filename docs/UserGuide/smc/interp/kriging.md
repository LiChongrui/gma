---
title: kriging
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.interp.kriging</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">kriging</span><span style="font-style: italic; color: black;font-size: 120%;">(points, values, bounds = <span style="color:#48566B">None</span>, resolution = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">None</span>, n_neighbors = <span style="color:#48566B">12</span>, variogram_model = <span style="color:#48566B">"Linear"</span>, variogram_parameters = <span style="color:#48566B">None</span>, method = <span style="color:#48566B">"Ordinary"</span>, var_max_points = <span style="color:#48566B">None</span>, **kwargs):</span></span>

<p>Use Ordinary Kriging or Universal Kriging method to interpolate points into a 2D array.</p>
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
<p style="margin-left: 2em;"><b>n_neighbors </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 12</span>. </p>
<p style="margin-left: 4em;">Specifies the number of nearest input sample points to use to perform interpolation.</p>
<p style="margin-left: 2em;"><b>crs </b> = <code style="text-indent: 0em;">str||int||CoordinateReferenceSystem</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate system. Can be EPSG, WKT, Proj4, and other types of coordinate characters or CoordinateReferenceSystem.</p>
<p style="margin-left: 2em;"><b>variogram_model </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Linear'</span>. </p>
<p style="margin-left: 4em;">Semivariogram model.</p>
<p style="margin-left: 2em;"><b>variogram_parameters </b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Semivariate model parameters. By default, the least squares method is used to automatically calculate the variogram model parameters (None).</p>
<p style="margin-left: 4em;">Supported models and configurable parameters include:</p>
<p style="margin-left: 6em;">'Linear': 'Slope', 'Nugget' 'power': 'Scale', 'Exponent', 'Nugget' 'Gaussian': 'PSill', 'Range', 'Nugget' 'Spherical': 'PSill', 'Range', 'Nugget' 'Exponential': 'PSill', 'Range', 'Nugget' 'HoleEffect': 'PSill', 'Range', 'Nugget'</p>
<p style="margin-left: 2em;"><b>method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Ordinary'</span>. </p>
<p style="margin-left: 4em;">Kriging method. Include 'Ordinary' or 'Universal'.</p>
<p style="margin-left: 2em;"><b>var_max_points </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Upper limit of sample points used to fit the experimental variogram, subsampled with a fixed seed. The default (None) uses all points.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Other parameters(Effective when variogram_parameters = None):</p>
<p style="margin-left: 2em;"><b>n_lags </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 6</span>. </p>
<p style="margin-left: 4em;">The mean number of bins for the semivariogram.</p>
<p style="margin-left: 2em;"><b>weight </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Specifies whether the semivariance for smaller lags should be weighted.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\hat\gamma(h)=\frac{1}{2\,|N(h)|}
\sum_{(i,j)\in N(h)}(z_i-z_j)^2
$$

$$
\begin{aligned}
\gamma_{\mathrm{Linear}}(h)&=s h+n\\
\gamma_{\mathrm{Power}}(h)&=s h^{e}+n\\
\gamma_{\mathrm{Gaussian}}(h)&=p\left[1-\exp\!\left(-\frac{h^{2}}{(4r/7)^{2}}\right)\right]+n\\
\gamma_{\mathrm{Exponential}}(h)&=p\left[1-\exp\!\left(-\frac{h}{r/3}\right)\right]+n\\
\gamma_{\mathrm{Spherical}}(h)&=
\begin{cases}
p\left(\dfrac{3h}{2r}-\dfrac{h^{3}}{2r^{3}}\right)+n,&h\le r\\[3pt]
p+n,&h>r
\end{cases}\\
\gamma_{\mathrm{HoleEffect}}(h)&=p\left[1-\left(1-\frac{h}{r/3}\right)\exp\!\left(-\frac{h}{r/3}\right)\right]+n
\end{aligned}
$$

$$
\mathbf A=
\begin{bmatrix}
-\gamma(h_{ij})&1\\
\mathbf 1^{\top}&0
\end{bmatrix},
\qquad
\mathbf b_0=
\begin{bmatrix}
-\gamma(h_{i0})\\
1
\end{bmatrix},
\qquad
\mathbf x=\mathbf A^{-1}\mathbf b_0
$$

$$
\hat z(s_0)=\sum_{i=1}^{k}x_i z_i,
\qquad
\sigma^{2}(s_0)=-\mathbf x^{\top}\mathbf b_0
$$

$$
\mathbf u=\mathbf b\,\mathbf A^{-1},
\qquad
w_i=\frac{u_i}{\displaystyle\sum_{j\in\mathcal N}u_j},
\qquad
\hat z(s_0)=\sum_{i\in\mathcal N}w_i z_i
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>h</b>: separation distance.</p>
<p style="margin-left: 2em;"><b>N(h)</b>: set of sample pairs in the lag bin h.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: sample value.</p>
<p style="margin-left: 2em;">The experimental semivariance is fitted with one of the
configured semivariogram models, then used in the kriging system.</p>

<p style="margin-left: 2em;"><b>s</b>: slope (Slope); <b>e</b>: exponent (Exponent).</p>
<p style="margin-left: 2em;"><b>p</b>: partial sill (PSill); <b>r</b>: range (Range);
<b>n</b>: nugget (Nugget).</p>
<p style="margin-left: 2em;">For ordinary kriging, the constrained system is:</p>

<p style="margin-left: 2em;"><b>h<sub>ij</sub></b>: distance between samples i and j;
<b>h<sub>i0</sub></b>: distance from sample i to the prediction location.</p>
<p style="margin-left: 2em;"><b>x</b>: solution vector. The estimate and variance are:</p>

<p style="margin-left: 2em;">For universal kriging, the normalized nearest-neighbor weights
are used:</p>

<p style="margin-left: 2em;"><b>N</b>: set of the k nearest samples (n_neighbors).</p>
<p style="margin-left: 2em;"><b>w<sub>i</sub></b>: normalized weight;
<b>&sigma;<sup>2</sup></b>: kriging variance returned as sigma_sq.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">Contains data (data),  variance at specified grid points or at the specified set of points (sigma_sq) and affine transformation (geo_transform).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">[1] P.K. Kitanidis, Introduction to Geostatistcs: Applications in Hydrogeology, Cambridge University Press, 1997(p272).</p>
<p style="text-indent: 2em;">[2] N. Cressie, Statistics for spatial data, Wiley Series in Probability and Statistics, 1993(p137).</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.smc import interp

sites = sample_data.get('sites')
pts = list(zip(sites.data['x'], sites.data['y']))
pr = list(sites.data['pr'])
extent = (584000, 4371000, 588000, 4374600)
grid = interp.kriging(pts, pr, bounds = extent,
                      resolution = 10, crs = 'EPSG:32646',
                      variogram_model = 'Spherical')
print(grid.data.shape)
print(grid.data[180, 200:203].round(1))
```

```text
(360, 400)
[257.7 257.7 257.6]
```
