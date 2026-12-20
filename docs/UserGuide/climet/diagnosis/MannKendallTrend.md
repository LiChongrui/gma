---
title: MannKendallTrend
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.MannKendallTrend</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">MannKendallTrend</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>, method = <span style="color:#48566B">None</span>, threshold = <span style="color:#48566B">0.1</span>):</span></span>

<p>Mann-Kendall trend test of a series, with optional trend-free pre-whitening against serial correlation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>method </b> = <code style="text-indent: 0em;">str||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Pre-whitening scheme against serial correlation. Supported schemes include:</p>
<p style="margin-left: 6em;">None: test the series as given;</p>
<p style="margin-left: 6em;">'TFPW': trend-free pre-whitening of von Storch (1995);</p>
<p style="margin-left: 6em;">'modified': the Yue &amp; Wang (2004) correction, which restores the trend with a slope reduced by (1 - r1) / (1 + r1).</p>
<p style="margin-left: 2em;"><b>threshold </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.1</span>. </p>
<p style="margin-left: 4em;">Absolute lag-1 autocorrelation below which pre-whitening is skipped.</p>
<p style="margin-left: 2em;"><b>*Note</b>: <code style="text-indent: 0em;">pre-whitening drops the first observation and only runs when |r1| exceeds threshold</code>. </p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
S &= \sum_{1 \le i < j \le n} \operatorname{sgn}\!\left(x_j - x_i\right) \\[4pt]
\operatorname{Var}(S) &= \frac{n(n-1)(2n+5) - \sum_{k} t_k(t_k-1)(2t_k+5)}{18} \\[4pt]
Z &= \begin{cases}
\dfrac{S - 1}{\sqrt{\operatorname{Var}(S)}}, & S > 0 \\[8pt]
0, & S = 0 \\[4pt]
\dfrac{S + 1}{\sqrt{\operatorname{Var}(S)}}, & S < 0
\end{cases}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>S</b>: Mann-Kendall statistic, the sum of the signs of all pairwise differences; <b>t<sub>k</sub></b>: size of the k-th tie group, which corrects the variance for repeated values; <b>Z</b>: standardized statistic, positive for an upward trend; <b>p</b>: two-sided p value.</p>
<p style="margin-left: 2em;"><b>slope</b> is the Sen slope of the same series (median of all pairwise slopes), reported in unit per step, so a monthly series gives mm/month and a yearly series mm/year.</p>
<p style="margin-left: 2em;"><b>lag1</b> is the lag-1 autocorrelation of the detrended series, the quantity that decides whether pre-whitening runs. With method = None it is reported but not used.</p>
<p style="margin-left: 2em;">Pre-whitening removes the trend, estimates r1 on the detrended series and rebuilds the series from the whitened residual plus the trend. TFPW keeps the estimated slope; the modified scheme rescales it by (1 &minus; r1)/(1 + r1), which is why the two can give clearly different Z values on the same data.</p>
<p style="margin-left: 2em;">This is the trend test. <b>MannKendall</b> is a different function: it returns the UFk / UBk curves of the mutation test, which locate a change point rather than measure a trend. The two are not interchangeable.</p>
<p style="margin-left: 2em;">A monthly series carries a strong seasonal cycle, and the cycle itself inflates r1. Testing monthly precipitation directly is therefore ambiguous: in the example below the same record is significant without pre-whitening and not significant with the modified scheme. Aggregate to annual totals first, or remove the seasonal means, and test that series instead.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;"><b>S</b>: Mann-Kendall S statistic.</p>
<p style="margin-left: 4em;"><b>Z</b>: Standardized statistic, zero for a constant series.</p>
<p style="margin-left: 4em;"><b>p</b>: Two-sided p value under the null hypothesis of no trend.</p>
<p style="margin-left: 4em;"><b>slope</b>: Sen slope, in unit per step.</p>
<p style="margin-left: 4em;"><b>lag1</b>: Lag-1 autocorrelation of the detrended series.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Mann H B. Nonparametric tests against trend[J]. Econometrica, 1945, 13(3): 245-259.</p>
<p style="text-indent: 2em;">Kendall M G. Rank correlation methods[M]. 4th ed. London: Charles Griffin, 1975.</p>
<p style="text-indent: 2em;">von Storch H. Misuses of statistical analysis in climate research[M]//Analysis of climate variability. Berlin: Springer, 1995: 11-26.</p>
<p style="text-indent: 2em;">Yue S, Wang C Y. The Mann-Kendall test modified by effective sample size to detect trend in serially correlated hydrological series[J]. Water Resources Management, 2004, 18(3): 201-218.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.climet import diagnosis

d = sample_data.get('monthly')
pre = d.data['pr']
ann = pre.reshape(30, 12).sum(axis = 1)
trend = diagnosis.MannKendallTrend(ann)
print('Z %.3f  p %.4f' % (float(trend.Z), trend.p))
print('slope %.2f mm/yr' % trend.slope)
```

```text
Z -3.176  p 0.0015
slope -3.24 mm/yr
```
