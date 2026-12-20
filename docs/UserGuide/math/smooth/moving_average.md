---
title: moving_average
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.smooth.moving_average</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">moving_average</span><span style="font-style: italic; color: black;font-size: 120%;">(data, window_size = <span style="color:#48566B">5</span>, times = <span style="color:#48566B">1</span>, edge_mode = <span style="color:#48566B">"interp"</span>, axis = <span style="color:#48566B">0</span>):</span></span>

<p>Smoothing by moving average.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data that needs smoothing.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>window_size </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 5</span>. </p>
<p style="margin-left: 4em;">Smoothing window size. Must be a positive odd number.</p>
<p style="margin-left: 2em;"><b>times </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Smoothing times.</p>
<p style="margin-left: 2em;"><b>edge_mode </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'interp'</span>. </p>
<p style="margin-left: 4em;">Edge data processing methods. Supported methods include:</p>
<p style="margin-left: 4em;">'nearest', 'mirror', 'interp', 'wrap'.</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The axis to use for data smoothing.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\hat x_i=\frac{1}{m}\sum_{k=-(m-1)/2}^{(m-1)/2}x_{i+k}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x<sub>i+k</sub></b>: input samples in the window centered at i.</p>
<p style="margin-left: 2em;"><b>m</b>: window length (window_size).</p>
<p style="margin-left: 2em;"><b>x&#770;<sub>i</sub></b>: smoothed value at position i.</p>
<p style="margin-left: 2em;">The function uses a first-order Savitzky-Golay filter, whose
interior coefficients reduce to 1/m for a symmetric odd window. The filter is applied
times passes along axis.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import smooth

d = sample_data.get('monthly')
pr = d.data['pr']
ma = smooth.moving_average(pr, window_size = 9)
print(ma.round(2)[:6])
```

```text
[16.2  18.12 20.05 21.98 23.9  26.05]
```
