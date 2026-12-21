---
title: tri
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.etools.tri</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">tri</span><span style="font-style: italic; color: black;font-size: 120%;">(in_src, out_dst, compute_edges = <span style="color:#48566B">None</span>, band = <span style="color:#48566B">1</span>, **kwargs):</span></span>

<p>Calculate Terrain Ruggedness Index from any supported DEM raster file!</p>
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
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to translate.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{TRI}=\sqrt{\sum_{i\in\mathcal{N}}(z_i-z_0)^2},
\qquad
\mathcal{N}=\{nw,n,ne,w,e,sw,s,se\}
$$

$$
\mathrm{TRI}_{W}=\frac{1}{8}\sum_{i\in\mathcal{N}}|z_i-z_0|
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>z<sub>0</sub></b>: elevation of the center cell.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: elevation of each surrounding cell in the
3&times;3 window.</p>
<p style="margin-left: 2em;">This is the Riley form used by the underlying DEM processing
routine. The Wilson form is:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">DataSet</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import etools, sample_data

dem = sample_data.path('dem')
ds = etools.tri(dem, 'tri.tif')
print(ds.shape, round(ds.statistics['Band1']['max'], 1))
```

```text
(1, 120, 120) 5.9
```
