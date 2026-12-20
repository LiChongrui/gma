---
title: VirtualRasterDataset
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.VirtualRasterDataset</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">VirtualRasterDataset</span><span style="font-style: italic; color: black;font-size: 130%;">(gma_dses, **kwargs):</span></span>

<p>A raster Dataset built from several rasters, all of them kept in memory as one mosaic.</p>
<p>Every property and method is inherited from Dataset, see the <a href="/docs/UserGuide/gio/Dataset.html">Dataset page</a>.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>gma_dses</b>: <code style="text-indent: 0em;">str, Dataset or list</code>. </p>
<p style="margin-left: 4em;">Raster files or Dataset objects to combine.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Options of the mosaic, such as the output resolution.</p>

## Example

```python
from gma import gio, sample_data

ds = gio.open_raster(sample_data.path('lst'))
vrd = gio.VirtualRasterDataset(ds)

print(type(vrd).__name__, vrd.shape, vrd.dtype)
print('same data:', vrd.to_numpy().shape == ds.to_numpy().shape)
```

```text
VirtualRasterDataset (1, 120, 120) Float32
same data: True
```
