---
title: hist_equalize
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.stretch.hist_equalize</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">hist_equalize</span><span style="font-style: italic; color: black;font-size: 120%;">(data, min_label = <span style="color:#48566B">None</span>, max_label = <span style="color:#48566B">None</span>, ignore_value = <span style="color:#48566B">None</span>, bins = <span style="color:#48566B">256</span>):</span></span>

<p>Non-linear contrast stretch over the bit depth range.</p>
<p>The output values are spread by their histogram.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">The data to be stretched.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>min_label </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Minimum value after stretching. Default(None) is the minimum value of the input data.</p>
<p style="margin-left: 2em;"><b>max_label </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Maximum value after stretching. Default(None) is the maximum value of the input data.</p>
<p style="margin-left: 2em;"><b>ignore_value </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The value that is not involved in the calculation.</p>
<p style="margin-left: 2em;"><b>bins </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 256</span>. </p>
<p style="margin-left: 4em;">Number of histogram bins.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
y=C(x)\,(L_{\max}-L_{\min})+L_{\min},
\qquad
C_k=\frac{\displaystyle\sum_{j=0}^{k}H_j}{\displaystyle\sum_{j=0}^{B-1}H_j}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>: valid input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>H<sub>j</sub></b>: histogram count in bin j.</p>
<p style="margin-left: 2em;"><b>B</b>: number of bins (bins).</p>
<p style="margin-left: 2em;"><b>C<sub>k</sub></b>: normalized cumulative histogram.</p>
<p style="margin-left: 2em;"><b>C(x)</b>: piecewise-linear interpolation of the cumulative
histogram at the bin centers.</p>
<p style="margin-left: 2em;"><b>L<sub>min</sub></b>, <b>L<sub>max</sub></b>: output endpoints
(min_label, max_label).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import stretch

d = sample_data.get('monthly')
pr = d.data['pr']
out = stretch.hist_equalize(pr)
print(out.round(2)[:6])
```

```text
[19.69  9.25 65.47  7.09 86.5  75.64]
```
