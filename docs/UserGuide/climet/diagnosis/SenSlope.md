---
title: SenSlope
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.SenSlope</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SenSlope</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>, confidence = <span style="color:#48566B">0.95</span>):</span></span>

<p>Sen's slope (Theil-Sen estimator) of a series, with its confidence interval.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>confidence </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.95</span>. </p>
<p style="margin-left: 4em;">Confidence level of the interval, built from the variance of Kendall's S.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\hat{\beta} &= \operatorname{median}_{1 \le i < j \le n} \frac{x_j - x_i}{j - i}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&beta;&#770;</b>: median of the n(n &minus; 1)/2 pairwise slopes, in unit per step; the confidence interval is the corresponding pair of order statistics of those slopes.</p>
<p style="margin-left: 2em;">The estimator is the median of the pairwise slopes rather than the least squares slope, so a few outliers cannot move it: this is what makes it the companion of the Mann-Kendall test.</p>
<p style="margin-left: 2em;">The number of pairwise slopes grows quadratically, so memory grows with the square of the series length. It is meant for series of a few thousand points at most; for longer ones, decimate or aggregate first.</p>
<p style="margin-left: 2em;">The unit follows the step of the series: mm/month for monthly data, mm/year for annual data. A slope of &minus;0.0357 mm/month is &minus;0.43 mm/year, not &minus;0.0357 mm/year.</p>
<p style="margin-left: 2em;">Use it together with <b>MannKendallTrend</b>: the slope gives the magnitude of the trend, S and Z give its significance.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;"><b>slope</b>: Median of all pairwise slopes, in unit per step.</p>
<p style="margin-left: 4em;"><b>lower</b>: Lower bound of the confidence interval.</p>
<p style="margin-left: 4em;"><b>upper</b>: Upper bound of the confidence interval.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Sen P K. Estimates of the regression coefficient based on Kendall's tau[J]. Journal of the American Statistical Association, 1968, 63(324): 1379-1389.</p>
<p style="text-indent: 2em;">Gilbert R O. Statistical methods for environmental pollution monitoring[M]. New York: Van Nostrand Reinhold, 1987.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.climet import diagnosis

d = sample_data.get('monthly')
pre = d.data['pr']
ann = pre.reshape(30, 12).sum(axis = 1)
sen = diagnosis.SenSlope(ann)
print('slope %.3f mm/yr' % sen.slope)
print('CI %.3f ~ %.3f' % (float(sen.lower), float(sen.upper)))
```

```text
slope -3.242 mm/yr
CI -5.510 ~ -1.405
```
