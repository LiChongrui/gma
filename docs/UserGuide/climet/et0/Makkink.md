---
title: Makkink
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.et0.Makkink</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">Makkink</span><span style="font-style: italic; color: black;font-size: 120%;">(prs, tmax, tmin, ssh, lat, Day, ele, a = <span style="color:#48566B">0.61</span>, b = <span style="color:#48566B">0.12</span>):</span></span>

<p>Makkink reference evapotranspiration: a radiation-based equilibrium method that uses incoming solar radiation instead of net radiation.</p>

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
<p style="margin-left: 2em;"><b>a </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.61</span>. </p>
<p style="margin-left: 4em;">Coefficient of the radiation term. Must be positive.</p>
<p style="margin-left: 2em;"><b>b </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.12</span>. </p>
<p style="margin-left: 4em;">Constant term (mm/day), subtracted from the radiation term.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
ET_0 &= a \, \frac{\Delta}{\Delta + \gamma}\, R_s \times 0.408 - b
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>&Delta;</b>: slope of the saturation vapour pressure curve (kPa/&deg;C); <b>&gamma;</b>: psychrometric constant (kPa/&deg;C); <b>R<sub>s</sub></b>: incoming solar radiation (MJ m<sup>-2</sup> d<sup>-1</sup>); <b>a</b>, <b>b</b>: the coefficients; <b>ET<sub>0</sub></b> in mm/day.</p>
<p style="margin-left: 2em;">The incoming shortwave radiation replaces the net radiation of Priestley-Taylor, so the long-wave loss is not modelled separately: it is absorbed into the two coefficients. The default a = 0.61 and b = 0.12 come from the original calibration on Dutch grass under cool humid conditions.</p>
<p style="margin-left: 2em;">The subtractive term b is a constant in mm/day, not a fraction, which is why the method cannot produce a negative value unless the radiation term is very small: with these coefficients the series stays positive all year, unlike Priestley-Taylor.</p>
<p style="margin-left: 2em;">Because the coefficients are local, the method is best used where it was calibrated, or after recalibrating a and b against lysimeter or Penman-Monteith values for the target climate. Under conditions far from the calibration site it tends to overestimate in humid climates and underestimate in arid ones.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Makkink G F. Testing the Penman formula by means of lysimeters[J]. Journal of the Institution of Water Engineers, 1957, 11(3): 277-288.</p>
<p style="text-indent: 2em;">Xu C Y, Singh V P. Evaluation of three complementary relationship evapotranspiration models by water balance approach to estimate actual regional evapotranspiration in different climatic regions[J]. Journal of Hydrology, 2005, 308(1-4): 105-121.</p>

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
mk = et0.Makkink(pres, tmax, tmin, ssh,
                 lat, day, ele)
print(mk.round(2)[:5])
print('mean %.3f mm/d' % mk.mean())
```

```text
[0.77 0.74 0.71 0.62 0.73]
mean 2.240 mm/d
```
