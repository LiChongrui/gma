---
title: SPIW
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SPIW</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SPIW</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, a = <span style="color:#48566B">0.95</span>, n = <span style="color:#48566B">60</span>, axis = <span style="color:#48566B">None</span>, periodicity = <span style="color:#48566B">365</span>, distribution = <span style="color:#48566B">"Gamma"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>, fit_solver = <span style="color:#48566B">"auto"</span>):</span></span>

<p>Calculates the Standardized Precipitation Weighted Index (SPIW).</p>
<p>The weighted accumulated precipitation WAP = Σ a^n · P_n is standardized the same way as SPI, where n is the number of days before the current day and a is the contribution factor of the exponential decay. It is the short-term term of the meteorological drought composite index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Daily precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>a</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B"> Default 0.95</span>.</p>
<p style="margin-left: 4em;">Contribution factor of the exponential decay. The standard text calibrates it locally; for a 60-day window both 0.95 and 0.85 are reported in practice.</p>
<p style="margin-left: 2em;"><b>n</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 60</span>.</p>
<p style="margin-left: 4em;">Length of the backward window (days). The first n days have no complete window and are returned as NaN instead of being treated as zero precipitation.</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>periodicity</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 365</span>.</p>
<p style="margin-left: 4em;">Periodicity of the data, e.g. 365 for a daily series.</p>
<p style="margin-left: 2em;"><b>distribution</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B"> Default 'Gamma'</span>.</p>
<p style="margin-left: 4em;">Distribution fitted to the accumulated series before the normal transform. Each option fixes how many parameters are estimated and which sign of skewness it can represent:</p>
<p style="margin: 0.45em 0 0 6em;">'Gamma': two parameters, lower-bounded and right-skewed, the classical choice for precipitation.</p>
<p style="margin: 0.45em 0 0 6em;">'Fisk': three parameters, the three-parameter log-logistic restricted to one sign of skewness. The former name 'LogLogistic' is still accepted.</p>
<p style="margin: 0.45em 0 0 6em;">'GLO': three parameters, the generalized logistic, which covers both signs of skewness.</p>
<p style="margin: 0.45em 0 0 6em;">'Pearson3': three parameters, its skewness deciding whether the distribution is bounded below, above or neither.</p>
<p style="margin: 0.45em 0 0 6em;">'GEV': three parameters, with a shape-dependent lower or upper bound.</p>
<p style="margin: 0.45em 0 0 6em;">'Weibull': three parameters, the mirrored GEV, lower-bounded and right-skewed.</p>
<p style="margin: 0.45em 0 0 6em;">'Lognormal': three parameters, the logarithm of the series being normal.</p>
<p style="margin: 0.45em 0 0 6em;">'Gumbel': two parameters, the GEV at shape 0, unbounded and thin-tailed.</p>
<p style="margin: 0.45em 0 0 6em;">'Normal': two parameters, symmetric and unbounded.</p>
<p style="margin: 0.45em 0 0 6em;">'Empirical': no parameters, probabilities come from the plotting position of each sample (Gringorten).</p>
<p style="margin-left: 2em;"><b>fit_method</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B"> Default 'MLE'</span>.</p>
<p style="margin-left: 4em;">Criterion used to estimate the parameters from the sample:</p>
<p style="margin: 0.45em 0 0 6em;">'MLE': maximum likelihood, the most efficient on long series and the most sensitive to outliers.</p>
<p style="margin: 0.45em 0 0 6em;">'MM': method of moments, cheap and explicit, but it can leave the valid range on strongly skewed data.</p>
<p style="margin: 0.45em 0 0 6em;">'GMLE': generalized maximum likelihood, maximum likelihood with a Beta prior on the shape, stable on short or zero-inflated series.</p>
<p style="margin: 0.45em 0 0 6em;">'LMOM': L-moments, robust to outliers.</p>
<p style="margin-left: 4em;">Not every distribution supports every criterion: 'Gamma' takes 'MLE', 'MM' and 'GMLE'; 'Fisk', 'GLO' and 'GEV' take 'MLE' and 'LMOM'; 'Pearson3', 'Weibull', 'Lognormal', 'Gumbel' and 'Normal' take 'MLE', 'MM' and 'LMOM'. 'Empirical' estimates no parameter, so fit_method and fit_solver are ignored.</p>
<p style="margin-left: 4em;">'LMOM' returns nan instead of raising when the sample L-skewness lies outside the range the distribution can reproduce.</p>
<p style="margin-left: 2em;"><b>fit_solver</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B"> Default 'auto'</span>.</p>
<p style="margin-left: 4em;">Solver used by the fit criterion:</p>
<p style="margin: 0.45em 0 0 6em;">'auto': closed form where the distribution and the criterion have one, numerical otherwise.</p>
<p style="margin: 0.45em 0 0 6em;">'closed': closed-form solver only.</p>
<p style="margin: 0.45em 0 0 6em;">'numerical': numerical optimisation only.</p>
<p style="margin-left: 4em;">Closed forms exist for 'Gamma' with 'MLE' and 'MM', and for the 'LMOM' criterion of every distribution; the other combinations are numerical. Unavailable combinations are rejected.</p>
<p style="margin-left: 2em;"><b>calibration</b> = <code style="text-indent: 0em;">list, slice or None</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calibration period, as whole-year indices on the folded year axis, both inclusive. Default(None) uses all data.</p>
<p style="margin-left: 2em;">At least 2 complete years are needed, since every phase of the annual cycle must provide 2 valid samples for the distribution fit.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
W_t &= \sum_{i=0}^{n} a^{\,i}\, P_{t-i} \\[4pt]
SPIW_t &= \Phi^{-1}\!\left(F\!\left(W_t\right)\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>W<sub>t</sub></b>: weighted accumulated precipitation ending at day t; <b>a<sup>i</sup></b>: weight of the i-th day back, so the current day weighs 1 and day n weighs a<sup>n</sup>; <b>F</b>: cumulative probability under the distribution fitted for calendar day t (periodicity = 365).</p>
<p style="margin-left: 2em;">The first n days cannot fill the window and are left as missing instead of being treated as zero precipitation, the same rule SPI applies to its leading edge.</p>
<p style="margin-left: 2em;">With a = 0.95 and n = 60, the effective memory of the index is about 20 days and the window reaches back two months, which is what the MCI definition expects. Changing a or n changes both the memory and the meaning of the index, so keep them when comparing with published MCI values.</p>
<p style="margin-left: 2em;">The distribution is fitted once per calendar day, which needs a series of many years: 30 years of daily data give 30 samples per day.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">Standard normal variate, same shape as the input.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Zhang C J, Zhang C, Liu Y Y, et al. Grades of meteorological drought[S]. Beijing: Standards Press of China, 2017.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('daily')
pre = d.data['pr']
# the first 60 days carry the weight warm-up, read after it
spiw = index.SPIW(pre)
print(spiw.round(2)[730:736])
print('min %.2f  max %.2f' % (spiw[60:].min(), spiw[60:].max()))
```

```text
[-1.3  -1.38 -1.44 -1.51 -1.54 -1.63]
min -3.74  max 3.21
```
