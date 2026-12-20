---
title: gamma
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.correction.gamma</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">gamma</span><span style="font-style: italic; color: black;font-size: 120%;">(data, constant = <span style="color:#48566B">1</span>, ignore_value = <span style="color:#48566B">None</span>, gamma_v = <span style="color:#48566B">1</span>):</span></span>

<p>Gamma transform.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">The data to be corrected.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>constant </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">The constant term of the correction factor.</p>
<p style="margin-left: 2em;"><b>ignore_value </b> = <code style="text-indent: 0em;">float||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The value that is not involved in the calculation.</p>
<p style="margin-left: 2em;"><b>gamma_v </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Gamma value.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Note:</p>
<p style="margin-left: 2em;"><b>If the input data type is uint8, the data will be transformed between 0 ~ 255.</b></p>
<p style="margin-left: 2em;"><b>Otherwise, it will transform between the maximum and vminimum values of the input array.</b></p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\text{Out}=c\left(\frac{x-x_{\min}}{\Delta x}\right)^{\gamma}\Delta x+x_{\min},
\qquad \Delta x=x_{\max}-x_{\min}
$$

$$
\text{Out}_{\mathrm{uint8}}=\min\!\left(255,\;255\,c\left(\frac{x}{255}\right)^{\gamma}\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>: input value.</p>
<p style="margin-left: 2em;"><b>x<sub>min</sub></b>, <b>x<sub>max</sub></b>: minimum and
maximum of the valid input values.</p>
<p style="margin-left: 2em;"><b>&Delta;x</b>: value range of the valid input data.</p>
<p style="margin-left: 2em;"><b>c</b>: correction factor (constant).</p>
<p style="margin-left: 2em;"><b>&gamma;</b>: gamma exponent (gamma_v).</p>
<p style="margin-left: 2em;">For uint8 input the lookup-table form is used:</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import correction

d = sample_data.get('monthly')
pr = d.data['pr']
out = correction.gamma(pr, gamma_v = 0.5)
print(out.round(2)[:6])
```

```text
[29.43 22.07 51.11 20.52 74.96 57.4 ]
```
