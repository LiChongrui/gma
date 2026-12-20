# -*- coding: utf-8 -*-
"""
Generate the thirteen missing climet function pages.

Every example is executed here, in an isolated subprocess, and its stdout is
pasted into the page verbatim, so a page can never drift from the code.
"""

import os
import subprocess
import sys
import tempfile
import textwrap

PY = r'C:\Users\suppe\anaconda3\python.exe'
SITE = r'D:\github\gma'
DOCROOT = os.path.join(SITE, 'docs', 'UserGuide', 'climet')
DATADIR = os.path.join(SITE, '.vuepress', 'public', 'data')

HEAD = (
    "import sys\n"
    "sys.path.insert(0, r'C:\\Users\\suppe\\anaconda3\\Lib\\site-packages')\n"
    "from gma import climet\n"
    "import numpy as np\n"
    "import csv\n"
)

LOAD_MONTHLY = """
with open('data/monthly_ERA5_1991-2020.csv', newline = '', encoding = 'utf-8') as f:
    rows = list(csv.DictReader(f))
"""

LOAD_DAILY = """
with open('data/daily_ERA5_1991-2020.csv', newline = '', encoding = 'utf-8') as f:
    rows = list(csv.DictReader(f))
"""

DAILY_FIELDS = """
pre = np.array([float(r['pr']) for r in rows])
pet = np.array([float(r['et0_fao']) for r in rows])
month = np.array([int(r['date'][5:7]) for r in rows])
"""

MONTHLY_FIELDS = """
pre = np.array([float(r['pr']) for r in rows])
pet = np.array([float(r['et0_fao']) for r in rows])
"""

# --------------------------------------------------------------------------
# page fragments
# --------------------------------------------------------------------------

SIGNATURE = (
    '<p style="font-size: 120%;font-weight: bold;">gma.climet.{module}.{name}</p>'
    '<span style="background-color:#F4F4F5;display: block;line-height:1.5;'
    'border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span>'
    '<span style="color: #616AE5; font-weight: bold;font-size: 125%;">{name}</span>'
    '<span style="font-style: italic; color: black;font-size: 120%;">({args}):</span></span>'
)

DATA_LINE = (
    '<p style="font-size: 110%;color:#616AE5;">Example data: '
    '<a href="/data/{file}">{file}</a> ({desc})</p>'
)

SECTION = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">{title}</p>'

PARAM = '<p style="margin-left: 2em;"><b>{name}</b>: <code style="text-indent: 0em;">{typ}</code>. </p>'
OPTION = ('<p style="margin-left: 2em;"><b>{name} </b> = <code style="text-indent: 0em;">{typ}</code>. '
          '<span style="color:#48566B;"> Default {default}</span>. </p>')
BODY = '<p style="margin-left: {indent}em;">{text}</p>'
RETURN = '<p style="margin-left: 4em;"><b>{name}</b>: {text}</p>'
REF = '<p style="text-indent: 2em;">{text}</p>'

MONTHLY_DESC = 'ERA5 reanalysis, monthly, 360 months; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020'
DAILY_DESC = 'ERA5 reanalysis, daily, 10958 days; Urumqi 43.83&deg;N / 87.55&deg;E / 836 m, 1991&ndash;2020'


def signature(module, name, args):
    '''args: list of str, defaults already wrapped by d()'''

    return SIGNATURE.format(module = module, name = name, args = ', '.join(args))


def d(value):
    '''colour a default value'''

    return f'<span style="color:#48566B">{value}</span>'


def params(groups):
    '''groups: [(title, [(name, typ, default, [lines])]), ...]'''

    out = []

    for title, items in groups:
        out.append(SECTION.format(title = title))

        for name, typ, default, lines in items:
            if default is None:
                out.append(PARAM.format(name = name, typ = typ))
            else:
                out.append(OPTION.format(name = name, typ = typ, default = default))

            for i, line in enumerate(lines):
                ## the lead sentence keeps the 4em indent, enumerations hang at 6em
                indent = 4 if (i == 0 or line.startswith('Supported ')) else 6
                out.append(BODY.format(indent = indent, text = line))

    return '\n'.join(out)


def returns(typ, items):
    '''items: [(name, text)] or None for a bare type'''

    out = [SECTION.format(title = 'Returns:'),
           f'<p><b>Type</b>: <code style="text-indent: 0em;">{typ}</code>. </p>']

    for name, text in (items or []):
        out.append(RETURN.format(name = name, text = text))

    return '\n'.join(out)


def notes(items):

    out = [SECTION.format(title = 'Notes:')]

    for text in items:
        out.append(BODY.format(indent = 2, text = text))

    return '\n'.join(out)


def refs(items):

    out = [SECTION.format(title = 'References:')]

    for text in items:
        out.append(REF.format(text = text))

    return '\n'.join(out)


def page(cfg, stdout):

    parts = [
        '---',
        f"title: {cfg['name']}",
        'date: 2026-11-21',
        '---',
        '',
        cfg['signature'],
        '',
        f"<p>{cfg['desc']}</p>",
        '',
        params(cfg['params']),
        '',
        '## Formula',
        '',
        '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>',
        '',
        '$$',
        cfg['formula'].strip('\n'),
        '$$',
        '',
        notes(cfg['notes']),
        '',
        returns(cfg['ret_type'], cfg['returns']),
        '',
        '## Example',
        '',
        '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>',
        '',
        '```python',
        cfg['example'].strip('\n'),
        '```',
        '',
        '```text',
        stdout.rstrip('\n'),
        '```',
        '',
        refs(cfg['refs']),
        '',
    ]

    return '\n'.join(parts)


# --------------------------------------------------------------------------
# the thirteen pages
# --------------------------------------------------------------------------

PAGES = []

# ---------------------------------------------------------------- index ----

