---
title: aspect
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.etools.aspect</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">aspect</span><span style="font-style: italic; color: black;font-size: 120%;">(in_src, out_dst, compute_edges = <span style="color:#48566B">None</span>, band = <span style="color:#48566B">1</span>, trigonometric = <span style="color:#48566B">False</span>, zero_for_flat = <span style="color:#48566B">False</span>, algos = <span style="color:#48566B">"Horn"</span>, **kwargs):</span></span>

<p>Calculate aspect from any supported DEM raster file!</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_src</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The input raster file path.</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The output raster file path.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>compute_edges </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default True</span>. </p>
<p style="margin-left: 4em;">Whether to compute raster edge data and data near no data values.</p>
<p style="margin-left: 4em;">Setting values that are not True are treated as False.</p>
<p style="margin-left: 2em;"><b>band </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Number of the element calculation band. Start with 1.</p>
<p style="margin-left: 2em;"><b>trigonometric </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to use (triangular) angles instead of azimuths. Setting values that are not True are treated as False.</p>
<p style="margin-left: 4em;">Azimuth angle: take the true north direction as 0°, and the horizontal included angle between the clockwise direction and the target direction line.</p>
<p style="margin-left: 4em;">(Triangular) angle: 0° from due east. The horizontal angle between the counterclockwise direction and the target direction line.</p>
<p style="margin-left: 2em;"><b>zero_for_flat </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to assign 0 to areas with 0° aspect. The default (False) assignment is -9999.</p>
<p style="margin-left: 4em;">Setting values that are not True are treated as False.</p>
<p style="margin-left: 2em;"><b>algos </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Horn'</span>. </p>
<p style="margin-left: 4em;">Surface algorithm. May be 'Horn' or 'ZevenbergenThorne'.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to translate.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\frac{\partial z}{\partial x}=
\frac{(z_{ne}+2z_e+z_{se})-(z_{nw}+2z_w+z_{sw})}{8\Delta_x},
\qquad
\frac{\partial z}{\partial y}=
\frac{(z_{nw}+2z_n+z_{ne})-(z_{sw}+2z_s+z_{se})}{8\Delta_y}
$$

$$
\frac{\partial z}{\partial x}=\frac{z_e-z_w}{2\Delta_x},
\qquad
\frac{\partial z}{\partial y}=\frac{z_n-z_s}{2\Delta_y}
$$

$$
A_{\mathrm{az}}=
\left[\operatorname{atan2}\!\left(-\frac{\partial z}{\partial x},
-\frac{\partial z}{\partial y}\right)\frac{180}{\pi}\right]\bmod 360^\circ
$$

$$
A_{\mathrm{trig}}=
\left[\operatorname{atan2}\!\left(-\frac{\partial z}{\partial y},
-\frac{\partial z}{\partial x}\right)\frac{180}{\pi}\right]\bmod 360^\circ
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>z<sub>nw</sub></b> ... <b>z<sub>se</sub></b>: elevations of
the eight cells in the 3&times;3 neighborhood; z<sub>0</sub> is the center cell.</p>
<p style="margin-left: 2em;"><b>&Delta;<sub>x</sub></b>, <b>&Delta;<sub>y</sub></b>: horizontal
sample spacing in the east-west and north-south directions.</p>
<p style="margin-left: 2em;">These are the Horn gradients. The ZevenbergenThorne option uses:</p>

<p style="margin-left: 2em;">The aspect angle is:</p>

<p style="margin-left: 2em;"><b>A<sub>az</sub></b>: azimuth, 0&deg; = north, 90&deg; = east,
increasing clockwise.</p>
<p style="margin-left: 2em;">With trigonometric=True the trigonometric angle is returned:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">DataSet</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import etools, sample_data

dem = sample_data.path('dem')
ds = etools.aspect(dem, 'aspect.tif', zero_for_flat = True)
print(ds.shape, round(ds.statistics['Band1']['max'], 1))
```

```text
(1, 120, 120) 256.3
```
