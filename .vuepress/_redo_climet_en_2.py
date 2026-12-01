# -*- coding: utf-8 -*-
"""climet 文档页（英文 API 说明）—— 第 2 部分：et0 + index。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _climet_doc_common import build, capture   # noqa: E402

# ---------------------------------------------------------------- 文献
R_FAO56 = ('Allen, Richard et al (1998) Crop evapotranspiration - Guidelines for computing '
           'crop water requirements - FAO Irrigation and drainage paper 56 ISBN 92-5-104219-5')
R_PENMAN = ('Penman, H.L. 1948. The evaporation of water from soil and plant surfaces. '
            'Journal of the Royal Meteorological Society 74: 97-122.')
R_MONTEITH = ('Monteith, J.L. 1965. Evaporation from soil and plant surfaces. '
               'Journal of Applied Meteorology 4: 245-254.')
R_HARGREAVES = ('Hargreaves, G.H., Samani, Z.A. 1985. Reference crop evapotranspiration from '
                'temperature. Applied Engineering in Agriculture 1(2): 96-99.')
R_THORNTHWAITE = ('Thornthwaite, C.W. 1948. An approach toward a rational classification of climate. '
                  'Geographical Review 38: 55-94.')
R_THORNTHWAITE57 = ('Thornthwaite, C.W. & Mather, J.J. 1957. Problems in the climatological '
                    'interpretation of moisture balance. In: The Theory and Practice of Water '
                    'Resources Planning (WMO Bulletin No. 9), World Meteorological Organization, '
                    'Geneva, pp. 57-63.')
R_MCKEE = ('McKee T B, Doesken N J, Kleis J. The relationship of drought frequency and duration '
           'to time scales[R]. Eighth Conf. on Applied Climatology, Anaheim, CA: '
           'American Meteor Society, 1993.')
R_VICENTE = ('Vicente-Serrano, S.M., Beguería, S., López-Moreno, J.I. 2010. A multiscalar drought '
             'index sensitive to global warming: the Standardized Precipitation '
             'Evapotranspiration Index. Journal of Climate 23(7): 1696-1718.')
R_LU2009GRL = ('Lu, E. 2009. Determining the start, duration, and strength of flood and drought '
               'with daily precipitation: Rationale. Geophysical Research Letters 36(19): L19403. '
               'DOI: 10.1029/2009GL038817')
R_LU2014 = ('Lu, E., Cai, W., Jiang, Z., Zhang, Q., Zhang, C., Higgins, R.W. & Halpert, M.S. 2014. '
            'The day-to-day monitoring of the 2011 severe drought in China. '
            'Climate Dynamics 43(1): 1-9.')
R_LU2009 = ('Lu, E. 2009. Drought monitoring with the weighted average of precipitation (WAP). '
            'Ph.D. Dissertation, Department of Civil and Environmental Engineering, '
            'University of Illinois at Urbana-Champaign.')
R_LU2015 = ('Lu, E., Cai, W., Jiang, Z., Zhang, Q. 2015. The SWAP, a day-to-day monitoring tool '
            'for drought (as well as flood). 95th AMS Annual Meeting, Phoenix, AZ, '
            'January 4-8, 2015.')
R_HUANG2016 = ('黄强, 吴雷, 赵青. 有效降水干旱指数的标准化改进研究. 人民珠江, 2016, 37(2).')
R_LIU2021 = ('Liu, B., Liu, Y., Wang, W., Li, C. 2021. Meteorological drought events and their '
             'evolution from 1960 to 2015 using the daily SWAP index in Chongqing, China. '
             'Water 13(14): 1887.')
R_OLIVER = ('Oliver, J.E. 1980. Monthly precipitation distribution: a comparative index. '
            'Professional Geographer 32: 300-309.')
R_DELUIS = ('De Luis, M., González-Hidalgo, J.C., Raventós, J. et al. 1997. Distribucion espacial '
            'de la concentracion y agresividad de la lluvia en el territorio de la Comunidad '
            'Valenciana. Cuaternario y Geomorfologia 11: 33-44.')
R_LI2019 = ('Li Chongrui, You Songcai, Wu Yongfeng, Wang Yihao. 2019. Improved crop water deficit '
            'index for monitoring drought disaster change process of spring maize in the Northeast '
            'China. Transactions of the Chinese Society of Agricultural Engineering 35(21): 175-185. '
            'DOI: 10.11975/j.issn.1002-6819.2019.21.021')
R_GBT20481 = ('GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. '
              '国家质量监督检验检疫总局、中国国家标准化管理委员会发布, 2017-09-07 发布, '
              '2018-04-01 实施.')

DATA_LINK_D = ('<p style="font-size: 110%;color:#616AE5;">Example data: '
               '<a href="/data/daily_ERA5_1991-2020.csv">daily_ERA5_1991-2020.csv</a> '
               '(ERA5 reanalysis, daily, 10958 days; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, '
               '1991&ndash;2020).</p>')
DATA_LINK_M = ('<p style="font-size: 110%;color:#616AE5;">Example data: '
               '<a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> '
               '(ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, '
               '1991&ndash;2020).</p>')

# ===================================================================== et0
EX_HARG = '''
from gma import climet
import numpy as np
import csv

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])

et0 = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat=43.8256, axis=0,
                                        start_year=1991, start_day_of_year=1)).ravel()
print('shape       :', et0.shape)
print('first 5 days:', et0[:5].round(4))
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
'''

EX_PM = '''
from gma import climet
import numpy as np
import csv
import datetime

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
prs = np.array([float(r['pres']) for r in rows])
win = np.array([float(r['wind']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
rhu = np.array([float(r['rh']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0 = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                           43.8256, doy, 836.0)).ravel()
print('shape       :', et0.shape)
print('first 5 days:', et0[:5].round(4))
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
'''

EX_TW = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
tem = np.array([float(r['tmean']) for r in rows])

pet = np.asarray(climet.et0.Thornthwaite(tem, lat=43.8256, axis=0,
                                          start_year=1991, start_month=1)).ravel()
print('first 12 months (1991):', pet[:12].round(2))
print('annual total 1991 : %.1f mm' % pet[:12].sum())
print('mean annual PET  : %.1f mm' % pet.reshape(30, 12).sum(axis=1).mean())
'''

build('et0/Hargreaves', 'Hargreaves',
      formula=r"""
