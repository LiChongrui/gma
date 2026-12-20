---
title: percentage
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.stretch.percentage</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">percentage</span><span style="font-style: italic; color: black;font-size: 120%;">(data, min_label = <span style="color:#48566B">None</span>, max_label = <span style="color:#48566B">None</span>, ignore_value = <span style="color:#48566B">None</span>, min_per = <span style="color:#48566B">5</span>, max_per = <span style="color:#48566B">95</span>):</span></span>

<p>Clip to a percentage interval, then stretch it to a range.</p>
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
<p style="margin-left: 2em;"><b>min_per </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 5</span>. </p>
<p style="margin-left: 4em;">Specify the percentage of the low values to exclude from the stretch, which must be between 0 and 100.</p>
<p style="margin-left: 2em;"><b>max_per </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 5</span>. </p>
<p style="margin-left: 4em;">Specify the percentage of the high values to exclude from the stretch, which must be between 0 and 100.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
y=\operatorname{clip}\!\left(
\frac{x-q_{p_{\mathrm{lo}}}}{q_{p_{\mathrm{hi}}}-q_{p_{\mathrm{lo}}}}
(L_{\max}-L_{\min})+L_{\min},\;L_{\min},\;L_{\max}
\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>: input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>q<sub>p</sub></b>: p-th percentile of the valid input values.</p>
<p style="margin-left: 2em;"><b>p<sub>lo</sub></b>: lower percentile (min_per, default 5).</p>
<p style="margin-left: 2em;"><b>p<sub>hi</sub></b>: upper percentile (max_per, default 95).</p>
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
out = stretch.percentage(pr, min_per = 2, max_per = 98)
print(out.round(2)[:6])
```

```text
[12.42  6.2  41.1   5.11 87.96 52.31]
```
