---
title: LinearTrend
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.LinearTrend</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">LinearTrend</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>):</span></span>

<p>Ordinary least squares trend of a series, with the t statistic and the p value of the slope.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\hat{\beta} &= \frac{\sum \left(t - \bar{t}\right)\left(x_t - \bar{x}\right)}{\sum \left(t - \bar{t}\right)^2},
\qquad \hat{\alpha} = \bar{x} - \hat{\beta}\,\bar{t} \\[4pt]
t &= \frac{\hat{\beta}}{\operatorname{se}\!\left(\hat{\beta}\right)}, \qquad
p = 2\left(1 - F_{t}\!\left(\left|t\right|;\, n-2\right)\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&beta;&#770;</b>: least squares slope, in unit per step; <b>&alpha;&#770;</b>: intercept of the fitted line; <b>t</b>: t statistic of the slope; <b>p</b>: two-sided p value under the null hypothesis of a zero slope.</p>
<p style="margin-left: 2em;">The p value assumes independent residuals. For a strongly autocorrelated series it is anti-conservative, the same caveat as any ordinary regression on autocorrelated data: the reported significance is too optimistic and the standard error too small.</p>
<p style="margin-left: 2em;">The slope is sensitive to outliers, unlike the Sen slope of <b>SenSlope</b> and the Mann-Kendall test of <b>MannKendallTrend</b>. Report the three together when the conclusion matters: agreement between them is a much stronger statement than any one of them alone.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;"><b>slope</b>: Least squares slope, in unit per step.</p>
<p style="margin-left: 4em;"><b>intercept</b>: Intercept of the fitted line.</p>
<p style="margin-left: 4em;"><b>t</b>: t statistic of the slope.</p>
<p style="margin-left: 4em;"><b>p</b>: Two-sided p value under the null hypothesis of a zero slope.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Wilks D S. Statistical methods in the atmospheric sciences[M]. 3rd ed. Oxford: Academic Press, 2011.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.climet import diagnosis

d = sample_data.get('monthly')
pre = d.data['pr']
ann = pre.reshape(30, 12).sum(axis = 1)
res = diagnosis.LinearTrend(ann)
print('slope %.3f  p %.4f' % (res.slope, res.p))
```

```text
slope -3.250  p 0.0026
```
