---
title: SPI
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SPI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SPI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>, distribution = <span style="color:#48566B">"Gamma"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate the Standardized Precipitation Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Time scale. For example: 1, 3 or others.</p>
<p style="margin-left: 2em;"><b>periodicity </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 12</span>. </p>
<p style="margin-left: 4em;">Periodicity of data. For example: the monthly scale can have a period of 12.</p>
<p style="margin-left: 2em;"><b>distribution </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Gamma'</span>. </p>
<p style="margin-left: 4em;">Distribution type to be used for the internal fitting/transform computation.</p>
<p style="margin-left: 4em;">Supported distributions include:</p>
<p style="margin-left: 6em;">'Gamma', 'LogLogistic', 'Pearson3'.</p>
<p style="margin-left: 2em;"><b>fit_method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'MLE'</span>. </p>
<p style="margin-left: 4em;">Fitting methods for distribution parameters.</p>
<p style="margin-left: 4em;">Supported method include:</p>
<p style="margin-left: 6em;">'MLE': Maximum Likelihood Estimation, 'LMoment': L-Moment Estimation(PWD), 'LMoment2': L-Moment Estimation.</p>
<p style="margin-left: 2em;"><b>calibration </b> = <code style="text-indent: 0em;">list||slice||None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Fit the calibration interval of distribution parameter data, Based on the periodicity.</p>
<p style="margin-left: 4em;">Default(None) using all data. For example:</p>
<p style="margin-left: 6em;">Select the data from 1-5 periodicity to fit parameters:</p>
<p style="margin-left: 8em;">calibration = [0, 5]</p>
<p style="margin-left: 6em;">Then apply the parameter fitting results to all data.</p>
<p style="margin-left: 2em;"><b>*Note</b>: <code style="text-indent: 0em;">scale||periodicity||Calibration are based on calculated axis!</code>. </p>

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
series. The default distribution is Gamma; LogLogistic and Pearson3 are also available, together
with the MLE / LMoment / LMoment2 fitting methods.</p>
<p style="margin-left: 2em;"><b>Reference</b>: McKee et al. (1993); GB/T 20481-2017, Appendix D.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

spi = np.asarray(climet.index.SPI(pre, axis=0, scale=1, periodicity=12)).ravel()
print('shape  :', spi.shape)
print('mean %.4f  std %.4f' % (spi.mean(), spi.std()))
print('first 12 months:', spi[:12].round(3))
print('driest month  : %.3f at %s' % (spi.min(), rows[int(np.argmin(spi))]['date']))
```

```text
shape  : (360,)
mean 0.0027  std 1.0010
first 12 months: [ 0.191 -0.009  0.183 -2.248 -1.23   0.744 -0.03   0.23  -0.187 -0.42
 -1.395  0.489]
driest month  : -3.636 at 2019-03
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">McKee T B, Doesken N J, Kleis J. The relationship of drought frequency and duration to time scales[R]. Eighth Conf. on Applied Climatology, Anaheim, CA: American Meteor Society, 1993.</p>
<p style="text-indent: 2em;">GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.</p>
