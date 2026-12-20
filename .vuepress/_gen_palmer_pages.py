# -*- coding: utf-8 -*-
'''生成 Palmers / scPDSI 两个缺失的 climet 页面（与 _gen_climet_pages.py 同一版式）。

Example 段由 _fill_examples.py 后续统一回填，这里先写一份可用的初稿。
'''
import io
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                    'docs', 'UserGuide', 'climet', 'index')

HEAD = """---
title: {name}
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.index.{name}</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">{name}</span><span style="font-style: italic; color: black;font-size: 120%;">({args}):</span></span>

<p>{desc}</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
"""

OPT_HEAD = '\n<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>\n'
FORMULA_HEAD = ('\n## Formula\n\n'
                '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>\n\n')
NOTE_HEAD = '\n<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>\n'
RET_HEAD = '\n<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>\n'
REF_HEAD = '\n<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>\n'


def req(name, typ, text):
    return ('<p style="margin-left: 2em;"><b>%s</b>: '
            '<code style="text-indent: 0em;">%s</code>. </p>\n'
            '<p style="margin-left: 4em;">%s</p>\n' % (name, typ, text))


def opt(name, typ, default, text):
    return ('<p style="margin-left: 2em;"><b>%s </b> = '
            '<code style="text-indent: 0em;">%s</code>. '
            '<span style="color:#48566B;"> Default %s</span>. </p>\n'
            '<p style="margin-left: 4em;">%s</p>\n' % (name, typ, default, text))


def note(text):
    return '<p style="margin-left: 2em;">%s</p>\n' % text


def ref(text):
    return '<p style="text-indent: 2em;">%s</p>\n' % text


def example_block(code, out):
    return ('\n## Example\n\n'
            '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>\n\n'
            '```python\n' + code + '\n```\n\n```text\n' + out + '\n```\n')


ARGS = ('pre, pet, awc, axis = <span style="color:#48566B">None</span>, '
        'calibration = <span style="color:#48566B">None</span>')

# ------------------------------------------------------------------ Palmers --
palmers = HEAD.format(name='Palmers', args=ARGS,
                      desc='Calculate the four Palmer indices in one pass.')
palmers += req('pre', 'array', 'Monthly precipitation (mm).')
palmers += req('pet', 'array', 'Monthly potential evapotranspiration (mm).')
palmers += req('awc', 'float||array', 'Available water capacity of the soil (mm).')
palmers += OPT_HEAD
palmers += opt('axis', 'int', 'None',
               'Calculation axis. If not set (None), the time axis is the first axis.')
palmers += opt('calibration', 'list||slice||None', 'None',
               'Calibration period, as a pair of whole-year indices on the folded year axis, '
               'both inclusive. Default(None) using all data. For example: '
               '<code style="text-indent: 0em;">calibration = [0, 29]</code> fits the '
               'coefficients on the first 30 years.')
palmers += FORMULA_HEAD
palmers += ('$$\n\\begin{aligned}\n'
            'Z_i &= K_i\\left(P_i - \\hat{P}_i\\right) \\\\[4pt]\n'
            'X_i &= 0.897\\,X_{i-1} + \\frac{Z_i}{3}\n'
            '\\end{aligned}\n$$\n')
palmers += NOTE_HEAD
palmers += note('<b>Z<sub>i</sub></b>: monthly moisture anomaly, the departure of a single '
                'month from the CAFEC value <b>P&#770;<sub>i</sub></b> scaled by the climatic '
                'coefficient <b>K<sub>i</sub></b>; <b>X<sub>i</sub></b>: the state line the '
                'recursion carries from month to month.')
palmers += note('The four fields are not four spellings of one number. PDSI, PHDI and PMDI are '
                'three state lines read off one recursion pass, and Z is that pass input, so the '
                'family comes out of a single build of the water balance, the CAFEC coefficients '
                'and the Z series. Ask for the whole namedtuple rather than reaching for one '
                'field at a time.')
palmers += note('<b>PDSI</b> answers how far the current spell has run and turns within a month '
                'or two of a dry spell starting. <b>PHDI</b> keeps the wet periods in the '
                'accounting instead of closing a spell at the first surplus, so it lags the '
                'recovery PDSI shows; read it for streamflow, reservoir or groundwater '
                'questions. <b>PMDI</b> reads PDSI while a spell is changing direction and PHDI '
                'otherwise, taking out the jump the other two show at a turn.')
