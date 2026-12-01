# -*- coding: utf-8 -*-
"""climet 文档页（英文 API 说明）—— 第 1 部分：astronomy + diagnosis。

页面结构：标题块 → 描述 → 参数 → Formula → Notes（公式解释）→ Returns → Example → References
Notes 只解释公式本身的符号与含义，不含任何与文献的比对/验证内容。
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _climet_doc_common import build, capture   # noqa: E402

# ---------------------------------------------------------------- 文献
R_FAO56 = ('Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing '
           'crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5')
R_WMO = ('WMO (2009) Manual on Homogeneity Assessment of Climate Data. '
         'WMO-No. 1015, World Meteorological Organization, Geneva.')
R_MANN = ('Mann, H.B. 1945. Nonparametric tests against trend. '
          'Journal of the American Statistical Association 40(202): 62-75.')
R_KENDALL = 'Kendall, M.G. 1975. Rank Correlation Methods. Griffin, London.'
R_PETTITT = ('Pettitt, A.N. 1979. A non-parametric approach to change-point detection. '
             'Applied Statistics 28(2): 126-135.')
R_BUISHAND = ('Buishand, T.A. 1982. The use of partial sums in testing change points. '
              'Hydrological Journal 13(3): 231-243.')
R_ALEX = ('Alexandersson, H. 1986. A statistical homogeneity test for the precipitation series. '
          'Journal of Climatology 6(6): 661-667.')
R_PYHOM = ('Hussain, M.M., Mahmud, I. & Bari, S.H. 2023. pyHomogeneity: A Python Package for '
           'Homogeneity Test of Time Series Data. Journal of Open Research Software 11(4): 427. '
           'DOI: 10.5334/jors.427')

DATA_LINK_D = ('<p style="font-size: 110%;color:#616AE5;">Example data: '
               '<a href="/data/daily_ERA5_1991-2020.csv">daily_ERA5_1991-2020.csv</a> '
               '(ERA5 reanalysis, daily, 10958 days; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, '
               '1991&ndash;2020).</p>')
DATA_LINK_M = ('<p style="font-size: 110%;color:#616AE5;">Example data: '
               '<a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> '
               '(ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, '
               '1991&ndash;2020).</p>')

# ===================================================================== astronomy
EX_DECL = '''
from gma import climet
import numpy as np

for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.declination(day)).ravel()[0]
    print('day %3d -> %.6f rad' % (day, value))
'''

EX_DR = '''
from gma import climet
import numpy as np

for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.earth_sun_relative_distance(day)).ravel()[0]
    print('day %3d -> %.6f' % (day, value))

days = np.arange(1, 366)
dr = np.asarray(climet.astronomy.earth_sun_relative_distance(days)).ravel()
print('min %.4f at day %d, max %.4f at day %d'
      % (dr.min(), days[np.argmin(dr)], dr.max(), days[np.argmax(dr)]))
'''

EX_RA = '''
from gma import climet
import numpy as np

lat = 43.8256
for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.solar_radiation_flux_oa(day, lat)).ravel()[0]
    print('day %3d -> %.4f MJ m-2 day-1' % (day, value))

ra = np.asarray(climet.astronomy.solar_radiation_flux_oa(np.arange(1, 366), lat)).ravel()
print('annual mean %.4f MJ m-2 day-1' % ra.mean())
'''

EX_TA = '''
from gma import climet
import numpy as np

lat = 43.8256
for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.time_angle(day, lat)).ravel()[0]
    print('day %3d -> %.6f rad' % (day, value))
'''

EX_DLH = '''
from gma import climet
import numpy as np

lat = 43.8256
for day in (1, 172, 355):
    value = np.asarray(climet.astronomy.day_light_hours(day, lat)).ravel()[0]
    print('day %3d -> %.4f h' % (day, value))

dl = np.asarray(climet.astronomy.day_light_hours(np.arange(1, 366), lat)).ravel()
print('annual mean %.4f h' % dl.mean())
'''

build('astronomy/declination', 'declination',
      formula=r"""
\delta = 0.409\,\sin\!\left(\frac{2\pi J}{365} - 1.39\right)
""",
      notes=r"""
<p style="margin-left: 2em;"><b>J</b>: day of the year (1&ndash;365; 366 in a leap year).</p>
<p style="margin-left: 2em;"><b>&delta;</b>: solar declination (rad); positive when the sub-solar
point lies in the northern hemisphere.</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 24.</p>
""",
      returns=None,
      examples=[(EX_DECL, capture(EX_DECL))],
      extra_refs=[R_FAO56])

build('astronomy/earth_sun_relative_distance', 'earth_sun_relative_distance',
      formula=r"""
d_r = \frac{1}{1 + 0.033\,\cos\!\left(\frac{2\pi J}{365}\right)}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>d<sub>r</sub></b>: inverse relative Earth&ndash;Sun distance
(dimensionless).</p>
<p style="margin-left: 2em;"><b>J</b>: day of the year (1&ndash;365; 366 in a leap year).</p>
<p style="margin-left: 2em;">The denominator is the FAO-56 Eq. 23 expression; the function returns
its <b>reciprocal</b>.</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 23.</p>
""",
      returns=None,
      examples=[(EX_DR, capture(EX_DR))],
      extra_refs=[R_FAO56])

build('astronomy/solar_radiation_flux_oa', 'solar_radiation_flux_oa',
      formula=r"""
