---
title: corrcoef
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.math.evaluation.corrcoef</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">corrcoef</span><span style="font-style: italic; color: black;font-size: 120%;">(real, pred, method = <span style="color:#48566B">"pearson"</span>, axis = <span style="color:#48566B">0</span>):</span></span>

<p>Correlation coefficient and significance.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>real</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Measured data.</p>
<p style="margin-left: 2em;"><b>pred</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Simulation data.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'pearson'</span>. </p>
<p style="margin-left: 4em;">Supported methods include: 'pearson', 'kendall', 'spearman'.</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">The axis to use for calculations.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
r=\frac{\displaystyle\sum_{i=1}^{n}(O_i-\bar O)(P_i-\bar P)}
{\sqrt{\displaystyle\sum_{i=1}^{n}(O_i-\bar O)^2}\;
\sqrt{\displaystyle\sum_{i=1}^{n}(P_i-\bar P)^2}}
$$

$$
\rho=r\!\left(\operatorname{rank}(O),\,\operatorname{rank}(P)\right)
$$

$$
\tau_b=\frac{C-D}{\sqrt{(n_0-n_1)(n_0-n_2)}},
\qquad n_0=\frac{n(n-1)}{2}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>O<sub>i</sub></b>, <b>P<sub>i</sub></b>: measured and simulated values.</p>
<p style="margin-left: 2em;"><b>O&#772;</b>, <b>P&#772;</b>: their arithmetic means.</p>
<p style="margin-left: 2em;"><b>n</b>: number of paired samples.</p>
<p style="margin-left: 2em;">The default method is Pearson's r. For method="spearman":</p>

<p style="margin-left: 2em;">For method="kendall", Kendall's tau-b is returned:</p>

<p style="margin-left: 2em;"><b>C</b>, <b>D</b>: numbers of concordant and discordant pairs.</p>
<p style="margin-left: 2em;"><b>n<sub>1</sub></b>, <b>n<sub>2</sub></b>: numbers of tied pairs
in the two variables.</p>
<p style="margin-left: 2em;">The p-value is obtained from the selected SciPy test.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import evaluation

d = sample_data.get('monthly')
pr = d.data['pr']
pet = d.data['et0_fao']
cb = evaluation.corrcoef(pr, pet)
print('r %.3f  p %.2e' % (cb.value, cb.p))
```

```text
r 0.511  p 2.67e-25
```
