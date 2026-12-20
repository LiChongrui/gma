---
title: zonal_statistics
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.extraction.zonal_statistics</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">zonal_statistics</span><span style="font-style: italic; color: black;font-size: 120%;">(in_ly, in_ds, agg_fun = <span style="color:#48566B">np.sum</span>):</span></span>

<p>Statistics by region according to Features.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_ly</b>: <code style="text-indent: 0em;">Layer</code>. </p>
<p style="margin-left: 4em;">A gma vector layer.</p>
<p style="margin-left: 2em;"><b>in_ds</b>: <code style="text-indent: 0em;">Dataset</code>. </p>
<p style="margin-left: 4em;">A gma raster dataset.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>agg_fun </b> = <code style="text-indent: 0em;">def</code>. <span style="color:#48566B;"> Default np.sum</span>. </p>
<p style="margin-left: 4em;">Calculate functions. For Example:</p>

```python
def func(in_ar):
    return in_ar.mean()
agg_fun = func
```

<p style="margin-left: 4em;">in_ar: Input NumPy arrays with region shape and a masked use in_ds nodata.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
S_j=f\!\left(A_j\right)
$$

$$
S_j^{(\mathrm{default})}=\sum_{p\in A_j}v_p
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>A<sub>j</sub></b>: masked array of raster pixels clipped to
feature j, with input nodata masked out.</p>
<p style="margin-left: 2em;"><b>f</b>: aggregation callable (agg_fun).</p>
<p style="margin-left: 2em;"><b>S<sub>j</sub></b>: statistic for feature j.</p>
<p style="margin-left: 2em;">The default aggregation is the sum of the valid pixel values:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">DataFrame</code>. </p>
<p style="margin-left: 4em;">One row per feature, indexed by the feature id, with a single column statistics.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data
from gma.smc import extraction

counties = gio.open_vector(sample_data.path('counties'))
lst = gio.open_raster(sample_data.path('lst'))

def mean(ar):
    return ar.mean()

tb = extraction.zonal_statistics(counties, lst, agg_fun = mean)
print(tb['statistics'].round(1).to_numpy())
```

```text
[302.2 300.2 298.9 299.2 297.2 295.9]
```