\begin{aligned}
R_a &= \frac{24 \times 60}{\pi}\,G_s\,d_r\,
       \left(\omega_s \sin\varphi \sin\delta + \cos\varphi \cos\delta \sin\omega_s\right) \\
d_r &= 1 + 0.033\,\cos\!\left(\frac{2\pi J}{365}\right) \\
\omega_s &= \arccos\!\left(-\tan\varphi \tan\delta\right)
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>R<sub>a</sub></b>: extraterrestrial radiation
(MJ&middot;m<sup>-2</sup>&middot;day<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>G<sub>s</sub></b>: solar constant
(0.0820 MJ&middot;m<sup>-2</sup>&middot;min<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>d<sub>r</sub></b>: relative Earth&ndash;Sun distance.</p>
<p style="margin-left: 2em;"><b>&varphi;</b>: latitude (rad); <b>J</b>: day of the year;
<b>&delta;</b>: solar declination (rad); <b>&omega;<sub>s</sub></b>: sunset hour angle (rad).</p>
<p style="margin-left: 2em;">The relative distance is used in its original form (not the reciprocal
returned by <code style="text-indent: 0em;">earth_sun_relative_distance()</code>).</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 21 and Eq. 25.</p>
""",
      returns=None,
      examples=[(EX_RA, capture(EX_RA))],
      extra_refs=[R_FAO56])

build('astronomy/time_angle', 'time_angle',
      formula=r"""
\omega_s = \arccos\!\left(-\tan\varphi \tan\delta\right)
""",
      notes=r"""
<p style="margin-left: 2em;"><b>&omega;<sub>s</sub></b>: sunset hour angle (rad); it is negative
during the night and positive during the day.</p>
<p style="margin-left: 2em;"><b>&varphi;</b>: latitude (rad);
<b>&delta;</b>: solar declination (rad).</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 25.</p>
""",
      returns=None,
      examples=[(EX_TA, capture(EX_TA))],
      extra_refs=[R_FAO56])

build('astronomy/day_light_hours', 'day_light_hours',
      formula=r"""
N = \frac{24}{\pi}\,\omega_s
""",
      notes=r"""
<p style="margin-left: 2em;"><b>N</b>: day light hours (h).</p>
<p style="margin-left: 2em;"><b>&omega;<sub>s</sub></b>: sunset hour angle (rad), computed
internally from the latitude and the day of the year.</p>
<p style="margin-left: 2em;"><b>Reference</b>: FAO-56 (Allen et al., 1998), Eq. 34.</p>
""",
      returns=None,
      examples=[(EX_DLH, capture(EX_DLH))],
      extra_refs=[R_FAO56])

# ===================================================================== diagnosis
EX_MK = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

res = climet.diagnosis.MannKendall(pre, axis=0)
print('UFk[:6] :', np.asarray(res.UFk)[:6].round(4))
print('UBk[:6] :', np.asarray(res.UBk)[:6].round(4))
print('UFk at the last step : %.4f' % float(np.asarray(res.UFk)[-1]))
'''

EX_PETTITT = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

res = climet.diagnosis.Pettitt(pre, axis=0)
print('u_max = %.4f' % res.u_max)
print('loc   = %d -> %s' % (res.loc, rows[res.loc - 1]['date']))
print('p     = %.6f' % res.p)
'''

EX_BUISHAND = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

for method in ('Q', 'Range', 'LL Ration', 'U'):
    res = climet.diagnosis.Buishand(pre, axis=0, method=method)
    name, value = res._fields[0], getattr(res, res._fields[0])
    print('%-10s -> %-2s = %.6f, loc = %d' % (method, name, value, res.loc))
'''

EX_SNHT = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

res = climet.diagnosis.SNHT(pre, axis=0)
print('MAXT = %.6f' % res.MAXT)
print('loc  = %d -> %s' % (res.loc, rows[res.loc - 1]['date']))
'''

build('diagnosis/MannKendall', 'MannKendall',
      formula=r"""
\begin{aligned}
S_k &= \sum_{1 \le i < j \le k}\operatorname{sgn}\!\left(x_j - x_i\right) \\
E_k &= \frac{k(k-1)}{4}, \qquad
      \operatorname{Var}(S_k) = \frac{k(k-1)(2k+5)}{72} \\
UF_k &= \frac{S_k - E_k}{\sqrt{\operatorname{Var}(S_k)}} \\
UB_k &= -\frac{S_k^{\mathrm{rev}} - E_k^{\mathrm{rev}}}
             {\sqrt{\operatorname{Var}\!\left(S_k^{\mathrm{rev}}\right)}}
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>S<sub>k</sub></b>: cumulative sum of the pairwise sign comparisons
within the first k observations; <b>E<sub>k</sub></b> and <b>Var(S<sub>k</sub>)</b>: its expectation
and variance under the null hypothesis of no trend.</p>
<p style="margin-left: 2em;"><b>UF<sub>k</sub></b>: forward curve; the first element of the returned
array is 0 and the last one is the overall trend statistic.</p>
<p style="margin-left: 2em;"><b>UB<sub>k</sub></b>: backward curve, obtained from the same statistic
applied to the time-reversed series; the returned array is given in reverse time order, its last
element being 0.</p>
<p style="margin-left: 2em;">The intersection of the two curves indicates the change point.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Mann (1945), Kendall (1975), WMO-No. 1015.</p>
""",
      returns=None,
      examples=[(EX_MK, capture(EX_MK))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_MANN, R_KENDALL, R_WMO, R_PYHOM])

build('diagnosis/Pettitt', 'Pettitt',
      formula=r"""
\begin{aligned}
U_k^{*} &= 2\left|\sum_{i=1}^{k} R_i - \frac{k(n+1)}{2}\right| \\
U &= \max_{1 \le k \le n-1} U_k^{*}, \qquad
     k^{*} = \arg\max_{1 \le k \le n-1} U_k^{*} \\
p &= 2\,\exp\!\left(-\frac{6\,U^{2}}{n^{3} + n^{2}}\right)
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>R<sub>i</sub></b>: rank of the i-th observation;
<b>U<sub>k</sub><sup>*</sup></b>: Pettitt statistic for the split at k.</p>
<p style="margin-left: 2em;"><b>U</b>: the largest statistic of the series;
<b>k<sup>*</sup></b>: the change point (1-based index).</p>
<p style="margin-left: 2em;"><b>p</b>: significance probability of the change point.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Pettitt (1979), WMO-No. 1015.</p>
""",
      returns=None,
      examples=[(EX_PETTITT, capture(EX_PETTITT))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_PETTITT, R_WMO, R_PYHOM])

build('diagnosis/Buishand', 'Buishand',
      formula=r"""
\begin{aligned}
\bar{x} &= \frac{1}{n}\sum_{i=1}^{n} x_i, \qquad
\sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^{2}}, \qquad
S_k = \frac{1}{\sigma}\sum_{i=1}^{k}\left(x_i - \bar{x}\right) \\
Q &= \frac{\max_{1 \le k \le n}\left|S_k\right|}{\sqrt{n}} \\
R &= \frac{\max_{1 \le k \le n} S_k - \min_{1 \le k \le n} S_k}{\sqrt{n}} \\
V &= \frac{\max_{1 \le k \le n-1}\left|S_k\right|}{\sqrt{k(n-k)}} \\
U &= \frac{1}{n(n+1)}\sum_{k=1}^{n-1} S_k^{2}
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>&sigma;</b>: population standard deviation of the series
(ddof = 0); <b>S<sub>k</sub></b>: cumulative deviation of the first k observations, scaled by
&sigma;.</p>
<p style="margin-left: 2em;"><b>Q</b>, <b>R</b>, <b>V</b>, <b>U</b>: the four statistics of the test,
selected with <code style="text-indent: 0em;">method</code> = 'Q', 'Range', 'LL Ration' or 'U'.</p>
<p style="margin-left: 2em;"><b>loc</b>: index of the largest |S<sub>k</sub>| (1-based), reported for
every method.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Buishand (1982), WMO-No. 1015.</p>
""",
      returns=None,
      examples=[(EX_BUISHAND, capture(EX_BUISHAND))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_BUISHAND, R_WMO, R_PYHOM])

build('diagnosis/SNHT', 'SNHT',
      formula=r"""
\begin{aligned}
\bar{x}_1 &= \frac{1}{k}\sum_{i=1}^{k} x_i, \qquad
\bar{x}_2 = \frac{1}{n-k}\sum_{i=k+1}^{n} x_i, \qquad
\sigma = \sqrt{\frac{\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^{2}}{n-1}} \\
z_1 &= \frac{\bar{x}_1 - \bar{x}}{\sigma}, \qquad
      z_2 = \frac{\bar{x}_2 - \bar{x}}{\sigma} \\
T_k &= k z_1^{2} + (n-k) z_2^{2}, \qquad
      T = \max_{1 \le k \le n-1} T_k
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>&sigma;</b>: sample standard deviation of the series
(ddof = 1); <b>z<sub>1</sub></b> and <b>z<sub>2</sub></b>: the two segment means standardized by
&sigma; and by the overall mean.</p>
<p style="margin-left: 2em;"><b>T<sub>k</sub></b>: statistic of the split at k; <b>T</b>: its
maximum; <b>loc</b>: the split position (1-based index).</p>
<p style="margin-left: 2em;"><b>Reference</b>: Alexandersson (1986), WMO-No. 1015.</p>
""",
      returns=None,
      examples=[(EX_SNHT, capture(EX_SNHT))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_ALEX, R_WMO, R_PYHOM])

print('part 1 (astronomy + diagnosis) done')
