---
title: sigmoid
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.correction.sigmoid</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">sigmoid</span><span style="font-style: italic; color: black;font-size: 120%;">(data, constant = <span style="color:#48566B">1</span>, ignore_value = <span style="color:#48566B">None</span>, inverse = <span style="color:#48566B">False</span>, cutoff = <span style="color:#48566B">0.5</span>):</span></span>

<p>S-shaped curve transform.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">The data to be corrected.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>constant </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The constant term of the correction factor.</p>
<p style="margin-left: 2em;"><b>ignore_value </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The value that is not involved in the calculation.</p>
<p style="margin-left: 2em;"><b>inverse </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to perform the inverse change.</p>
<p style="margin-left: 2em;"><b>cutoff </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default 0.5</span>. </p>
<p style="margin-left: 4em;">The intercept point of the S-curve. The default is the midpoint (0.5).</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\text{Out}=\frac{\Delta x}{1+\exp\!\left(c\left(t-\frac{x-x_{\min}}{\Delta x}\right)\right)}+x_{\min}
$$

$$
\text{Out}=\Delta x\left[1-\frac{1}{1+\exp\!\left(c\left(t-\frac{x-x_{\min}}{\Delta x}\right)\right)}\right]+x_{\min}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>: input value.</p>
<p style="margin-left: 2em;"><b>x<sub>min</sub></b>, <b>&Delta;x</b>: minimum and range of
the valid input values.</p>
<p style="margin-left: 2em;"><b>c</b>: slope factor inside the exponential (constant).</p>
<p style="margin-left: 2em;"><b>t</b>: cutoff of the S-curve in normalized space (default 0.5).</p>
<p style="margin-left: 2em;">When inverse is True, the complementary branch is used:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import correction

d = sample_data.get('monthly')
pr = d.data['pr']
out = correction.sigmoid(pr, constant = 5)
print(out.round(2)[:6])
```

```text
[11.05  8.89 27.05  8.56 66.51 35.92]
```
