---
title: SWAP
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SWAP</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SWAP</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, a = <span style="color:#48566B">0.9</span>, n = <span style="color:#48566B">44</span>, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">365</span>, distribution = <span style="color:#48566B">"Gamma"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>, fit_solver = <span style="color:#48566B">"auto"</span>):</span></span>

<p>Calculates the Standardized Weighted Average of Precipitation.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>a</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B"> Default 0.9</span>.</p>
<p style="margin-left: 4em;">Decay parameter of the weights over time.</p>
<p style="margin-left: 2em;"><b>n</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 44</span>.</p>
<p style="margin-left: 4em;">Days of the impact in the early stage. The n days at the head of the series are consumed by the weighted window, so the series must be longer than n + 2 * periodicity.</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation. The scale, periodicity and calibration below are counted along this axis.</p>
<p style="margin-left: 2em;"><b>scale</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 1</span>.</p>
<p style="margin-left: 4em;">Accumulation window along the axis, e.g. 1, 3 or 12.</p>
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
<p style="margin-left: 4em;">Interval of the samples used to fit the distribution parameters, counted along the axis. Default(None) uses all samples.</p>
<p style="margin-left: 4em;">A two-value list is a closed interval, so [0, 5] fits with the 1st to the 5th sample; a three-value list adds a step, so [0, 5, 2] uses the 1st, 3rd and 5th sample. A stop of -1 means up to the last sample, and a slice object is used as is. The fitted parameters are then applied to all samples.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\omega_j &= \frac{(1-a)\,a^{j}}{1 - a^{N+1}}, \qquad j = 0, 1, \dots, N \\[4pt]
WAP_t &= \sum_{j=0}^{N} \omega_j\, P_{t-j} \\[4pt]
SWAP_t &= \Phi^{-1}\!\left(F\!\left(WAP_t\right)\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>&omega;<sub>j</sub></b>: decaying weight, largest for the current
day; <b>a</b>: decay parameter (default 0.9); <b>N</b>: number of impact days (default 44).</p>
<p style="margin-left: 2em;"><b>WAP<sub>t</sub></b>: weighted average of the precipitation of the
last N + 1 days (mm).</p>
<p style="margin-left: 2em;"><b>F</b>: cumulative distribution of the WAP series, fitted with the
same machinery as the SPI (Gamma by default); <b>&Phi;<sup>-1</sup></b>: standard normal quantile
function. The first N elements of the output are NaN because the window is not yet complete.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Lu (2009), <i>Geophysical Research Letters</i>
36(19): L19403, Eq. (8); Lu et al. (2014); GB/T 20481-2017, Appendix G.</p>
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
swap = index.SWAP(pre)
print(swap.round(2)[365:371])
print('min %.2f  max %.2f' % (swap.min(), swap.max()))
```

```text
[1.47 1.35 1.05 0.95 0.78 0.75]
min -3.63  max 3.33
```
