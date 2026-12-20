---
title: MCI
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.MCI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">MCI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, pet, month = <span style="color:#48566B">None</span>, ka = <span style="color:#48566B">None</span>, coefficients = <span style="color:#48566B">None</span>, region = <span style="color:#48566B">"north"</span>, axis = <span style="color:#48566B">None</span>, periodicity = <span style="color:#48566B">365</span>, distribution = <span style="color:#48566B">"Gamma"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>, fit_solver = <span style="color:#48566B">"auto"</span>):</span></span>

<p>Calculates the Meteorological Drought Composite Index (MCI).</p>
<p>MCI = Ka * (a * SPIW60 + b * MI30 + c * SPI90 + d * SPI150). SPIW60 marks the short term (weighted precipitation of the last 60 days), MI30 the mid-term relative moisture of the last 30 days, and SPI90 / SPI150 the long-term precipitation anomalies. Ka is a seasonal adjustment coefficient tied to the crop growing season.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Daily precipitation (mm).</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Daily potential evapotranspiration (mm), same shape as pre.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>month</b> = <code style="text-indent: 0em;">array</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Month of each sample (1-12), same shape as pre. Required when ka or the coefficients vary by month; not needed for a whole-year constant weighting.</p>
<p style="margin-left: 2em;"><b>ka</b> = <code style="text-indent: 0em;">array</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Seasonal adjustment coefficient. A length-12 sequence is read month by month through the month series, other shapes are used point by point. Default(None) means no adjustment (Ka = 1).</p>
<p style="margin-left: 2em;"><b>coefficients</b> = <code style="text-indent: 0em;">sequence</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Combination weights (a, b, c, d). A length-4 sequence applies to the whole series, a (12, 4) table is read month by month.</p>
<p style="margin-left: 2em;"><b>region</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B"> Default 'north'</span>.</p>
<p style="margin-left: 4em;">Default coefficients used when coefficients is None: 'north' (north and west China) or 'south'.</p>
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
<p style="margin-left: 2em;">Ka is not a national constant, so no preset table is shipped. GB/T 20481-2017 leaves it to be derived from the crop growing season of the region, and published tables differ widely, e.g. by month Xinjiang 0, 0, 0, 0.6, 1.0, 1.2, 1.2, 1.0, 0.9, 0.4, 0, 0 and Jiangxi 0.6, 0.7, 0.8, 0.9, 1.0, 1.0, 1.1, 1.1, 1.1, 0.9, 0.8, 0.7. Pass the locally calibrated table explicitly.</p>
<p style="margin-left: 2em;">The first 149 days have no complete 150-day window and are returned as NaN.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
MCI &= K_a\left(a\cdot SPIW_{60} + b\cdot MI_{30} + c\cdot SPI_{90} + d\cdot SPI_{150}\right) \\[4pt]
MI_{30} &= \frac{P_{30} - PET_{30}}{PET_{30}}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>SPIW<sub>60</sub></b>: standardized weighted precipitation over 60 days (see SPIW); <b>MI<sub>30</sub></b>: relative moisture of the last 30 days, where P and PET are 30-day totals; <b>SPI<sub>90</sub></b>, <b>SPI<sub>150</sub></b>: standardized precipitation over 90 and 150 days; <b>K<sub>a</sub></b>: seasonal adjustment coefficient, 1 when not supplied.</p>
<p style="margin-left: 2em;">The three standardized components are fitted on daily data with periodicity = 365, so MCI expects a daily series. Passing a monthly series with periodicity = 12 turns the 60 / 90 / 150-day windows into months and leaves most of the record missing.</p>
<p style="margin-left: 2em;">The default weights are the national table of GB/T 20481-2017: (0.3, 0.5, 0.3, 0.2) for the north and (0.5, 0.6, 0.2, 0.1) for the south. Provinces often calibrate their own weights and Ka, which is why both can be supplied directly.</p>
<p style="margin-left: 2em;">The index is designed to be read with the nine-grade drought scale of the standard (MCI &gt; &minus;0.5: no drought, &minus;1.0 &lt; MCI &le; &minus;0.5: light, &minus;1.5 &lt; MCI &le; &minus;1.0: moderate, &minus;2.0 &lt; MCI &le; &minus;1.5: severe, MCI &le; &minus;2.0: extreme).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">array</code></p>
<p style="margin-left: 4em;">MCI, same shape as the input. Negative values indicate drought.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">GB/T 20481-2017. Grades of meteorological drought, Appendixes F and H. Beijing: Standards Press of China, 2017.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('daily')
pre = d.data['pr']
pet = d.data['et0_fao']
mci = index.MCI(pre, pet)
print(mci.round(2)[400:406])
print('min %.2f  max %.2f' % (mci[150:].min(), mci[150:].max()))
```

```text
[-0.45 -0.59 -0.6  -0.6  -0.39 -0.5 ]
min -2.60  max 2.51
```
