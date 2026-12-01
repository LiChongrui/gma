---
title: SWAP
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.SWAP</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">SWAP</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, a = <span style="color:#48566B">0.9</span>, n = <span style="color:#48566B">44</span>, axis = <span style="color:#48566B">None</span>, scale = <span style="color:#48566B">1</span>, periodicity = <span style="color:#48566B">365</span>, distribution = <span style="color:#48566B">"Gamma"</span>, fit_method = <span style="color:#48566B">"MLE"</span>, calibration = <span style="color:#48566B">None</span>):</span></span>

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/daily_ERA5_1991-2020.csv">daily_ERA5_1991-2020.csv</a> (ERA5 reanalysis, daily, 10958 days; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020).</p>

<p>Calculate the Standardized Weighted Average of Precipitation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Precipitation (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>a </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.9</span>. </p>
<p style="margin-left: 4em;">The parameter of weight decay over time.</p>
<p style="margin-left: 2em;"><b>N </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 44</span>. </p>
<p style="margin-left: 4em;">Days of Impact in the Early Stage.</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>scale </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1</span>. </p>
<p style="margin-left: 4em;">Time scale. For example: 1, 3 or others.</p>
<p style="margin-left: 2em;"><b>periodicity </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 365</span>. </p>
<p style="margin-left: 4em;">periodicity of data. For example: the monthly scale can have a period of 12.</p>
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

<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import climet
import numpy as np
import csv

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

swap = np.asarray(climet.index.SWAP(pre, axis=0)).ravel()
print('shape :', swap.shape)
print('NaN at the head :', int(np.isnan(swap).sum()))
print('first valid value : %.4f' % swap[44])
print('mean of the valid part : %.4f' % np.nanmean(swap))
print('min %.4f at %s' % (np.nanmin(swap), rows[int(np.nanargmin(swap))]['date']))
```

```text
shape : (10958,)
NaN at the head : 44
first valid value : 0.1053
mean of the valid part : 0.0073
min -3.5137 at 2019-04-02
```

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>

<p style="text-indent: 2em;">Lu, E. 2009. Determining the start, duration, and strength of flood and drought with daily precipitation: Rationale. Geophysical Research Letters 36(19): L19403. DOI: 10.1029/2009GL038817</p>
<p style="text-indent: 2em;">Lu, E., Cai, W., Jiang, Z., Zhang, Q., Zhang, C., Higgins, R.W. & Halpert, M.S. 2014. The day-to-day monitoring of the 2011 severe drought in China. Climate Dynamics 43(1): 1-9.</p>
<p style="text-indent: 2em;">Lu, E. 2009. Drought monitoring with the weighted average of precipitation (WAP). Ph.D. Dissertation, Department of Civil and Environmental Engineering, University of Illinois at Urbana-Champaign.</p>
<p style="text-indent: 2em;">Lu, E., Cai, W., Jiang, Z., Zhang, Q. 2015. The SWAP, a day-to-day monitoring tool for drought (as well as flood). 95th AMS Annual Meeting, Phoenix, AZ, January 4-8, 2015.</p>
<p style="text-indent: 2em;">黄强, 吴雷, 赵青. 有效降水干旱指数的标准化改进研究. 人民珠江, 2016, 37(2).</p>
<p style="text-indent: 2em;">Liu, B., Liu, Y., Wang, W., Li, C. 2021. Meteorological drought events and their evolution from 1960 to 2015 using the daily SWAP index in Chongqing, China. Water 13(14): 1887.</p>
<p style="text-indent: 2em;">GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.</p>
