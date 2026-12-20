---
title: SPI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SPI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SPI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>, distribution = <span style="color:#48566B">"Gamma"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>, fit_solver = <span style="color:#48566B">"auto"</span>):</span></span>

<p>Calculates the Standardized Precipitation Index.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation. The scale, periodicity and calibration below are counted along this axis.</p>
<p style="margin-left: 2em;"><b>scale</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 1</span>.</p>
<p style="margin-left: 4em;">Accumulation window along the axis, e.g. 1, 3 or 12.</p>
<p style="margin-left: 2em;"><b>periodicity</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 12</span>.</p>
<p style="margin-left: 4em;">Periodicity of the data, e.g. 12 for a monthly series.</p>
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
SPI_i &= \Phi^{-1}\!\left(F_i\right) \\[4pt]
F_i &= P_0 + \left(1 - P_0\right) G\!\left(x_i;\,\alpha,\beta\right) \\[4pt]
A &= \ln\bar{x} - \overline{\ln x}, \qquad
\alpha = \frac{1 + \sqrt{1 + \frac{4A}{3}}}{4A}, \qquad
\beta = \frac{\bar{x}}{\alpha}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x<sub>i</sub></b>: precipitation accumulated over the time scale
(mm); <b>F<sub>i</sub></b>: cumulative probability of x<sub>i</sub> under the fitted distribution;
<b>&Phi;<sup>-1</sup></b>: standard normal quantile function.</p>
<p style="margin-left: 2em;"><b>&alpha;</b>, <b>&beta;</b>: shape and scale of the Gamma
distribution; <b>P<sub>0</sub></b>: proportion of zero precipitation, which is added back to the
fitted probability.</p>
<p style="margin-left: 2em;">One set of parameters is fitted for each calendar period of the
series. The default distribution is Gamma, and nine more are available, from Fisk to the
non-parametric empirical transform, fitted by MLE, MM, GMLE or LMOM.</p>
<p style="margin-left: 2em;"><b>Reference</b>: McKee et al. (1993); GB/T 20481-2017, Appendix D.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">Standard normal variate, same shape as the input.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">McKee T B, Doesken N J, Kleis J. The relationship of drought frequency and duration to time scales[R]. Eighth Conf. on Applied Climatology, Anaheim, CA: American Meteor Society, 1993.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
spi = index.SPI(pre)
print(spi.round(2)[:8])
print('min %.3f  max %.3f' % (spi.min(), spi.max()))
```

```text
[ 0.24 -0.36  0.95 -1.93  1.94  0.38 -1.1  -0.73]
min -3.154  max 2.828
```
