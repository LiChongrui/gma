---
title: MAE
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.evaluation.MAE</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">MAE</span><span style="font-style: italic; color: black;font-size: 120%;">(real, pred, axis = <span style="color:#48566B">0</span>):</span></span>

<p>Mean absolute error.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>real</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Measured data.</p>
<p style="margin-left: 2em;"><b>pred</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Simulation data.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The axis to use for calculations.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\mathrm{MAE}=\frac{1}{n}\sum_{i=1}^{n}\left|O_i-P_i\right|
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>O<sub>i</sub></b>: measured value (real).</p>
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: simulated value (pred).</p>
<p style="margin-left: 2em;"><b>n</b>: length of the data along axis, with missing pairs excluded.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import evaluation

d = sample_data.get('monthly')
real = d.data['pr']
# a simulated series running 10% low
pred = real * 0.9 + 2
mae = evaluation.MAE(real, pred)
print('MAE %.2f' % mae)
```

```text
MAE 1.17
```
