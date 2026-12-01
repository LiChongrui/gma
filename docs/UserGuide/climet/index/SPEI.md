---
title: SPEI
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SPEI</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SPEI</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, pet, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">12</span>, distribution = <span style="color:#48566B">"LogLogistic"</span>, fit_method = <span style="color:#48566B">"LMoment"</span>, calibration = <span style="color:#48566B">None</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate the Standardized Precipitation Evapotranspiration Index.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Potential evapotranspiration (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Time scale. For example: 1, 3 or others.</p>
<p style="margin-left: 2em;"><b>periodicity </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 12</span>. </p>
<p style="margin-left: 4em;">Periodicity of data. For example: the monthly scale can have a period of 12.</p>
<p style="margin-left: 2em;"><b>distribution </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'LogLogistic'</span>. </p>
<p style="margin-left: 4em;">Distribution type to be used for the internal fitting/transform computation.</p>
<p style="margin-left: 4em;">Supported distributions include:</p>
<p style="margin-left: 6em;">'Gamma', 'LogLogistic', 'Pearson3'.</p>
<p style="margin-left: 2em;"><b>fit_method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'LMoment'</span>. </p>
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
D_i &= P_i - PET_i \\[4pt]
SPEI_i &= \Phi^{-1}\!\left(F_i\right) \\[4pt]
F(x) &= \frac{1}{1 + \left(\dfrac{\alpha}{x - \gamma_1}\right)^{\beta}}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>D<sub>i</sub></b>: water deficit of the period (mm), the
difference between the precipitation and the potential evapotranspiration.</p>
<p style="margin-left: 2em;"><b>F(x)</b>: cumulative distribution of the deficit;
<b>&alpha;</b>, <b>&beta;</b>, <b>&gamma;<sub>1</sub></b>: the parameters of the log-logistic
distribution, estimated by probability-weighted moments.</p>
<p style="margin-left: 2em;"><b>&Phi;<sup>-1</sup></b>: standard normal quantile function. One set
of parameters is fitted for each calendar period; the default distribution is LogLogistic and the
default fitting method is LMoment.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Vicente-Serrano et al. (2010);
GB/T 20481-2017, Appendix E.</p>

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
etc = np.array([float(r['et0_fao']) for r in rows])

spei = np.asarray(climet.index.SPEI(pre, etc, axis=0, scale=1, periodicity=12)).ravel()
print('shape  :', spei.shape)
print('mean %.4f  std %.4f' % (spei.mean(), spei.std()))
print('first 12 months:', spei[:12].round(3))
print('driest month  : %.3f at %s' % (spei.min(), rows[int(np.argmin(spei))]['date']))
```

```text
shape  : (360,)
mean -0.0079  std 1.0713
first 12 months: [ 0.162  0.521  0.922 -1.19  -1.258  0.923 -0.082  0.372 -0.432 -0.485
 -1.363  0.406]
driest month  : -3.554 at 1997-10
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Vicente-Serrano S M , S Beguería, JI López-Moreno. A Multiscalar Drought Index Sensitive to Global Warming: The Standardized Precipitation Evapotranspiration Index[J]. Journal of Climate, 2010, 23(7):1696-1718.</p>
<p style="text-indent: 2em;">Vicente-Serrano, S.M., Beguería, S., López-Moreno, J.I. 2010. A multiscalar drought index sensitive to global warming: the Standardized Precipitation Evapotranspiration Index. Journal of Climate 23(7): 1696-1718.</p>
<p style="text-indent: 2em;">GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.</p>
