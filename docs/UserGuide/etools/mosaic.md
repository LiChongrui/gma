---
title: mosaic
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.etools.mosaic</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">mosaic</span><span style="font-style: italic; color: black;font-size: 120%;">(in_src, out_dst, **kwargs):</span></span>

<p>Combine multiple raster datasets into a new raster dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_src</b>: <code style="text-indent: 0em;">str||list</code>. </p>
<p style="margin-left: 4em;">The input raster path or path collection.</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The output raster file path.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to translate.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">DataSet</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import etools, sample_data

dem = sample_data.path('dem')
wbox = (584180, 4370940, 585980, 4374540)
ebox = (585980, 4370940, 587780, 4374540)
west = etools.translate(dem, 'west.tif', output_bounds = wbox)
east = etools.translate(dem, 'east.tif', output_bounds = ebox)
ds = etools.mosaic([west, east], 'mosaic.tif')
print(ds.shape)
```

```text
(1, 120, 120)
```
