---
title: SESR
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SESR</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SESR</span><span style="font-style: italic; color: black;font-size: 120%;">(et, pet, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>, distribution = <span style="color:#48566B">"Empirical"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>, fit_solver = <span style="color:#48566B">"auto"</span>):</span></span>

<p>Calculates the Standardized Evapotranspiration Stress Ratio (SESR).</p>
<p>The ratio of actual to potential evapotranspiration is standardized. A low value means the surface cannot meet the atmospheric demand, which is the signature of an evapotranspiration-driven drought.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>et</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Actual evapotranspiration (mm). The source is left to the caller; gma does not derive actual evapotranspiration from other variables.</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Potential evapotranspiration (mm), same shape as et.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 1</span>.</p>
<p style="margin-left: 4em;">Length of the accumulation window. Both series are accumulated before dividing.</p>
<p style="margin-left: 2em;"><b>periodicity</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 12</span>.</p>
<p style="margin-left: 4em;">Periodicity of the data, e.g. 12 for a monthly series.</p>
<p style="margin-left: 2em;"><b>distribution</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B"> Default 'Empirical'</span>.</p>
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
<p style="margin-left: 2em;">The ratio is bounded in 0-1 and a Beta distribution is not among the supported ones, so the empirical transform is the safer default.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\beta_t &= \frac{\sum_{i=0}^{scale-1} ET_{t-i}}{\sum_{i=0}^{scale-1} PET_{t-i}} \\[4pt]
SESR_t &= \Phi^{-1}\!\left(F\!\left(\beta_t\right)\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&beta;<sub>t</sub></b>: ratio of accumulated actual to accumulated potential evapotranspiration; <b>F</b>: cumulative probability of &beta; for its calendar position; <b>&Phi;<sup>-1</sup></b>: standard normal quantile function.</p>
<p style="margin-left: 2em;">The ratio lies between 0 and 1, which is why the empirical distribution is the default: a parametric fit would have to respect the bounds, and no bounded two-parameter family is available yet. As with EDDI, the empirical probabilities move in steps and the extreme quantiles are fixed by the sample size.</p>
<p style="margin-left: 2em;">The module does not compute actual evapotranspiration. It has to be supplied as <b>et</b>, either measured (eddy covariance, lysimeter) or modelled, and the ratio is only as meaningful as that input. In the example above a water-limited estimate is used, ET = min(P, PET), which is the crudest possible choice and is meant only to show how the call is made.</p>
<p style="margin-left: 2em;">The two totals are accumulated first and divided afterwards; a window with no potential demand has no defined ratio and is returned as missing.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">Standard normal variate, same shape as the input; windows with no demand are NaN.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Vicente-Serrano S M, Miralles D G, Domínguez-Castro F, et al. Global drought identification, monitoring and assessment with multiple indicators[M]//Hydrological Drought. Elsevier, 2021: 31-56.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
pet = d.data['et0_fao']
sesr = index.SESR(pre, pet)
print(sesr.round(2)[1:7])
print('min %.2f  max %.2f' % (sesr[1:].min(), sesr[1:].max()))
```

```text
[-0.78  0.9  -2.08  2.08  0.3  -1.18]
min -2.08  max 2.08
```
