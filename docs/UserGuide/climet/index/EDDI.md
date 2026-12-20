---
title: EDDI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.EDDI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">EDDI</span><span style="font-style: italic; color: black;font-size: 120%;">(pet, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">30</span>, periodicity = <span style="color:#48566B">365</span>, distribution = <span style="color:#48566B">"Empirical"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>, fit_solver = <span style="color:#48566B">"auto"</span>):</span></span>

<p>Calculates the Evaporative Demand Drought Index (EDDI).</p>
<p>The cumulative atmospheric evaporative demand over a moving window is standardized, which is the counterpart of SPI on the demand side: it responds to how much water the atmosphere asks for rather than how much it receives.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Potential evapotranspiration, or reference evapotranspiration (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data is expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 30</span>.</p>
<p style="margin-left: 4em;">Length of the accumulation window (days). 30, 60 and 90 days are the usual choices.</p>
<p style="margin-left: 2em;"><b>periodicity</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default 365</span>.</p>
<p style="margin-left: 4em;">Periodicity of the data, e.g. 365 for a daily series.</p>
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

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
PET^{30}_t &= \sum_{i=0}^{29} PET_{t-i} \\[4pt]
EDDI_t &= \Phi^{-1}\!\left(F\!\left(PET^{30}_t\right)\right)
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>PET<sup>30</sup><sub>t</sub></b>: evaporative demand accumulated over 30 days; <b>F</b>: cumulative probability of that total for calendar day t over the reference period; <b>&Phi;<sup>-1</sup></b>: standard normal quantile function.</p>
<p style="margin-left: 2em;">The default distribution is empirical: the probability of a value is its rank among the same calendar day, so no parameters are estimated and the result is bounded by the rank limits of the sample. Values therefore move in steps rather than continuously, and the extreme quantiles are fixed (about &plusmn;1.63 at the 5th and 95th percentile) whatever the data look like. Judge the index by its sign and range, not by the exact tail value.</p>
<p style="margin-left: 2em;">The first scale &minus; 1 days cannot fill the window and are returned as missing.</p>
<p style="margin-left: 2em;">EDDI needs no precipitation, which is what makes it usable in regions where the rain gauge network is sparse; its counterpart on the water-supply side is SPI or SPEI. A negative EDDI means the atmosphere has been asking for less water than usual, which is a wet signal in this convention.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">Standard normal variate, same shape as the input; the first scale - 1 samples are NaN.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Hobbins M T, Wood A, McEvoy D J, et al. The Evaporative Demand Drought Index. Part I: linking drought evolution to variations in evaporative demand[J]. Journal of Hydrometeorology, 2016, 17(6): 1745-1761.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('daily')
pet = d.data['et0_fao']
eddi = index.EDDI(pet)
print(eddi.round(2)[60:66])
print('min %.2f  max %.2f' % (eddi[30:].min(), eddi[30:].max()))
```

```text
[0.78 0.9  0.57 0.67 0.78 0.78]
min -2.08  max 2.08
```