palmers += note('scPDSI is not among the fields; it calibrates its own duration factors on the '
                'calibration period, which is a separate pass, see <b>scPDSI</b>.')
palmers += RET_HEAD
palmers += ('<p style="margin-left: 2em;"><b>Type</b>: '
            '<code style="text-indent: 0em;">namedtuple</code>, with the fields '
            '<code style="text-indent: 0em;">PDSI</code>, '
            '<code style="text-indent: 0em;">PHDI</code>, '
            '<code style="text-indent: 0em;">PMDI</code> and '
            '<code style="text-indent: 0em;">Z</code> (all array). </p>\n')
palmers += REF_HEAD
palmers += ref('Palmer W C. Meteorological drought[R]. Washington D C: US Department of '
               'Commerce, Weather Bureau, 1965.')
palmers += example_block(
    "from gma import sample_data\n"
    "from gma.climet import index\n"
    "\n"
    "d = sample_data.get('monthly')\n"
    "pre = d.data['pr']\n"
    "pet = d.data['et0_fao']\n"
    "p = index.Palmers(pre, pet, awc = 60)\n"
    "print(p.PDSI.round(2)[:6])\n"
    "print('min %.2f  max %.2f' % (p.PDSI.min(), p.PDSI.max()))",
    '[1.   1.87 2.72 2.2  3.83 3.63]\nmin -4.12  max 5.70')

# ------------------------------------------------------------------- scPDSI --
scpdsi = HEAD.format(name='scPDSI', args=ARGS,
                     desc='Calculate the self-calibrating Palmer Drought Severity Index.')
scpdsi += req('pre', 'array', 'Monthly precipitation (mm).')
scpdsi += req('pet', 'array', 'Monthly potential evapotranspiration (mm).')
scpdsi += req('awc', 'float||array', 'Available water capacity of the soil (mm).')
scpdsi += OPT_HEAD
scpdsi += opt('axis', 'int', 'None',
              'Calculation axis. If not set (None), the time axis is the first axis.')
scpdsi += opt('calibration', 'list||slice||None', 'None',
              'Calibration period, as a pair of whole-year indices on the folded year axis, '
              'both inclusive. Default(None) using all data. The duration factors are fitted '
              'and the index is anchored on this period, so it must end on December.')
scpdsi += FORMULA_HEAD
scpdsi += ('$$\n\\begin{aligned}\n'
           'Z_i &= K_i\\left(P_i - \\hat{P}_i\\right) \\\\[4pt]\n'
           'X_i &= p\\,X_{i-1} + q\\,Z_i\n'
           '\\end{aligned}\n$$\n')
scpdsi += NOTE_HEAD
scpdsi += note('<b>Z<sub>i</sub></b>: monthly moisture anomaly; <b>X<sub>i</sub></b>: the index '
               'state line; <b>p</b>, <b>q</b>: duration factors fitted on the calibration '
               'period.')
scpdsi += note('Palmer fixed the two coefficients at 0.897 and 1/3, which makes the index '
               'mean-preserving over a calibration that suits the climate it was built on. '
               'Wells et al. instead fit <b>p</b> and <b>q</b> on the calibration period so that '
               'the index spans the same range in any climate, which is what makes values from '
               'different regions comparable.')
scpdsi += note('Because the factors are fitted on the calibration period, they change with the '
               'series and the period. A period that ends in December keeps the monthly water '
               'balance on whole years.')
scpdsi += RET_HEAD
scpdsi += ('<p style="margin-left: 2em;"><b>Type</b>: '
           '<code style="text-indent: 0em;">array</code>. </p>\n')
scpdsi += REF_HEAD
scpdsi += ref('Wells N, Goddard S, Hayes M J. A self-calibrating Palmer Drought Severity '
              'Index[J]. Journal of Climate, 2004, 17(12): 2335-2351.')
scpdsi += example_block(
    "from gma import sample_data\n"
    "from gma.climet import index\n"
    "\n"
    "d = sample_data.get('monthly')\n"
    "pre = d.data['pr']\n"
    "pet = d.data['et0_fao']\n"
    "sc = index.scPDSI(pre, pet, awc = 60)\n"
    "print(sc.round(2)[:6])\n"
    "print('mean %.2f' % sc.mean())",
    '[0.65 1.25 1.86 1.61 2.73 2.72]\nmean -0.38')

for name, text in (('Palmers', palmers), ('scPDSI', scpdsi)):
    path = os.path.join(ROOT, name + '.md')
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written', path, len(text))
