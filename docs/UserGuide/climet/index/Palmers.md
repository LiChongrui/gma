---
title: Palmers
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.Palmers</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">Palmers</span><span style="font-style: italic; color: black;font-size: 120%;">(pre, pet, awc, axis = <span style="color:#48566B">None</span>, calibration = <span style="color:#48566B">None</span>):</span></span>

<p>Calculates the four Palmer indices of one water balance pass.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>pre</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Monthly precipitation (mm).</p>
<p style="margin-left: 2em;"><b>pet</b>: <code style="text-indent: 0em;">array</code>.</p>
<p style="margin-left: 4em;">Monthly potential evapotranspiration (mm).</p>
<p style="margin-left: 2em;"><b>awc</b>: <code style="text-indent: 0em;">float or array</code>.</p>
<p style="margin-left: 4em;">Available water capacity of the soil (mm).</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), the time axis is the first axis.</p>
<p style="margin-left: 2em;"><b>calibration</b> = <code style="text-indent: 0em;">list, slice or None</code>. <span style="color:#48566B"> Default None</span>.</p>
<p style="margin-left: 4em;">Calibration period, as a pair of whole-year indices on the folded year axis, both inclusive, e.g. [0, 29] fits the coefficients on the first 30 years. Default(None) uses all data.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
Z_i &= K_i\left(P_i - \hat{P}_i\right) \\[4pt]
X_i &= 0.897\,X_{i-1} + \frac{Z_i}{3}
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>Z<sub>i</sub></b>: monthly moisture anomaly, the departure of a single month from the CAFEC value <b>P&#770;<sub>i</sub></b> scaled by the climatic coefficient <b>K<sub>i</sub></b>; <b>X<sub>i</sub></b>: the state line the recursion carries from month to month.</p>
<p style="margin-left: 2em;">The four fields are not four spellings of one number. PDSI, PHDI and PMDI are three state lines read off one recursion pass, and Z is that pass’ input, so the family comes out of a single build of the water balance, the CAFEC coefficients and the Z series. Ask for the whole namedtuple rather than reaching for one field at a time.</p>
<p style="margin-left: 2em;"><b>PDSI</b> answers how far the current spell has run and turns within a month or two of a dry spell starting. <b>PHDI</b> keeps the wet periods in the accounting instead of closing a spell at the first surplus, so it lags the recovery PDSI shows; read it for streamflow, reservoir or groundwater questions. <b>PMDI</b> reads PDSI while a spell is changing direction and PHDI otherwise, taking out the jump the other two show at a turn.</p>
<p style="margin-left: 2em;">scPDSI is not among the fields; it calibrates its own duration factors on the calibration period, which is a separate pass, see <b>scPDSI</b>.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><code style="text-indent: 0em;">namedtuple</code></p>
<p style="margin-left: 4em;">The four indices of one pass, in the fields below.</p>
<p style="margin: 0.45em 0 0 6em;"><b>PDSI</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin: 0.45em 0 0 8em;">Palmer Drought Severity Index, the meteorological state line. It answers how far the current spell has run, and turns within a month or two of a dry spell starting.</p>
<p style="margin: 0.45em 0 0 6em;"><b>PHDI</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin: 0.45em 0 0 8em;">Palmer Hydrological Drought Index, the hydrological state line of the same recursion. It keeps the wet periods in the accounting instead of closing a spell at the first surplus, so it lags the recovery PDSI shows. Read this one when the question is about streamflow, reservoir or groundwater rather than the weather of the past months.</p>
<p style="margin: 0.45em 0 0 6em;"><b>PMDI</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin: 0.45em 0 0 8em;">Palmer Modified Drought Index. It reads PDSI while a spell is changing direction and PHDI otherwise, which takes out the jump that PDSI and PHDI each show at a turn from wet to dry or back.</p>
<p style="margin: 0.45em 0 0 6em;"><b>Z</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin: 0.45em 0 0 8em;">The monthly moisture anomaly. In the recursion it is the input rather than the product: it carries the departure of a single month and no persistence, so it flags the onset and the end of a spell before either state line moves.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Palmer W C. Meteorological drought[R]. Washington D C: US Department of Commerce, Weather Bureau, 1965.</p>

## Example

```python
from gma import sample_data
from gma.climet import index

d = sample_data.get('monthly')
pre = d.data['pr']
pet = d.data['et0_fao']
p = index.Palmers(pre, pet, awc = 60)
print(p.PDSI.round(2)[:6])
print('min %.2f  max %.2f' % (p.PDSI.min(), p.PDSI.max()))
```

```text
[1.   1.87 2.72 2.2  3.83 3.63]
min -4.12  max 5.70
```
