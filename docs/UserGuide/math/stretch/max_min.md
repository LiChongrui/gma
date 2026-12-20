---
title: max_min
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.stretch.max_min</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">max_min</span><span style="font-style: italic; color: black;font-size: 120%;">(data, min_label = <span style="color:#48566B">None</span>, max_label = <span style="color:#48566B">None</span>, ignore_value = <span style="color:#48566B">None</span>, vmin = <span style="color:#48566B">None</span>, vmax = <span style="color:#48566B">None</span>):</span></span>

<p>Linear stretch between two endpoints.</p>
<p>The endpoints are the minimum and the maximum of the data, unless
vmin and vmax are given.</p>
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
<p style="margin-left: 2em;"><b>vmin </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Minimum value. Default(None) is the minimum value of the input data.</p>
<p style="margin-left: 2em;"><b>vmax </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Maximum value. Default(None) is the minimum value of the input data.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
y=\operatorname{clip}\!\left(
\frac{x-a}{b-a}(L_{\max}-L_{\min})+L_{\min},\;L_{\min},\;L_{\max}
\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>: input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>a</b>: lower input endpoint (vmin), default nanmin of valid data.</p>
<p style="margin-left: 2em;"><b>b</b>: upper input endpoint (vmax), default nanmax of valid data.</p>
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
out = stretch.max_min(pr)
print(out.round(2)[:6])
```

```text
[ 9.84  5.54 29.7   4.79 63.89 37.46]
```
