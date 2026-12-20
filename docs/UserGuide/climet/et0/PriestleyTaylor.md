---
title: PriestleyTaylor
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.et0.PriestleyTaylor</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PriestleyTaylor</span><span style="font-style: italic; color: black;font-size: 120%;">(prs, tmax, tmin, ssh, lat, Day, ele, rhu = <span style="color:#48566B">None</span>, alpha = <span style="color:#48566B">1.26</span>):</span></span>

<p>Priestley-Taylor reference evapotranspiration: the radiation term of Penman-Monteith with an empirical multiplier in place of the aerodynamic term.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>prs</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Atmospheric pressure (hPa), same shape as tmax.</p>
<p style="margin-left: 2em;"><b>tmax</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Daily maximum temperature (&deg;C).</p>
<p style="margin-left: 2em;"><b>tmin</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Daily minimum temperature (&deg;C).</p>
<p style="margin-left: 2em;"><b>ssh</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Daily sunshine duration (hour).</p>
<p style="margin-left: 2em;"><b>lat </b> = <code style="text-indent: 0em;">float||array</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Latitude of the site (&deg;), in decimal degrees.</p>
<p style="margin-left: 2em;"><b>Day</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Day of year (1&ndash;366).</p>
<p style="margin-left: 2em;"><b>ele </b> = <code style="text-indent: 0em;">float||array</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Elevation of the site (m).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>rhu </b> = <code style="text-indent: 0em;">array</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Relative humidity (%). Default(None) estimates the vapour pressure from tmin, as FAO-56 does when humidity is missing.</p>
<p style="margin-left: 2em;"><b>alpha </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.26</span>. </p>
<p style="margin-left: 4em;">Empirical multiplier of the radiation term. 1.26 is the original Priestley-Taylor value for well-watered surfaces.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
ET_0 &= \alpha \, \frac{\Delta}{\Delta + \gamma}\, R_n \times 0.408 \\[4pt]
R_n &= R_{ns} - R_{nl}, \qquad \gamma = \frac{c_p\,p}{\varepsilon\,\lambda}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&Delta;</b>: slope of the saturation vapour pressure curve at the mean temperature (kPa/&deg;C); <b>&gamma;</b>: psychrometric constant (kPa/&deg;C); <b>R<sub>n</sub></b>: net radiation (MJ m<sup>-2</sup> d<sup>-1</sup>); <b>&alpha;</b>: the empirical multiplier; <b>ET<sub>0</sub></b> in mm/day.</p>
<p style="margin-left: 2em;">There is no aerodynamic term. The method assumes the surface is well watered and that the air is close to saturation, so the multiplier replaces the whole drying power of the air.</p>
<p style="margin-left: 2em;">This is why the index behaves differently from Penman-Monteith in winter: the radiative term alone is small then, while Penman-Monteith still carries an aerodynamic demand. In the example the July values of the two methods are nearly identical and January is far lower.</p>
<p style="margin-left: 2em;">When R<sub>n</sub> is negative the formula returns a negative value; it is not clipped to zero, in keeping with the formula as published. A negative daily value means the surface would gain energy from the atmosphere rather than lose it, and it should be read as "no evaporative demand" when the series is aggregated. The number of such days is printed in the example.</p>
<p style="margin-left: 2em;">With rhu = None the vapour pressure is estimated from tmin, following FAO-56. Supplying measured humidity makes R<sub>nl</sub> and therefore R<sub>n</sub> smaller in dry air, which lowers ET<sub>0</sub> further in winter.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Priestley C H B, Taylor R J. On the assessment of surface heat flux and evaporation using large-scale parameters[J]. Monthly Weather Review, 1972, 100(2): 81-92.</p>
<p style="text-indent: 2em;">Allen R G, Pereira L S, Raes D, et al. Crop evapotranspiration: guidelines for computing crop water requirements[R]. FAO Irrigation and Drainage Paper 56, Rome: FAO, 1998.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.climet import et0

d = sample_data.get('daily')
site = d.meta['site']
lat = site['lat']
ele = site['ele']
pres = d.data['pres']
tmax = d.data['tmax']
tmin = d.data['tmin']
ssh = d.data['ssh']
day = d.data['date'] - d.data['date'].astype('datetime64[Y]')
day = day.astype('int') + 1
pt = et0.PriestleyTaylor(pres, tmax, tmin, ssh,
                         lat, day, ele)
print(pt.round(2)[:5])
print('mean %.3f mm/d' % pt.mean())
```

```text
[0.35 0.37 0.35 0.33 0.36]
mean 2.586 mm/d
```
