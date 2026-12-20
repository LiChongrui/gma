---
title: TVDI
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.rsvi.TVDI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">TVDI</span><span style="font-style: italic; color: black;font-size: 120%;">(vi, lst, vi_range = <span style="color:#48566B">[0.2, 0.8]</span>, lst_range = <span style="color:#48566B">[200, 350]</span>, delta = <span style="color:#48566B">0.01</span>, vi_nodata = <span style="color:#48566B">None</span>, lst_nodata = <span style="color:#48566B">None</span>, out_nodata = <span style="color:#48566B">-1.0</span>):</span></span>

<p>Calculate the Temperature Vegetation Drought Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>vi</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Vegetation index data.</p>
<p style="margin-left: 2em;"><b>lst</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Land surface temperature (K).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>vi_range </b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default [0.2, 0.8]</span>. </p>
<p style="margin-left: 4em;">Valid value range of vegetation index participating in wet and dry edge fitting.</p>
<p style="margin-left: 2em;"><b>lst_range </b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default [200, 350]</span>. </p>
<p style="margin-left: 4em;">Valid value range of land surface temperature participating in wet and dry edge fitting.</p>
<p style="margin-left: 2em;"><b>delta </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.01</span>. </p>
<p style="margin-left: 4em;">The sample spacing for vegetation index sampling during wet and dry edge fitting.</p>
<p style="margin-left: 2em;"><b>vi_nodata </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Invalid value in vegetation index data.</p>
<p style="margin-left: 2em;"><b>lst_nodata </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Invalid value in land surface temperature data.</p>
<p style="margin-left: 2em;"><b>out_nodata </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default -1.0</span>. </p>
<p style="margin-left: 4em;">Invalid values in TVDI results. The value of the corresponding position of vi_nodata and lst_nodata will also be changed to out_nodata.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
L_w(v)=a_w v+b_w,\qquad L_d(v)=a_d v+b_d
$$

$$
\mathrm{TVDI}(v,T)=\frac{T-L_w(v)}{L_d(v)-L_w(v)}
=\frac{T-(a_w v+b_w)}{(a_d v+b_d)-(a_w v+b_w)}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>v</b>: vegetation index value at a pixel.</p>
<p style="margin-left: 2em;"><b>T</b>: land surface temperature at the same pixel.</p>
<p style="margin-left: 2em;"><b>a<sub>w</sub></b>, <b>b<sub>w</sub></b>: slope and intercept
of the fitted wet-edge line.</p>
<p style="margin-left: 2em;"><b>a<sub>d</sub></b>, <b>b<sub>d</sub></b>: slope and intercept
of the fitted dry-edge line.</p>
<p style="margin-left: 2em;">The wet and dry edges are fitted with a first-degree polynomial
in each vegetation-index bin, and the index is read between the two edges.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;">TVDI: TVDI results.</p>
<p style="margin-left: 4em;">x_vi: VI involved in fitting.</p>
<p style="margin-left: 4em;">wet_lst: Wet edge LST involved in fitting.</p>
<p style="margin-left: 4em;">dry_lst: Dry edge LST involved in fitting.</p>
<p style="margin-left: 4em;">wet_a: Wet side equation coefficients.</p>
<p style="margin-left: 4em;">wet_b: Wet side equation constants.</p>
<p style="margin-left: 4em;">dry_a: Dry side equation coefficients.</p>
<p style="margin-left: 4em;">dry_b: Dry side equation constants</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.rsvi import index

vi = [0.2 + 0.06 * i for i in range(9) for j in range(9)]
lst = [296 + 0.8 * i + 2.0 * j for i in range(9) for j in range(9)]
t = index.TVDI(vi, lst)
print(t.TVDI.round(2)[:9])
```

```text
[0.01 0.13 0.26 0.38 0.51 0.63 0.76 0.88 1.01]
```