PAGES.append(dict(
    module = 'index', name = 'Standardize', rel = 'index/Standardize',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('index', 'Standardize', [
        'data', f'axis = {d("None")}', f'scale = {d("1")}', f'periodicity = {d("12")}',
        f'distribution = {d(chr(34) + "Gamma" + chr(34))}', f'fit_method = {d(chr(34) + "MLE" + chr(34))}',
        f'calibration = {d("None")}', f'fit_solver = {d(chr(34) + "auto" + chr(34))}']),
    desc = 'Standardize a series by fitting a distribution to its accumulated values and '
           'mapping the fitted probabilities onto the standard normal quantiles.',
    params = [
        ('Parameters:', [
            ('data', 'array', None, ['Data to be standardized (mm or any other unit).']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('scale', 'int', '1', ['Accumulation length, in steps. For example: 1, 3 or 12.']),
            ('periodicity', 'int', '12', ['Periodicity of data. For example: the monthly scale can have a period of 12.']),
            ('distribution', 'str', "'Gamma'",
             ['Distribution type to be used for the internal fitting/transform computation.',
              'Supported distributions include:',
              "'Gamma', 'LogLogistic', 'Pearson3', 'Empirical'."]),
            ('fit_method', 'str', "'MLE'",
             ['Fitting methods for distribution parameters.',
              'Supported method include:',
              "'MLE': Maximum Likelihood Estimation, 'LMoment': L-Moment Estimation(PWD), 'LMoment2': L-Moment Estimation."]),
            ('calibration', 'list||slice||None', 'None',
             ['Fit the calibration interval of distribution parameter data, Based on the periodicity.',
              'Default(None) using all data. The parameters are estimated on the selected periodicity only, '
              'then applied to the whole series.']),
            ('fit_solver', 'str', "'auto'", ['Solver used by the fitting step.']),
            ('*Note', 'scale||periodicity||calibration are based on calculated axis!', None, []),
        ]),
    ],
    formula = r"""
\begin{aligned}
z_t &= \Phi^{-1}\!\left(F\!\left(x_t\right)\right) \\[4pt]
x_t &= \sum_{i=0}^{scale-1} d_{t-i}
\end{aligned}
""",
    notes = [
        '<b>x<sub>t</sub></b>: the series accumulated over <b>scale</b> steps; <b>F</b>: cumulative '
        'probability of x<sub>t</sub> under the distribution fitted for its calendar position (month 1&ndash;12 '
        'when periodicity = 12); <b>&Phi;<sup>-1</sup></b>: standard normal quantile function.',
        'A proportion of zero values is added back to the fitted probability, as in SPI, so that a run of '
        'zeros does not produce an infinite quantile.',
        'This is the general form behind <b>SPI</b>, <b>SPEI</b> and <b>SWAP</b>: with the default Gamma '
        'distribution it returns exactly the same values as SPI of the same scale, which makes it useful when '
        'another input than precipitation should be standardized.',
        'One set of parameters is fitted for each calendar period of the series, so the record should cover '
        'many periods: a short series leaves each month with too few samples and the result turns noisy.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
pre = np.array([float(r['pr']) for r in rows])

std = climet.index.Standardize(pre, scale = 3, periodicity = 12)
spi = climet.index.SPI(pre, scale = 3, periodicity = 12)

print('valid      :', np.isfinite(std).sum())
print('max |diff| : %.2e' % np.nanmax(np.abs(std - spi)))
print('last 4     :', np.round(std[-4:], 4))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'McKee T B, Doesken N J, Kleis J. The relationship of drought frequency and duration to time scales[R]. '
        'Eighth Conf. on Applied Climatology, Anaheim, CA: American Meteor Society, 1993.',
    ],
))

PAGES.append(dict(
    module = 'index', name = 'SPIW', rel = 'index/SPIW',
    file = 'daily_ERA5_1991-2020.csv', file_desc = DAILY_DESC,
    signature = signature('index', 'SPIW', [
        'pre', f'a = {d("0.95")}', f'n = {d("60")}', f'axis = {d("None")}',
        f'periodicity = {d("365")}', f'distribution = {d(chr(34) + "Gamma" + chr(34))}',
        f'fit_method = {d(chr(34) + "MLE" + chr(34))}', f'calibration = {d("None")}',
        f'fit_solver = {d(chr(34) + "auto" + chr(34))}']),
    desc = 'Standardized Weighted Average Precipitation (SPIW), the daily weighted precursor of SPI '
           'used by MCI.',
    params = [
        ('Parameters:', [
            ('pre', 'array', None, ['Precipitation (mm).']),
        ]),
        ('Optional:', [
            ('a', 'float', '0.95', ['Decay factor of the weights, in (0, 1).']),
            ('n', 'int', '60', ['Number of days to look back. Weights beyond this are neglected.']),
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('periodicity', 'int', '365', ['Periodicity of data, 365 for a daily series.']),
            ('distribution', 'str', "'Gamma'",
             ['Distribution type to be used for the internal fitting/transform computation.',
              'Supported distributions include:',
              "'Gamma', 'LogLogistic', 'Pearson3', 'Empirical'."]),
            ('fit_method', 'str', "'MLE'",
             ['Fitting methods for distribution parameters.',
              'Supported method include:',
              "'MLE': Maximum Likelihood Estimation, 'LMoment': L-Moment Estimation(PWD), 'LMoment2': L-Moment Estimation."]),
            ('calibration', 'list||slice||None', 'None',
             ['Fit the calibration interval of distribution parameter data, Based on the periodicity.']),
            ('fit_solver', 'str', "'auto'", ['Solver used by the fitting step.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
W_t &= \sum_{i=0}^{n} a^{\,i}\, P_{t-i} \\[4pt]
SPIW_t &= \Phi^{-1}\!\left(F\!\left(W_t\right)\right)
\end{aligned}
""",
    notes = [
        '<b>W<sub>t</sub></b>: weighted accumulated precipitation ending at day t; <b>a<sup>i</sup></b>: weight of '
        'the i-th day back, so the current day weighs 1 and day n weighs a<sup>n</sup>; '
        '<b>F</b>: cumulative probability under the distribution fitted for calendar day t (periodicity = 365).',
        'The first n days cannot fill the window and are left as missing instead of being treated as zero '
        'precipitation, the same rule SPI applies to its leading edge.',
        'With a = 0.95 and n = 60, the effective memory of the index is about 20 days and the window reaches '
        'back two months, which is what the MCI definition expects. Changing a or n changes both the memory '
        'and the meaning of the index, so keep them when comparing with published MCI values.',
        'The distribution is fitted once per calendar day, which needs a series of many years: 30 years of '
        'daily data give 30 samples per day.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
spiw = climet.index.SPIW(pre, a = 0.95, n = 60, periodicity = 365)

print('shape  :', spiw.shape)
print('valid  :', np.isfinite(spiw).sum())
print('range  : %.3f ~ %.3f' % (np.nanmin(spiw), np.nanmax(spiw)))
print('driest : %.3f at %s' % (np.nanmin(spiw), rows[int(np.nanargmin(spiw))]['date']))
""",
    load = LOAD_DAILY + DAILY_FIELDS,
    refs = [
        'GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、'
        '中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.',
    ],
))

PAGES.append(dict(
    module = 'index', name = 'MCI', rel = 'index/MCI',
    file = 'daily_ERA5_1991-2020.csv', file_desc = DAILY_DESC,
    signature = signature('index', 'MCI', [
        'pre', 'pet', f'month = {d("None")}', f'ka = {d("None")}', f'coefficients = {d("None")}',
        f'region = {d(chr(34) + "north" + chr(34))}', f'axis = {d("None")}',
        f'periodicity = {d("365")}', f'distribution = {d(chr(34) + "Gamma" + chr(34))}',
        f'fit_method = {d(chr(34) + "MLE" + chr(34))}', f'calibration = {d("None")}',
        f'fit_solver = {d(chr(34) + "auto" + chr(34))}']),
    desc = 'Meteorological Drought Composite Index (MCI), the operational Chinese index that blends a '
           'weighted precipitation index, a relative moisture term and two standardized precipitation scales.',
    params = [
        ('Parameters:', [
            ('pre', 'array', None, ['Daily precipitation (mm).']),
            ('pet', 'array', None, ['Daily potential evapotranspiration (mm), same shape as pre.']),
        ]),
        ('Optional:', [
            ('month', 'array', 'None',
             ['Month of each observation, 1&ndash;12, same shape as pre. Required when coefficients or ka vary by month.']),
            ('ka', 'float||array', 'None',
             ['Seasonal adjustment coefficient. A length-12 sequence is applied by month, other shapes are applied pointwise. '
              'Default(None) leaves the series unadjusted, that is ka = 1.']),
            ('coefficients', 'sequence||array', 'None',
             ['Weights (a, b, c, d) of the four components, either a length-4 sequence for the whole year or a '
              '(12, 4) table for monthly weights. Default(None) takes the regional table of GB/T 20481-2017.']),
            ('region', 'str', "'north'",
             ['Region used when coefficients is None. Supported regions include:',
              "'north', 'south'."]),
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('periodicity', 'int', '365', ['Periodicity of data, 365 for a daily series.']),
            ('distribution', 'str', "'Gamma'",
             ['Distribution type used by the three standardized components.',
              'Supported distributions include:',
              "'Gamma', 'LogLogistic', 'Pearson3', 'Empirical'."]),
            ('fit_method', 'str', "'MLE'",
             ['Fitting methods for distribution parameters.',
              'Supported method include:',
              "'MLE': Maximum Likelihood Estimation, 'LMoment': L-Moment Estimation(PWD), 'LMoment2': L-Moment Estimation."]),
            ('calibration', 'list||slice||None', 'None',
             ['Fit the calibration interval of distribution parameter data, Based on the periodicity.']),
            ('fit_solver', 'str', "'auto'", ['Solver used by the fitting step.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
MCI &= K_a\left(a\cdot SPIW_{60} + b\cdot MI_{30} + c\cdot SPI_{90} + d\cdot SPI_{150}\right) \\[4pt]
MI_{30} &= \frac{P_{30} - PET_{30}}{PET_{30}}
\end{aligned}
""",
    notes = [
        '<b>SPIW<sub>60</sub></b>: standardized weighted precipitation over 60 days (see SPIW); '
        '<b>MI<sub>30</sub></b>: relative moisture of the last 30 days, where P and PET are 30-day totals; '
        '<b>SPI<sub>90</sub></b>, <b>SPI<sub>150</sub></b>: standardized precipitation over 90 and 150 days; '
        '<b>K<sub>a</sub></b>: seasonal adjustment coefficient, 1 when not supplied.',
        'The three standardized components are fitted on daily data with periodicity = 365, so MCI expects a '
        'daily series. Passing a monthly series with periodicity = 12 turns the 60 / 90 / 150-day windows into '
        'months and leaves most of the record missing.',
        'The default weights are the national table of GB/T 20481-2017: (0.3, 0.5, 0.3, 0.2) for the north and '
        '(0.5, 0.6, 0.2, 0.1) for the south. Provinces often calibrate their own weights and Ka, which is why '
        'both can be supplied directly.',
        'The index is designed to be read with the nine-grade drought scale of the standard '
        '(MCI &gt; &minus;0.5: no drought, &minus;1.0 &lt; MCI &le; &minus;0.5: light, &minus;1.5 &lt; MCI &le; &minus;1.0: moderate, '
        '&minus;2.0 &lt; MCI &le; &minus;1.5: severe, MCI &le; &minus;2.0: extreme).',
    ],
    ret_type = 'array',
    returns = None,
    example = """
mci = climet.index.MCI(pre, pet, month = month, periodicity = 365)

print('valid   :', np.isfinite(mci).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(mci), np.nanmax(mci)))
print('driest  : %.3f at %s' % (np.nanmin(mci), rows[int(np.nanargmin(mci))]['date']))
print('last 4  :', np.round(mci[-4:], 4))
""",
    load = LOAD_DAILY + DAILY_FIELDS,
    refs = [
        'GB/T 20481-2017 气象干旱等级 Grades of meteorological drought. 国家质量监督检验检疫总局、'
        '中国国家标准化管理委员会发布, 2017-09-07 发布, 2018-04-01 实施.',
    ],
))

PAGES.append(dict(
    module = 'index', name = 'EDDI', rel = 'index/EDDI',
    file = 'daily_ERA5_1991-2020.csv', file_desc = DAILY_DESC,
    signature = signature('index', 'EDDI', [
        'pet', f'axis = {d("None")}', f'scale = {d("30")}', f'periodicity = {d("365")}',
        f'distribution = {d(chr(34) + "Empirical" + chr(34))}',
        f'fit_method = {d(chr(34) + "MLE" + chr(34))}', f'calibration = {d("None")}',
        f'fit_solver = {d(chr(34) + "auto" + chr(34))}']),
    desc = 'Evaporative Demand Drought Index (EDDI), which standardizes the accumulated atmospheric '
           'evaporative demand instead of precipitation.',
    params = [
        ('Parameters:', [
            ('pet', 'array', None, ['Potential evapotranspiration (mm), usually the output of climet.et0.']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('scale', 'int', '30', ['Accumulation length in days. The operational EDDI uses 30 days.']),
            ('periodicity', 'int', '365', ['Periodicity of data, 365 for a daily series.']),
            ('distribution', 'str', "'Empirical'",
             ['Distribution type to be used for the internal fitting/transform computation.',
              'Supported distributions include:',
              "'Empirical', 'Gamma', 'LogLogistic', 'Pearson3'."]),
            ('fit_method', 'str', "'MLE'",
             ['Fitting methods for distribution parameters. Ignored by the empirical distribution, which has no parameters.']),
            ('calibration', 'list||slice||None', 'None',
             ['Fit the calibration interval of distribution parameter data, Based on the periodicity.']),
            ('fit_solver', 'str', "'auto'", ['Solver used by the fitting step.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
PET^{30}_t &= \sum_{i=0}^{29} PET_{t-i} \\[4pt]
EDDI_t &= \Phi^{-1}\!\left(F\!\left(PET^{30}_t\right)\right)
\end{aligned}
""",
    notes = [
        '<b>PET<sup>30</sup><sub>t</sub></b>: evaporative demand accumulated over 30 days; <b>F</b>: cumulative '
        'probability of that total for calendar day t over the reference period; '
        '<b>&Phi;<sup>-1</sup></b>: standard normal quantile function.',
        'The default distribution is empirical: the probability of a value is its rank among the same calendar '
        'day, so no parameters are estimated and the result is bounded by the rank limits of the sample. Values '
        'therefore move in steps rather than continuously, and the extreme quantiles are fixed (about '
        '&plusmn;1.63 at the 5th and 95th percentile) whatever the data look like. Judge the index by its sign '
        'and range, not by the exact tail value.',
        'The first scale &minus; 1 days cannot fill the window and are returned as missing.',
        'EDDI needs no precipitation, which is what makes it usable in regions where the rain gauge network is '
        'sparse; its counterpart on the water-supply side is SPI or SPEI. A negative EDDI means the atmosphere '
        'has been asking for less water than usual, which is a wet signal in this convention.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
eddi = climet.index.EDDI(pet, scale = 30, periodicity = 365)

print('valid    :', np.isfinite(eddi).sum())
print('range    : %.3f ~ %.3f' % (np.nanmin(eddi), np.nanmax(eddi)))
print('dry share: %.1f%% (EDDI < -0.5)' % (100 * np.nanmean(eddi < -0.5)))
print('driest   : %.3f at %s' % (np.nanmin(eddi), rows[int(np.nanargmin(eddi))]['date']))
""",
    load = LOAD_DAILY + DAILY_FIELDS,
    refs = [
        'Hobbins M T, Wood A, McEvoy D J, et al. The Evaporative Demand Drought Index. Part I: Linking drought '
        'evolution to variations in evaporative demand[J]. Journal of Hydrometeorology, 2016, 17(6): 1745-1761.',
    ],
))

PAGES.append(dict(
    module = 'index', name = 'RDI', rel = 'index/RDI',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('index', 'RDI', [
        'pre', 'pet', f'axis = {d("None")}', f'scale = {d("1")}', f'periodicity = {d("12")}',
        f'distribution = {d(chr(34) + "Gamma" + chr(34))}',
        f'fit_method = {d(chr(34) + "MLE" + chr(34))}', f'calibration = {d("None")}',
        f'fit_solver = {d(chr(34) + "auto" + chr(34))}']),
    desc = 'Reconnaissance Drought Index (RDI), which standardizes the ratio of accumulated precipitation '
           'to accumulated potential evapotranspiration.',
    params = [
        ('Parameters:', [
            ('pre', 'array', None, ['Precipitation (mm).']),
            ('pet', 'array', None, ['Potential evapotranspiration (mm), same shape as pre.']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('scale', 'int', '1', ['Accumulation length, in steps. For example: 1, 3 or 12.']),
            ('periodicity', 'int', '12', ['Periodicity of data. For example: the monthly scale can have a period of 12.']),
            ('distribution', 'str', "'Gamma'",
             ['Distribution type to be used for the internal fitting/transform computation.',
              'Supported distributions include:',
              "'Gamma', 'LogLogistic', 'Pearson3', 'Empirical'."]),
            ('fit_method', 'str', "'MLE'",
             ['Fitting methods for distribution parameters.',
              'Supported method include:',
              "'MLE': Maximum Likelihood Estimation, 'LMoment': L-Moment Estimation(PWD), 'LMoment2': L-Moment Estimation."]),
            ('calibration', 'list||slice||None', 'None',
             ['Fit the calibration interval of distribution parameter data, Based on the periodicity.']),
            ('fit_solver', 'str', "'auto'", ['Solver used by the fitting step.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
\alpha_t &= \frac{\sum_{i=0}^{scale-1} P_{t-i}}{\sum_{i=0}^{scale-1} PET_{t-i}} \\[4pt]
RDI_t &= \Phi^{-1}\!\left(F\!\left(\alpha_t\right)\right)
\end{aligned}
""",
    notes = [
        '<b>&alpha;<sub>t</sub></b>: ratio of the accumulated precipitation to the accumulated potential '
        'evapotranspiration over the same window; <b>F</b>: cumulative probability of &alpha; for its calendar '
        'position; <b>&Phi;<sup>-1</sup></b>: standard normal quantile function.',
        'The two totals are accumulated first and divided afterwards, so &alpha; is the ratio of the window '
        'totals and not the sum of daily ratios. A window with no evaporative demand has no defined ratio and '
        'is returned as missing.',
        'A window with no precipitation gives &alpha; = 0. Those points are the dry tail of the distribution '
        'and are handled by the zero-value correction of the standardization, so they do not produce an '
        'infinite value.',
        'RDI differs from SPEI in what is standardized: SPEI standardizes the difference P &minus; PET, RDI the '
        'ratio P / PET. The ratio reacts more strongly where PET is small, which is why the two indices '
        'disagree most in cold months.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
rdi = climet.index.RDI(pre, pet, scale = 3, periodicity = 12)

print('valid   :', np.isfinite(rdi).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(rdi), np.nanmax(rdi)))
print('last 4  :', np.round(rdi[-4:], 4))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'Tsakiris G, Vangelis H. Establishing a drought index incorporating evapotranspiration[J]. European '
        'Water, 2005, 9(10): 3-11.',
    ],
))

PAGES.append(dict(
    module = 'index', name = 'SESR', rel = 'index/SESR',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('index', 'SESR', [
        'et', 'pet', f'axis = {d("None")}', f'scale = {d("1")}', f'periodicity = {d("12")}',
        f'distribution = {d(chr(34) + "Empirical" + chr(34))}',
        f'fit_method = {d(chr(34) + "MLE" + chr(34))}', f'calibration = {d("None")}',
        f'fit_solver = {d(chr(34) + "auto" + chr(34))}']),
    desc = 'Standardized Evapotranspiration Stress Ratio (SESR), which standardizes the ratio of actual to '
           'potential evapotranspiration.',
    params = [
        ('Parameters:', [
            ('et', 'array', None, ['Actual evapotranspiration (mm), same shape as pet.']),
            ('pet', 'array', None, ['Potential evapotranspiration (mm).']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('scale', 'int', '1', ['Accumulation length, in steps. For example: 1, 3 or 12.']),
            ('periodicity', 'int', '12', ['Periodicity of data. For example: the monthly scale can have a period of 12.']),
            ('distribution', 'str', "'Empirical'",
             ['Distribution type to be used for the internal fitting/transform computation.',
              'Supported distributions include:',
              "'Empirical', 'Gamma', 'LogLogistic', 'Pearson3'."]),
            ('fit_method', 'str', "'MLE'",
             ['Fitting methods for distribution parameters. Ignored by the empirical distribution, which has no parameters.']),
            ('calibration', 'list||slice||None', 'None',
             ['Fit the calibration interval of distribution parameter data, Based on the periodicity.']),
            ('fit_solver', 'str', "'auto'", ['Solver used by the fitting step.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
\beta_t &= \frac{\sum_{i=0}^{scale-1} ET_{t-i}}{\sum_{i=0}^{scale-1} PET_{t-i}} \\[4pt]
SESR_t &= \Phi^{-1}\!\left(F\!\left(\beta_t\right)\right)
\end{aligned}
""",
    notes = [
        '<b>&beta;<sub>t</sub></b>: ratio of accumulated actual to accumulated potential evapotranspiration; '
        '<b>F</b>: cumulative probability of &beta; for its calendar position; '
        '<b>&Phi;<sup>-1</sup></b>: standard normal quantile function.',
        'The ratio lies between 0 and 1, which is why the empirical distribution is the default: a parametric '
        'fit would have to respect the bounds, and no bounded two-parameter family is available yet. As with '
        'EDDI, the empirical probabilities move in steps and the extreme quantiles are fixed by the sample size.',
        'The module does not compute actual evapotranspiration. It has to be supplied as <b>et</b>, either '
        'measured (eddy covariance, lysimeter) or modelled, and the ratio is only as meaningful as that input. '
        'In the example above a water-limited estimate is used, ET = min(P, PET), which is the crudest possible '
        'choice and is meant only to show how the call is made.',
        'The two totals are accumulated first and divided afterwards; a window with no potential demand has no '
        'defined ratio and is returned as missing.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
et = np.minimum(pre, pet)   # water-limited estimate, for the demonstration only

sesr = climet.index.SESR(et, pet, scale = 3, periodicity = 12)

print('valid    :', np.isfinite(sesr).sum())
print('range    : %.3f ~ %.3f' % (np.nanmin(sesr), np.nanmax(sesr)))
print('dry share: %.1f%% (SESR < -0.5)' % (100 * np.nanmean(sesr < -0.5)))
print('last 4   :', np.round(sesr[-4:], 4))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'Vicente-Serrano S M, Gouveia C, Camarero J J, et al. Response of vegetation to drought time-scales '
        'across global land biomes[J]. PNAS, 2013, 110(1): 52-57.',
    ],
))

# ------------------------------------------------------------ diagnosis ----

PAGES.append(dict(
    module = 'diagnosis', name = 'MannKendallTrend', rel = 'diagnosis/MannKendallTrend',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('diagnosis', 'MannKendallTrend', [
        'data', f'axis = {d("None")}', f'method = {d("None")}', f'threshold = {d("0.1")}']),
    desc = 'Mann-Kendall trend test of a series, with optional trend-free pre-whitening against serial '
           'correlation.',
    params = [
        ('Parameters:', [
            ('data', 'array', None, ['Data to be tested.']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('method', 'str||None', 'None',
             ['Pre-whitening scheme against serial correlation. Supported schemes include:',
              "None: test the series as given;",
              "'TFPW': trend-free pre-whitening of von Storch (1995);",
              "'modified': the Yue &amp; Wang (2004) correction, which restores the trend with a slope reduced by (1 - r1) / (1 + r1)."]),
            ('threshold', 'float', '0.1',
             ['Absolute lag-1 autocorrelation below which pre-whitening is skipped.']),
            ('*Note', 'pre-whitening drops the first observation and only runs when |r1| exceeds threshold', None, []),
        ]),
    ],
    formula = r"""
\begin{aligned}
S &= \sum_{1 \le i < j \le n} \operatorname{sgn}\!\left(x_j - x_i\right) \\[4pt]
\operatorname{Var}(S) &= \frac{n(n-1)(2n+5) - \sum_{k} t_k(t_k-1)(2t_k+5)}{18} \\[4pt]
Z &= \begin{cases}
\dfrac{S - 1}{\sqrt{\operatorname{Var}(S)}}, & S > 0 \\[8pt]
0, & S = 0 \\[4pt]
\dfrac{S + 1}{\sqrt{\operatorname{Var}(S)}}, & S < 0
\end{cases}
\end{aligned}
""",
    notes = [
        '<b>S</b>: Mann-Kendall statistic, the sum of the signs of all pairwise differences; '
        '<b>t<sub>k</sub></b>: size of the k-th tie group, which corrects the variance for repeated values; '
        '<b>Z</b>: standardized statistic, positive for an upward trend; <b>p</b>: two-sided p value.',
        '<b>slope</b> is the Sen slope of the same series (median of all pairwise slopes), reported in unit per '
        'step, so a monthly series gives mm/month and a yearly series mm/year.',
        '<b>lag1</b> is the lag-1 autocorrelation of the detrended series, the quantity that decides whether '
        'pre-whitening runs. With method = None it is reported but not used.',
        'Pre-whitening removes the trend, estimates r1 on the detrended series and rebuilds the series from the '
        'whitened residual plus the trend. TFPW keeps the estimated slope; the modified scheme rescales it by '
        '(1 &minus; r1)/(1 + r1), which is why the two can give clearly different Z values on the same data.',
        'This is the trend test. <b>MannKendall</b> is a different function: it returns the UFk / UBk curves of '
        'the mutation test, which locate a change point rather than measure a trend. The two are not '
        'interchangeable.',
        'A monthly series carries a strong seasonal cycle, and the cycle itself inflates r1. Testing monthly '
        'precipitation directly is therefore ambiguous: in the example below the same record is significant '
        'without pre-whitening and not significant with the modified scheme. Aggregate to annual totals first, '
        'or remove the seasonal means, and test that series instead.',
    ],
    ret_type = 'namedtuple',
    returns = [
        ('S', 'Mann-Kendall S statistic.'),
        ('Z', 'Standardized statistic, zero for a constant series.'),
        ('p', 'Two-sided p value under the null hypothesis of no trend.'),
        ('slope', 'Sen slope, in unit per step.'),
        ('lag1', 'Lag-1 autocorrelation of the detrended series.'),
    ],
    example = """
res0 = climet.diagnosis.MannKendallTrend(pre)
res1 = climet.diagnosis.MannKendallTrend(pre, method = 'TFPW')
res2 = climet.diagnosis.MannKendallTrend(pre, method = 'modified')

print('monthly, lag1 = %.4f' % res0.lag1)
print('  None     : S %8.0f  Z %7.4f  p %.4f' % (res0.S, res0.Z, res0.p))
print('  TFPW     : S %8.0f  Z %7.4f  p %.4f' % (res1.S, res1.Z, res1.p))
print('  modified : S %8.0f  Z %7.4f  p %.4f' % (res2.S, res2.Z, res2.p))
print('  slope    : %.6f mm/month' % res0.slope)

yearly = pre.reshape(30, 12).sum(axis = 1)
resy = climet.diagnosis.MannKendallTrend(yearly)
print('annual, lag1 = %.4f' % resy.lag1)
print('  Z %.4f  p %.4f  slope %.4f mm/year' % (resy.Z, resy.p, resy.slope))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'Mann H B. Nonparametric tests against trend[J]. Econometrica, 1945, 13(3): 245-259.',
        'Kendall M G. Rank correlation methods[M]. 4th ed. London: Charles Griffin, 1975.',
        'von Storch H. Misuses of statistical analysis in climate research[M]//Analysis of climate variability. '
        'Berlin: Springer, 1995: 11-26.',
        'Yue S, Wang C Y. The Mann-Kendall test modified by effective sample size to detect trend in serially '
        'correlated hydrological series[J]. Water Resources Management, 2004, 18(3): 201-218.',
    ],
))

PAGES.append(dict(
    module = 'diagnosis', name = 'MultiChangePoint', rel = 'diagnosis/MultiChangePoint',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('diagnosis', 'MultiChangePoint', [
        'data', f'axis = {d("None")}', f'alpha = {d("0.05")}', f'min_size = {d("10")}',
        f'max_segments = {d("None")}']),
    desc = 'Detect multiple change points in a series by binary segmentation, splitting a segment only when '
           'the Pettitt test on it is significant.',
    params = [
        ('Parameters:', [
            ('data', 'array', None, ['Data to be tested.']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('alpha', 'float', '0.05',
             ['Significance level. A segment is split only when the Pettitt test on it gives p &lt; alpha.']),
            ('min_size', 'int', '10',
             ['Minimum length of a segment. A candidate point is rejected when either side is shorter than this, '
              'which is what keeps the recursion from cutting noise into pieces.']),
            ('max_segments', 'int', 'None',
             ['Upper limit of the number of change points. Default(None) means no limit.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
U_{k} &= \sum_{i=1}^{k} \sum_{j=k+1}^{n} \operatorname{sgn}\!\left(x_j - x_i\right), \quad
K = \arg\max_{k} \left|U_{k}\right| \\[4pt]
\text{split }[a,\,b) \text{ at } K \;\Longleftrightarrow\;
p_{\text{Pettitt}}\!\left(x_{a:b}\right) < \alpha \;\wedge\; \min\!\left(K-a,\; b-K\right) \ge m
\end{aligned}
""",
    notes = [
        '<b>U<sub>k</sub></b>: Pettitt statistic of a sub-segment, the Mann-Whitney count of the two sides of '
        'the candidate point k; <b>K</b>: the point that maximizes its absolute value; <b>m</b>: min_size; '
        '<b>&alpha;</b>: the significance level of the split.',
        'The recursion looks at the whole series, splits it at the most significant point, and then repeats on '
        'each half with the same three controls. Splitting stops when no segment has a significant point or when '
        'a candidate is too close to either end.',
        'The method assumes a piecewise constant series, that is, breaks in the mean. A series carrying a '
        'persistent trend has a significant Pettitt point inside almost every segment, so binary segmentation '
        'of it returns a run of spurious change points. Run <b>MannKendallTrend</b> first and treat the segments '
        'with care when a trend is present.',
        '<b>loc</b> values start from 1 and are the position of the last observation of the segment before the '
        'break, which is also where the next segment starts; <b>bounds</b> runs from 0 to the length of the '
        'series and contains those positions, so the segments are bounds[0:1], bounds[1:2], and so on.',
        'The three controls are what make the result reproducible: with a loose alpha or a small min_size the '
        'recursion will happily split an ordinary noisy series into many segments.',
        'For a single series the three fields hold arrays directly; for multidimensional data each element holds '
        'the result of one series.',
    ],
    ret_type = 'namedtuple',
    returns = [
        ('loc', 'Index of the change points, starting from 1, in time order. Each value is the position of the '
                'last observation of the segment before the break, which is also where the next segment starts.'),
        ('p', 'Pettitt p value at each change point.'),
        ('bounds', 'Segment boundaries, from 0 through the length of the series.'),
    ],
    example = """
res = climet.diagnosis.MultiChangePoint(pre, alpha = 0.05, min_size = 24)

print('loc    :', res.loc)
print('p      :', np.round(res.p, 4))
print('bounds :', res.bounds)

i = int(res.loc[0])
print('mean before %s : %.2f mm' % (rows[i - 1]['date'], pre[:i].mean()))
print('mean after  %s : %.2f mm' % (rows[i - 1]['date'], pre[i:res.bounds[2]].mean()))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'Pettitt A N. A non-parametric approach to the change-point problem[J]. Journal of the Royal '
        'Statistical Society: Series C, 1979, 28(2): 126-135.',
        'Scott A J, Knott M. A cluster analysis method for grouping means in the analysis of variance[J]. '
        'Biometrics, 1974, 30(3): 507-512.',
    ],
))

PAGES.append(dict(
    module = 'diagnosis', name = 'PValue', rel = 'diagnosis/PValue',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('diagnosis', 'PValue', [
        'data', f'test = {d(chr(34) + "Pettitt" + chr(34))}', f'axis = {d("None")}',
        f'method = {d(chr(34) + "Q" + chr(34))}', f'n_sim = {d("1000")}', f'seed = {d("None")}']),
    desc = 'Monte-Carlo (permutation) p value for the homogeneity tests, for the cases where the asymptotic '
           'distribution of the statistic should not be trusted.',
    params = [
        ('Parameters:', [
            ('data', 'array', None, ['Data to be tested.']),
        ]),
        ('Optional:', [
            ('test', 'str', "'Pettitt'",
             ['Test to be evaluated. Supported tests include:',
              "'Pettitt', 'SNHT', 'Buishand'."]),
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('method', 'str', "'Q'",
             ['Buishand method, used only when test = Buishand. Supported methods include:',
              "'Q', 'Range', 'LL Ratio', 'U'."]),
            ('n_sim', 'int', '1000', ['Number of permutations.']),
            ('seed', 'int', 'None', ['Random seed for reproducible permutations.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
\hat{p} &= \frac{1 + \#\left\{\, s^{*}_{b} \ge s \,\right\}}{1 + B}, \quad b = 1 \ldots B
\end{aligned}
""",
    notes = [
        '<b>s</b>: statistic observed on the series; <b>s<sup>*</sup><sub>b</sub></b>: the same statistic '
        'recomputed on the b-th random permutation of the same values; <b>B</b>: n_sim. The p value is the '
        'share of permutations that reach the observed statistic, with one added to both counts so that it '
        'never reaches zero.',
        'The null hypothesis is that the series is exchangeable, so the p value assumes no distribution at all. '
        'The statistic is recomputed after shuffling the values, which keeps the marginal distribution intact '
        'and destroys the order.',
        'The permutation destroys serial correlation, so for a strongly autocorrelated series the p value is '
        'anti-conservative: the real series behaves less freely than its permutations. This is the same caveat '
        'as the asymptotic p values of Pettitt and Buishand, only easier to see here.',
        'The statistic and the change point position do not depend on the number of permutations; only the p '
        'value does. Set seed when the value has to be reproducible.',
        'The count uses (1 + hits) / (1 + B) rather than hits / B, which keeps the p value strictly positive so '
        'that it can be used in a log-likelihood or compared with alpha without producing a zero.',
    ],
    ret_type = 'namedtuple',
    returns = [
        ('p', 'Permutation p value.'),
        ('stat', 'Observed statistic.'),
        ('loc', 'Probable change point location index (Start from 1).'),
    ],
    example = """
rp = climet.diagnosis.PValue(pre, test = 'Pettitt', n_sim = 1000, seed = 1)
rb = climet.diagnosis.PValue(pre, test = 'Buishand', method = 'Q', n_sim = 1000, seed = 1)

print('Pettitt  : p %.4f  stat %.1f  loc %d' % (rp.p, rp.stat, rp.loc))
print('Buishand : p %.4f  stat %.4f  loc %d' % (rb.p, rb.stat, rb.loc))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'Pettitt A N. A non-parametric approach to the change-point problem[J]. Journal of the Royal '
        'Statistical Society: Series C, 1979, 28(2): 126-135.',
        'Buishand T A. Some methods for testing the homogeneity of rainfall records[J]. Journal of Hydrology, '
        '1982, 58(1-2): 11-27.',
    ],
))

PAGES.append(dict(
    module = 'diagnosis', name = 'SenSlope', rel = 'diagnosis/SenSlope',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('diagnosis', 'SenSlope', [
        'data', f'axis = {d("None")}', f'confidence = {d("0.95")}']),
    desc = "Sen's slope (Theil-Sen estimator) of a series, with its confidence interval.",
    params = [
        ('Parameters:', [
            ('data', 'array', None, ['Data to be tested.']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
            ('confidence', 'float', '0.95',
             ["Confidence level of the interval, built from the variance of Kendall's S."]),
        ]),
    ],
    formula = r"""
\begin{aligned}
\hat{\beta} &= \operatorname{median}_{1 \le i < j \le n} \frac{x_j - x_i}{j - i}
\end{aligned}
""",
    notes = [
        '<b>&beta;&#770;</b>: median of the n(n &minus; 1)/2 pairwise slopes, in unit per step; the confidence '
        'interval is the corresponding pair of order statistics of those slopes.',
        'The estimator is the median of the pairwise slopes rather than the least squares slope, so a few '
        'outliers cannot move it: this is what makes it the companion of the Mann-Kendall test.',
        'The number of pairwise slopes grows quadratically, so memory grows with the square of the series '
        'length. It is meant for series of a few thousand points at most; for longer ones, decimate or '
        'aggregate first.',
        'The unit follows the step of the series: mm/month for monthly data, mm/year for annual data. A slope '
        'of &minus;0.0357 mm/month is &minus;0.43 mm/year, not &minus;0.0357 mm/year.',
        'Use it together with <b>MannKendallTrend</b>: the slope gives the magnitude of the trend, S and Z give '
        'its significance.',
    ],
    ret_type = 'namedtuple',
    returns = [
        ('slope', 'Median of all pairwise slopes, in unit per step.'),
        ('lower', 'Lower bound of the confidence interval.'),
        ('upper', 'Upper bound of the confidence interval.'),
    ],
    example = """
res = climet.diagnosis.SenSlope(pre, confidence = 0.95)

print('slope : %.6f mm/month' % res.slope)
print('lower : %.6f' % res.lower)
print('upper : %.6f' % res.upper)
print('annually: %.4f mm/year' % (res.slope * 12))
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        "Sen P K. Estimates of the regression coefficient based on Kendall's tau[J]. Journal of the American "
        'Statistical Association, 1968, 63(324): 1379-1389.',
        'Gilbert R O. Statistical methods for environmental pollution monitoring[M]. New York: Van Nostrand '
        'Reinhold, 1987.',
    ],
))

PAGES.append(dict(
    module = 'diagnosis', name = 'LinearTrend', rel = 'diagnosis/LinearTrend',
    file = 'monthly_ERA5_1991-2020.csv', file_desc = MONTHLY_DESC,
    signature = signature('diagnosis', 'LinearTrend', ['data', f'axis = {d("None")}']),
    desc = 'Ordinary least squares trend of a series, with the t statistic and the p value of the slope.',
    params = [
        ('Parameters:', [
            ('data', 'array', None, ['Data to be tested.']),
        ]),
        ('Optional:', [
            ('axis', 'int', 'None',
             ['Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
\hat{\beta} &= \frac{\sum \left(t - \bar{t}\right)\left(x_t - \bar{x}\right)}{\sum \left(t - \bar{t}\right)^2},
\qquad \hat{\alpha} = \bar{x} - \hat{\beta}\,\bar{t} \\[4pt]
t &= \frac{\hat{\beta}}{\operatorname{se}\!\left(\hat{\beta}\right)}, \qquad
p = 2\left(1 - F_{t}\!\left(\left|t\right|;\, n-2\right)\right)
\end{aligned}
""",
    notes = [
        '<b>&beta;&#770;</b>: least squares slope, in unit per step; <b>&alpha;&#770;</b>: intercept of the '
        'fitted line; <b>t</b>: t statistic of the slope; <b>p</b>: two-sided p value under the null hypothesis '
        'of a zero slope.',
        'The p value assumes independent residuals. For a strongly autocorrelated series it is '
        'anti-conservative, the same caveat as any ordinary regression on autocorrelated data: the reported '
        'significance is too optimistic and the standard error too small.',
        'The slope is sensitive to outliers, unlike the Sen slope of <b>SenSlope</b> and the Mann-Kendall test '
        'of <b>MannKendallTrend</b>. Report the three together when the conclusion matters: agreement between '
        'them is a much stronger statement than any one of them alone.',
    ],
    ret_type = 'namedtuple',
    returns = [
        ('slope', 'Least squares slope, in unit per step.'),
        ('intercept', 'Intercept of the fitted line.'),
        ('t', 't statistic of the slope.'),
        ('p', 'Two-sided p value under the null hypothesis of a zero slope.'),
    ],
    example = """
res = climet.diagnosis.LinearTrend(pre)

print('slope     : %.6f mm/month' % res.slope)
print('intercept : %.4f mm' % res.intercept)
print('t         : %.4f' % res.t)
print('p         : %.2e' % res.p)
""",
    load = LOAD_MONTHLY + MONTHLY_FIELDS,
    refs = [
        'Wilks D S. Statistical methods in the atmospheric sciences[M]. 3rd ed. Oxford: Academic Press, 2011.',
    ],
))

# ------------------------------------------------------------------ et0 ----

PAGES.append(dict(
    module = 'et0', name = 'PriestleyTaylor', rel = 'et0/PriestleyTaylor',
    file = 'daily_ERA5_1991-2020.csv', file_desc = DAILY_DESC,
    signature = signature('et0', 'PriestleyTaylor', [
        'prs', 'tmax', 'tmin', 'ssh', 'lat', 'Day', 'ele', f'rhu = {d("None")}', f'alpha = {d("1.26")}']),
    desc = 'Priestley-Taylor reference evapotranspiration: the radiation term of Penman-Monteith with an '
           'empirical multiplier in place of the aerodynamic term.',
    params = [
        ('Parameters:', [
            ('prs', 'array', None, ['Atmospheric pressure (hPa), same shape as tmax.']),
            ('tmax', 'array', None, ['Daily maximum temperature (&deg;C).']),
            ('tmin', 'array', None, ['Daily minimum temperature (&deg;C).']),
            ('ssh', 'array', None, ['Daily sunshine duration (hour).']),
            ('lat', 'float||array', 'None', ['Latitude of the site (&deg;), in decimal degrees.']),
            ('Day', 'array', None, ['Day of year (1&ndash;366).']),
            ('ele', 'float||array', 'None', ['Elevation of the site (m).']),
        ]),
        ('Optional:', [
            ('rhu', 'array', 'None',
             ['Relative humidity (%). Default(None) estimates the vapour pressure from tmin, as FAO-56 does '
              'when humidity is missing.']),
            ('alpha', 'float', '1.26',
             ['Empirical multiplier of the radiation term. 1.26 is the original Priestley-Taylor value for '
              'well-watered surfaces.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
ET_0 &= \alpha \, \frac{\Delta}{\Delta + \gamma}\, R_n \times 0.408 \\[4pt]
R_n &= R_{ns} - R_{nl}, \qquad \gamma = \frac{c_p\,p}{\varepsilon\,\lambda}
\end{aligned}
""",
    notes = [
        '<b>&Delta;</b>: slope of the saturation vapour pressure curve at the mean temperature '
        '(kPa/&deg;C); <b>&gamma;</b>: psychrometric constant (kPa/&deg;C); <b>R<sub>n</sub></b>: net radiation '
        '(MJ m<sup>-2</sup> d<sup>-1</sup>); <b>&alpha;</b>: the empirical multiplier; <b>ET<sub>0</sub></b> in mm/day.',
        'There is no aerodynamic term. The method assumes the surface is well watered and that the air is close '
        'to saturation, so the multiplier replaces the whole drying power of the air.',
        'This is why the index behaves differently from Penman-Monteith in winter: the radiative term alone is '
        'small then, while Penman-Monteith still carries an aerodynamic demand. In the example the July values '
        'of the two methods are nearly identical and January is far lower.',
        'When R<sub>n</sub> is negative the formula returns a negative value; it is not clipped to zero, in '
        'keeping with the formula as published. A negative daily value means the surface would gain energy from '
        'the atmosphere rather than lose it, and it should be read as "no evaporative demand" when the series '
        'is aggregated. The number of such days is printed in the example.',
        'With rhu = None the vapour pressure is estimated from tmin, following FAO-56. Supplying measured '
        'humidity makes R<sub>nl</sub> and therefore R<sub>n</sub> smaller in dry air, which lowers ET<sub>0</sub> '
        'further in winter.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
prs = np.array([float(r['pres']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

import datetime
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0 = climet.et0.PriestleyTaylor(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)

print('shape       :', et0.shape)
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
print('July mean   : %.4f mm/day' % et0[181:212].mean())
print('days < 0    : %d' % (et0 < 0).sum())
""",
    load = LOAD_DAILY,
    refs = [
        'Priestley C H B, Taylor R J. On the assessment of surface heat flux and evaporation using large-scale '
        'parameters[J]. Monthly Weather Review, 1972, 100(2): 81-92.',
        'Allen R G, Pereira L S, Raes D, et al. Crop evapotranspiration: guidelines for computing crop water '
        'requirements[R]. FAO Irrigation and Drainage Paper 56, Rome: FAO, 1998.',
    ],
))

PAGES.append(dict(
    module = 'et0', name = 'Makkink', rel = 'et0/Makkink',
    file = 'daily_ERA5_1991-2020.csv', file_desc = DAILY_DESC,
    signature = signature('et0', 'Makkink', [
        'prs', 'tmax', 'tmin', 'ssh', 'lat', 'Day', 'ele', f'a = {d("0.61")}', f'b = {d("0.12")}']),
    desc = 'Makkink reference evapotranspiration: a radiation-based equilibrium method that uses incoming '
           'solar radiation instead of net radiation.',
    params = [
        ('Parameters:', [
            ('prs', 'array', None, ['Atmospheric pressure (hPa), same shape as tmax.']),
            ('tmax', 'array', None, ['Daily maximum temperature (&deg;C).']),
            ('tmin', 'array', None, ['Daily minimum temperature (&deg;C).']),
            ('ssh', 'array', None, ['Daily sunshine duration (hour).']),
            ('lat', 'float||array', 'None', ['Latitude of the site (&deg;), in decimal degrees.']),
            ('Day', 'array', None, ['Day of year (1&ndash;366).']),
            ('ele', 'float||array', 'None', ['Elevation of the site (m).']),
        ]),
        ('Optional:', [
            ('a', 'float', '0.61', ['Coefficient of the radiation term. Must be positive.']),
            ('b', 'float', '0.12', ['Constant term (mm/day), subtracted from the radiation term.']),
        ]),
    ],
    formula = r"""
\begin{aligned}
ET_0 &= a \, \frac{\Delta}{\Delta + \gamma}\, R_s \times 0.408 - b
\end{aligned}
""",
    notes = [
        '<b>&Delta;</b>: slope of the saturation vapour pressure curve (kPa/&deg;C); <b>&gamma;</b>: '
        'psychrometric constant (kPa/&deg;C); <b>R<sub>s</sub></b>: incoming solar radiation '
        '(MJ m<sup>-2</sup> d<sup>-1</sup>); <b>a</b>, <b>b</b>: the coefficients; <b>ET<sub>0</sub></b> in mm/day.',
        'The incoming shortwave radiation replaces the net radiation of Priestley-Taylor, so the long-wave loss '
        'is not modelled separately: it is absorbed into the two coefficients. The default a = 0.61 and '
        'b = 0.12 come from the original calibration on Dutch grass under cool humid conditions.',
        'The subtractive term b is a constant in mm/day, not a fraction, which is why the method cannot produce '
        'a negative value unless the radiation term is very small: with these coefficients the series stays '
        'positive all year, unlike Priestley-Taylor.',
        'Because the coefficients are local, the method is best used where it was calibrated, or after '
        'recalibrating a and b against lysimeter or Penman-Monteith values for the target climate. Under '
        'conditions far from the calibration site it tends to overestimate in humid climates and underestimate '
        'in arid ones.',
    ],
    ret_type = 'array',
    returns = None,
    example = """
prs = np.array([float(r['pres']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

import datetime
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0 = climet.et0.Makkink(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)

print('shape       :', et0.shape)
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
print('July mean   : %.4f mm/day' % et0[181:212].mean())
print('days < 0    : %d' % (et0 < 0).sum())
""",
    load = LOAD_DAILY,
    refs = [
        'Makkink G F. Testing the Penman formula by means of lysimeters[J]. Journal of the Institution of Water '
        'Engineers, 1957, 11(3): 277-288.',
        'Xu C Y, Singh V P. Evaluation of three complementary relationship evapotranspiration models by water '
        'balance approach to estimate actual regional evapotranspiration in different climatic regions[J]. '
        'Journal of Hydrology, 2005, 308(1-4): 105-121.',
    ],
))


def run(cfg):

    script = os.path.join(WORK, '_page.py')

    with open(script, 'w', encoding = 'utf-8') as f:
        f.write(HEAD + cfg['load'] + textwrap.dedent(cfg['example']))

    p = subprocess.run([PY, '-u', script], cwd = WORK, capture_output = True,
                       text = True, timeout = 900)

    if p.returncode != 0:
        raise RuntimeError(cfg['name'] + '\n' + (p.stderr or '').strip()[-1500:])

    return p.stdout


if __name__ == '__main__':

    WORK = tempfile.mkdtemp(prefix = 'climetpages_')
    os.makedirs(os.path.join(WORK, 'data'), exist_ok = True)

    for _f in ('monthly_ERA5_1991-2020.csv', 'daily_ERA5_1991-2020.csv'):
        with open(os.path.join(DATADIR, _f), 'rb') as a, open(os.path.join(WORK, 'data', _f), 'wb') as b:
            b.write(a.read())

    only = sys.argv[1] if len(sys.argv) > 1 else None

    for cfg in PAGES:
        if only and only.lower() not in cfg['name'].lower():
            continue

        stdout = run(cfg)
        target = os.path.join(DOCROOT, cfg['rel'].replace('/', os.sep) + '.md')
        os.makedirs(os.path.dirname(target), exist_ok = True)

        with open(target, 'w', encoding = 'utf-8', newline = '\n') as f:
            f.write(page(cfg, stdout))

        print('=' * 10, cfg['name'], '->', target)
        print(stdout.rstrip('\n'))