ET_0 = 0.0023 \times 0.408\,\left(T_{mean} + 17.8\right)
       \left(T_{max} - T_{min}\right)^{0.5}\,R_a
""",
      notes=r"""
<p style="margin-left: 2em;"><b>ET<sub>0</sub></b>: reference crop evapotranspiration
(mm&middot;day<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>T<sub>mean</sub></b>: mean air temperature of the day (&deg;C);
it defaults to (T<sub>max</sub> + T<sub>min</sub>) / 2.</p>
<p style="margin-left: 2em;"><b>T<sub>max</sub></b>, <b>T<sub>min</sub></b>: daily maximum and
minimum air temperature (&deg;C).</p>
<p style="margin-left: 2em;"><b>R<sub>a</sub></b>: extraterrestrial radiation
(MJ&middot;m<sup>-2</sup>&middot;day<sup>-1</sup>), computed internally from the latitude and the
day of the year.</p>
<p style="margin-left: 2em;">The coefficient is the product 0.0023 &times; 0.408, and the
temperature-difference exponent is 0.5.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Hargreaves &amp; Samani (1985); FAO-56 Eq. 52.</p>
""",
      returns=None,
      examples=[(EX_HARG, capture(EX_HARG))],
      extra_top=DATA_LINK_D,
      extra_refs=[R_HARGREAVES, R_FAO56])

build('et0/PenmanMonteith', 'PenmanMonteith',
      formula=r"""
\begin{aligned}
ET_0 &= \frac{\Delta\left(R_n - G\right) + \rho\,\dfrac{c_p}{V\,\gamma}\left(e_s - e_a\right)}
             {\Delta + \gamma\left(1 + \dfrac{c_p\,R_h}{V\,\gamma}\right)} \\[4pt]
e^{o}(T) &= 0.6108\,\exp\!\left(\frac{17.27\,T}{T + 237.3}\right), \qquad
e_s = \frac{e^{o}\!\left(T_{max}\right) + e^{o}\!\left(T_{min}\right)}{2} \\[4pt]
u_2 &= \frac{4.87\,u_{10}}{\ln\left(67.8\,z_w - 5.42\right)} \\[4pt]
R_{so} &= \left(0.75 + 2\,\frac{z}{100000}\right) R_a, \qquad
R_s = \left(a_s + b_s\,\frac{n_s}{N}\right) R_a \\[4pt]
R_n &= \left(1 - \alpha\right)R_s
      - \sigma\,\frac{\left(T_{max} + 273.15\right)^{4} + \left(T_{min} + 273.15\right)^{4}}{2}
        \left(0.34 - 0.14\sqrt{e_a}\right)\left(1.35\,\frac{R_s}{R_{so}} - 0.35\right) \\[4pt]
\gamma &= \frac{0.00163\,P \times 0.1}{2.45}, \qquad
\Delta = \frac{4098\,e^{o}\!\left(T_{mean}\right)}
                   {\left(T_{mean} + 237.3\right)^{2}}
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>ET<sub>0</sub></b>: reference crop evapotranspiration
(mm&middot;day<sup>-1</sup>); <b>&Delta;</b>: slope of the saturation vapour pressure curve
(kPa&middot;&deg;C<sup>-1</sup>); <b>&gamma;</b>: psychrometric constant
(kPa&middot;&deg;C<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>R<sub>n</sub></b>: net radiation (MJ&middot;m<sup>-2</sup>&middot;
day<sup>-1</sup>); <b>G</b>: soil heat flux, taken as 0;
<b>R<sub>s</sub></b>: incoming short-wave radiation;
<b>R<sub>so</sub></b>: clear-sky short-wave radiation;
<b>u<sub>2</sub></b>: wind speed at 2 m (m&middot;s<sup>-1</sup>);
<b>n<sub>s</sub></b>: actual sunshine duration (h); <b>N</b>: day light hours (h).</p>
<p style="margin-left: 2em;"><b>e<sub>s</sub></b>: saturation vapour pressure;
<b>e<sub>a</sub></b>: actual vapour pressure; <b>P</b>: atmospheric pressure (hPa, converted to
kPa inside the expression); <b>z</b>: elevation (m);
<b>z<sub>w</sub></b>: height of the wind measurement (m).</p>
<p style="margin-left: 2em;">The constants are a<sub>s</sub> = 0.25, b<sub>s</sub> = 0.50,
&alpha; = 0.23, &rho; = 1.204 kg&middot;m<sup>-3</sup>, c<sub>p</sub> = 1.013 J&middot;kg<sup>-1</sup>&middot;
K<sup>-1</sup> and &sigma; = 4.903&times;10<sup>-9</sup> MJ&middot;K<sup>-4</sup>&middot;m<sup>-2</sup>&middot;
day<sup>-1</sup>.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Penman (1948), Monteith (1965), FAO-56 Eq. 6&ndash;14.</p>
""",
      returns=None,
      examples=[(EX_PM, capture(EX_PM))],
      extra_top=DATA_LINK_D,
      extra_refs=[R_PENMAN, R_MONTEITH, R_FAO56])

build('et0/Thornthwaite', 'Thornthwaite',
      formula=r"""
\begin{aligned}
PET_m &= 16\,\left(\frac{L_m}{12}\right)\left(\frac{N_m}{30}\right)
            \left(\frac{10\,T_m}{I}\right)^{a} \\[4pt]
I &= \sum_{m=1}^{12}\left(\frac{T_m}{5}\right)^{1.514} \\[4pt]
a &= 6.75\times10^{-7}\,I^{3} - 7.71\times10^{-5}\,I^{2}
      + 1.792\times10^{-2}\,I + 0.49239
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>PET<sub>m</sub></b>: potential evapotranspiration of month m
(mm&middot;month<sup>-1</sup>).</p>
<p style="margin-left: 2em;"><b>T<sub>m</sub></b>: mean air temperature of month m (&deg;C);
monthly means at or below 0 &deg;C are set to 0.</p>
<p style="margin-left: 2em;"><b>I</b>: heat index, computed from the long-term mean monthly
temperature; <b>a</b>: the exponent derived from I.</p>
<p style="margin-left: 2em;"><b>L<sub>m</sub></b>: mean day length of month m (h);
<b>N<sub>m</sub></b>: number of days of month m (30 is the reference).</p>
<p style="margin-left: 2em;"><b>Reference</b>: Thornthwaite (1948) and its 1957 revision.</p>
""",
      returns=None,
      examples=[(EX_TW, capture(EX_TW))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_THORNTHWAITE, R_THORNTHWAITE57])

# ===================================================================== index
EX_SPI = '''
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
'''

EX_SPEI = '''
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
'''

EX_SWAP = '''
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
'''

EX_CWDI = '''
from gma import climet
import numpy as np
import csv

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
etc = np.array([float(r['et0_fao']) for r in rows])

cwdi = np.asarray(climet.index.CWDI(pre, etc, axis=0)).ravel()
valid = ~np.isnan(cwdi)
print('shape :', cwdi.shape)
print('NaN at the head :', int((~valid).sum()))
print('first valid value : %.4f' % cwdi[valid][0])
print('mean %.4f  max %.4f' % (cwdi[valid].mean(), cwdi[valid].max()))
print('worst date : %s' % rows[int(np.nanargmax(cwdi))]['date'])
'''

EX_PAP = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

pap = np.asarray(climet.index.PAP(pre, axis=0)).ravel()
print('shape :', pap.shape)
print('first 12 months:', pap[:12].round(4))
print('min %.4f at %s' % (pap.min(), rows[int(np.argmin(pap))]['date']))
print('max %.4f at %s' % (pap.max(), rows[int(np.argmax(pap))]['date']))
'''

EX_PCI = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

pci = np.asarray(climet.index.PCI(pre, axis=0)).ravel()
print('shape :', pci.shape)
print('first 5 years:', pci[:5].round(4))
print('mean %.4f' % pci.mean())
'''

EX_RMI = '''
from gma import climet
import numpy as np
import csv

with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
etc = np.array([float(r['et0_fao']) for r in rows])

rmi = np.asarray(climet.index.RMI(pre, etc, axis=0)).ravel()
print('shape :', rmi.shape)
print('first 12 months:', rmi[:12].round(4))
print('min %.4f at %s' % (rmi.min(), rows[int(np.argmin(rmi))]['date']))
print('max %.4f at %s' % (rmi.max(), rows[int(np.argmax(rmi))]['date']))
'''

build('index/SPI', 'SPI',
      formula=r"""
\begin{aligned}
SPI_i &= \Phi^{-1}\!\left(F_i\right) \\[4pt]
F_i &= P_0 + \left(1 - P_0\right) G\!\left(x_i;\,\alpha,\beta\right) \\[4pt]
A &= \ln\bar{x} - \overline{\ln x}, \qquad
\alpha = \frac{1 + \sqrt{1 + \frac{4A}{3}}}{4A}, \qquad
\beta = \frac{\bar{x}}{\alpha}
\end{aligned}
""",
      notes=r"""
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
""",
      returns=None,
      examples=[(EX_SPI, capture(EX_SPI))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_MCKEE, R_GBT20481])

build('index/SPEI', 'SPEI',
      formula=r"""
\begin{aligned}
D_i &= P_i - PET_i \\[4pt]
SPEI_i &= \Phi^{-1}\!\left(F_i\right) \\[4pt]
F(x) &= \frac{1}{1 + \left(\dfrac{\alpha}{x - \gamma_1}\right)^{\beta}}
\end{aligned}
""",
      notes=r"""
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
""",
      returns=None,
      examples=[(EX_SPEI, capture(EX_SPEI))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_VICENTE, R_GBT20481])

build('index/SWAP', 'SWAP',
      formula=r"""
\begin{aligned}
\omega_j &= \frac{(1-a)\,a^{j}}{1 - a^{N+1}}, \qquad j = 0, 1, \dots, N \\[4pt]
WAP_t &= \sum_{j=0}^{N} \omega_j\, P_{t-j} \\[4pt]
SWAP_t &= \Phi^{-1}\!\left(F\!\left(WAP_t\right)\right)
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>&omega;<sub>j</sub></b>: decaying weight, largest for the current
day; <b>a</b>: decay parameter (default 0.9); <b>N</b>: number of impact days (default 44).</p>
<p style="margin-left: 2em;"><b>WAP<sub>t</sub></b>: weighted average of the precipitation of the
last N + 1 days (mm).</p>
<p style="margin-left: 2em;"><b>F</b>: cumulative distribution of the WAP series, fitted with the
same machinery as the SPI (Gamma by default); <b>&Phi;<sup>-1</sup></b>: standard normal quantile
function. The first N elements of the output are NaN because the window is not yet complete.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Lu (2009), <i>Geophysical Research Letters</i>
36(19): L19403, Eq. (8); Lu et al. (2014); GB/T 20481-2017, Appendix G.</p>
""",
      returns=None,
      examples=[(EX_SWAP, capture(EX_SWAP))],
      extra_top=DATA_LINK_D,
      extra_refs=[R_LU2009GRL, R_LU2014, R_LU2009, R_LU2015, R_HUANG2016, R_LIU2021, R_GBT20481],
      drop_refs=['J2009-Determining', 'J2014-The day-to-day'])

build('index/CWDI', 'CWDI',
      formula=r"""
\begin{aligned}
D_j &= \max\!\left(1 - \frac{\displaystyle\sum_{t \in G_j} P_t}
                                  {\displaystyle\sum_{t \in G_j} ETC_t},\; 0\right) \times 100 \\[4pt]
CWDI &= \sum_{k=1}^{m} w_k\, D_k
\end{aligned}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>G<sub>j</sub></b>: a block of
<code style="text-indent: 0em;">duration_per_weight</code> consecutive days;
<b>P<sub>t</sub></b>: precipitation of day t (mm);
<b>ETC<sub>t</sub></b>: crop water requirement of day t (mm).</p>
<p style="margin-left: 2em;"><b>D<sub>j</sub></b>: moisture deficit percentage of block j
(0&ndash;100); negative values are truncated to 0.</p>
<p style="margin-left: 2em;"><b>w<sub>k</sub></b>: weight of the k-th block (default
[0.1, 0.15, 0.2, 0.25, 0.3]); <b>m</b> = <code style="text-indent: 0em;">len(weights)</code>.</p>
<p style="margin-left: 2em;">The output is expressed in percent; the first
len(weights) &times; duration_per_weight &minus; 1 elements are NaN because the window is not
yet complete.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Li Chongrui et al. (2019).</p>
""",
      returns=None,
      examples=[(EX_CWDI, capture(EX_CWDI))],
      extra_top=DATA_LINK_D,
      extra_refs=[R_LI2019],
      drop_refs=['Transactions of the Chinese Society of Agricultural Engineering (Transactions of the CSAE)'])

build('index/PAP', 'PAP',
      formula=r"""
PAP_i = \frac{P_i - \bar{P}_i}{\bar{P}_i}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the period (mm);
<b>P&#772;<sub>i</sub></b>: long-term mean precipitation of the same calendar period (mm).</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: 0 means the period is at its long-term
mean, positive values are wetter and negative values drier. Multiply by 100 to obtain a
percentage.</p>
<p style="margin-left: 2em;"><b>Reference</b>: GB/T 20481-2017, Appendix A.</p>
""",
      returns=None,
      examples=[(EX_PAP, capture(EX_PAP))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_GBT20481],
      drop_refs=['image.data.cma.cn'])

build('index/PCI', 'PCI',
      formula=r"""
PCI = \frac{\displaystyle\sum_{i=1}^{n} P_i^{2}}
           {\displaystyle\left(\sum_{i=1}^{n} P_i\right)^{2}}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the i-th period within the year
(mm); <b>n</b>: number of periods in one year.</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: it grows with the concentration of the
precipitation in fewer periods. Multiply by 100 to obtain the percentage usually reported.</p>
<p style="margin-left: 2em;"><b>Reference</b>: Oliver (1980); De Luis et al. (1997).</p>
""",
      returns=None,
      examples=[(EX_PCI, capture(EX_PCI))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_OLIVER, R_DELUIS],
      drop_refs=['Cuaternario y Geomorfologia, 11: 33–44. Oliver'])

build('index/RMI', 'RMI',
      formula=r"""
RMI_i = \frac{P_i}{ET_{0,i}}
""",
      notes=r"""
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: precipitation of the period (mm);
<b>ET<sub>0,i</sub></b>: reference crop evapotranspiration of the same period (mm).</p>
<p style="margin-left: 2em;">The result is a <b>ratio</b>: 1 means that precipitation and
evapotranspiration are balanced, values above 1 indicate a water surplus and values below 1 a
water deficit.</p>
<p style="margin-left: 2em;"><b>Reference</b>: GB/T 20481-2017, Appendix B.</p>
""",
      returns=None,
      examples=[(EX_RMI, capture(EX_RMI))],
      extra_top=DATA_LINK_M,
      extra_refs=[R_GBT20481],
      drop_refs=['image.data.cma.cn'])

print('part 2 (et0 + index) done')
