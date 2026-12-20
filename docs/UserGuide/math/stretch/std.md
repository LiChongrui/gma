---
title: std
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.stretch.std</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">std</span><span style="font-style: italic; color: black;font-size: 120%;">(data, min_label = <span style="color:#48566B">None</span>, max_label = <span style="color:#48566B">None</span>, ignore_value = <span style="color:#48566B">None</span>, num_of_std = <span style="color:#48566B">2</span>):</span></span>

<p>Standard deviation stretch.</p>
<p>The stretch emphasizes how far values sit from the mean, which
suits normally distributed data.</p>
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
<p style="margin-left: 2em;"><b>num_of_std </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2</span>. </p>
<p style="margin-left: 4em;">Number of standard deviation.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
y=\operatorname{clip}\!\left(
\frac{x-(\mu-k\sigma)}{2k\sigma}(L_{\max}-L_{\min})+L_{\min},\;
L_{\min},\;L_{\max}
\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>: input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>&mu;</b>: mean of the valid input values.</p>
<p style="margin-left: 2em;"><b>&sigma;</b>: population standard deviation of the valid input values
(ddof = 0).</p>
<p style="margin-left: 2em;"><b>k</b>: number of standard deviations defining the endpoints
(num_of_std, default 2).</p>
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
out = stretch.std(pr, num_of_std = 1.5)
print(out.round(2)[:6])
```

```text
[21.37 13.15 59.26 11.72 87.96 74.07]
```
