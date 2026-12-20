---
title: savitzky_golay
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.smooth.savitzky_golay</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">savitzky_golay</span><span style="font-style: italic; color: black;font-size: 120%;">(data, window_size = <span style="color:#48566B">5</span>, times = <span style="color:#48566B">1</span>, edge_mode = <span style="color:#48566B">"interp"</span>, polyorder = <span style="color:#48566B">2</span>, delta = <span style="color:#48566B">1</span>, axis = <span style="color:#48566B">0</span>):</span></span>

<p>Smoothing by the Savitzky-Golay filter.</p>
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
<p style="margin-left: 2em;"><b>polyorder </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 2</span>. </p>
<p style="margin-left: 4em;">Smoothing polynomial order.</p>
<p style="margin-left: 2em;"><b>delta </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The sample spacing at which the filter will be applied.</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The axis to use for data smoothing.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\hat x_i=\sum_{k=-m_-}^{m_+}c_k\,x_{i+k},
\qquad
\mathbf{c}=(\mathbf{V}^{\top}\mathbf{V})^{-1}\mathbf{V}^{\top}\mathbf{e}_0,
\qquad
V_{k,j}=(k\delta)^j,\quad j=0,\ldots,p
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x<sub>i+k</sub></b>: input samples in the window.</p>
<p style="margin-left: 2em;"><b>m</b>: window length; m&#8339; = floor((m-1)/2),
m&#8338; = m-1-m&#8339;.</p>
<p style="margin-left: 2em;"><b>p</b>: polynomial degree (polyorder).</p>
<p style="margin-left: 2em;"><b>&delta;</b>: sample spacing (delta).</p>
<p style="margin-left: 2em;"><b>V</b>: least-squares design matrix; <b>e<sub>0</sub></b>: unit vector
selecting the fitted value at the window center; <b>c</b>: filter coefficients.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import smooth

d = sample_data.get('monthly')
pr = d.data['pr']
sm = smooth.savitzky_golay(pr, window_size = 9)
print(sm.round(2)[:6])
```

```text
[ 3.92 15.05 23.56 29.43 32.67 33.18]
```
