# -*- coding: utf-8 -*-
"""carto 外观类页生成：每个指北针 / 比例尺类一页，完整参数清单与图都在类页上。"""
import contextlib
import io
import os
import textwrap

import matplotlib
matplotlib.use('Agg')

import gma  # noqa: F401
import matplotlib.pyplot as plt

from gma.carto import inres

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs',
                    'UserGuide', 'carto', 'appearance')
DOCS = os.path.normpath(DOCS)

DATE = '2026-12-21'

## 共用参数：(名字, 类型, 默认值, 说明)
TEXTS = ('texts', 'str or list', "'N'",
         'The direction text. Only the first item is used when a list is given.')
TEXTS4 = ('texts', 'list of four str', "['N', 'W', 'S', 'E']",
          'The four labels, in the order north, west, south and east.')
POLY_SIZE = ('poly_size', 'float', '2.5',
             'The width of the arrow head, as a multiple of the text width.')
PAD_C = ('pad', 'float or list', '0.2',
         'The gap between the text and the shape, then between the other texts.')
UNIT = ('unit', 'str', "'km'",
        'The distance unit of the bar. It is drawn at the right end, and it also '
        'decides how the bar length is measured on the map frame.')
DECIMALS = ('decimals', 'int', '1', 'The decimals of the labels.')
PAD_S = ('pad', 'float or list', '0.02',
         'The gap between the ticks and their labels, then between the bar and the '
         'unit.')
LENGTH = ('length', 'float', '0.3', 'The bar length, as a fraction of the map frame '
                                   'width.')
DIVISIONS = ('divisions', 'int', '4', 'The number of divisions of the bar.')
NUMBERS = ('numbers', 'str', "'divisions'",
           "The labels to show, one of 'divisions', 'ends' and 'none'.")
LABELS = ('labels', 'str', "'above'",
          "The side of the labels, one of 'above' and 'below'.")
KWARGS = ('**kwargs', None, None,
          'Other parameters passed to TextStyles, such as family, size and color.')

SUB2 = ('subdivisions', 'int', '2',
        'The cells the first division is split into, 0 keeps it undivided. Only the '
        'first division is ever subdivided, as in most printed maps.')
SUB0 = ('subdivisions', 'int', '0',
        'The cells the first division is split into, 0 keeps it undivided.')

HEIGHT = ('height', 'float', '0.12', 'The bar height, as a fraction of the bar length.')
COLORS = ('colors', 'tuple of two str', "('black', 'white')",
          'The fill colors, the first one is used by the first cell.')

COMMON_C = [TEXTS, POLY_SIZE, PAD_C]
COMMON_S = [UNIT, DECIMALS, PAD_S, LENGTH]

PAGES = [
    dict(cls = 'CompassArrow', catalog = 'Composs', member = 'Arrow',
         img = 'compass_arrow.png',
         brief = ['A two-tone north arrow: black on one side, white on the other.',
                  'It is the default compass of a map frame.'],
         params = COMMON_C + [KWARGS], kwargs = None),
    dict(cls = 'CompassStar', catalog = 'Composs', member = 'Star',
         img = 'compass_star.png',
         brief = ['A four point star, one half of every point black and the other white.'],
         params = COMMON_C + [KWARGS], kwargs = None),
    dict(cls = 'CompassRose', catalog = 'Composs', member = 'Rose',
         img = 'compass_rose.png',
         brief = ['An eight point rose labelled N, W, S and E, four arms black and four '
                  'white.'],
         params = [TEXTS4, POLY_SIZE, PAD_C, KWARGS], kwargs = None),
    dict(cls = 'CompassCross', catalog = 'Composs', member = 'Cross',
         img = 'compass_cross.png',
         brief = ['Four arrowheads pointing outward, kept apart from the centre by a gap.',
                  'The gap leaves a white cross in the middle.'],
         params = COMMON_C + [KWARGS], kwargs = None),
    dict(cls = 'CompassNeedle', catalog = 'Composs', member = 'Needle',
         img = 'compass_needle.png',
         brief = ['A magnetic needle, black in the north half, with a cross bar at its '
                  'waist.'],
         params = COMMON_C + [KWARGS], kwargs = None),
    dict(cls = 'CompassChevron', catalog = 'Composs', member = 'Chevron',
         img = 'compass_chevron.png',
         brief = ['A dart shaped arrow, with a V notch cut into its base.'],
         params = COMMON_C + [KWARGS], kwargs = None),
    dict(cls = 'CompassBullseye', catalog = 'Composs', member = 'Bullseye',
         img = 'compass_bullseye.png',
         brief = ['Two concentric rings, drawn as outlines, around a solid arrow.'],
         params = COMMON_C + [
             ('rings', 'tuple of two float', '(1.0, 0.72)',
              'The radii of the two rings, as multiples of the outer radius.'),
             KWARGS],
         kwargs = "{'rings': (1.0, 0.6)}"),
    dict(cls = 'CompassDial', catalog = 'Composs', member = 'Dial',
         img = 'compass_dial.png',
         brief = ['A thin rim with inward ticks, and a solid arrow in the middle.',
                  "The rim and the arrow form the group 'base', the ticks the group "
                  "'mark', so a tick can be styled apart from the dial."],
         params = COMMON_C + [
             ('ticks', 'int', '12',
              'The number of ticks on the rim. It has to be a multiple of 4, so the '
              'four cardinal ticks are always drawn.'),
             ('tick_size', 'float', '0.18',
              'The length of a tick, as a fraction of the radius. The cardinal ticks '
              'are a third longer.'),
             KWARGS],
         kwargs = "{'ticks': 16}"),
    dict(cls = 'ScaleBarTicks', catalog = 'ScaleBar', member = 'Ticks',
         img = 'scalebar_ticks.png', wide = True,
         brief = ['A scale line with a few ticks on the ends and in between.'],
         params = COMMON_S + [
             ('spindle', 'float or list', '0.5',
              'The positions of the main ticks, as fractions of the bar length. The two '
              'ends are always ticked, so 0.5 makes a three step bar.'),
             ('height', 'float', '0.12',
              'The tick height, as a fraction of the bar length.'),
             ('minor_ticks', 'dict', "{'position': [0.25, 0.75], 'height': 0.08}",
              'The positions and the height of the minor ticks. The height is again a '
              'fraction of the bar length, and an empty position list drops the minor '
              'ticks.'),
             KWARGS],
         kwargs = "{'spindle': [0.25, 0.75]}"),
    dict(cls = 'ScaleBarAlternating', catalog = 'ScaleBar', member = 'Alternating',
         img = 'scalebar_alternating.png', wide = True,
         brief = ['A bar of alternating blocks, the first division subdivided.'],
         params = COMMON_S + [HEIGHT, DIVISIONS, SUB2, COLORS, NUMBERS, LABELS, KWARGS],
         kwargs = "{'divisions': 5}"),
    dict(cls = 'ScaleBarDoubleAlternating', catalog = 'ScaleBar',
         member = 'DoubleAlternating', img = 'scalebar_doublealternating.png',
         wide = True,
         brief = ['Two rows of alternating blocks, the second row in reverse colors.'],
         params = COMMON_S + [
             ('height', 'float', '0.12',
              'The total height of the two rows, as a fraction of the bar length.'),
             DIVISIONS, SUB2,
             ('colors', 'tuple of two str', "('black', 'white')",
              'The fill colors of the two rows, the upper row starts with the first '
              'one.'),
             NUMBERS, LABELS, KWARGS],
         kwargs = None),
    dict(cls = 'ScaleBarHollow', catalog = 'ScaleBar', member = 'Hollow',
         img = 'scalebar_hollow.png', wide = True,
         brief = ['An outlined bar with no fill, divided at the main divisions.'],
         params = COMMON_S + [
             HEIGHT, DIVISIONS, SUB0,
             ('colors', 'tuple of two str', "('white', 'white')",
              'The fill colors. Both are white, so only the outline shows.'),
             NUMBERS, LABELS, KWARGS],
         kwargs = None),
    dict(cls = 'ScaleBarStepped', catalog = 'ScaleBar', member = 'Stepped',
         img = 'scalebar_stepped.png', wide = True,
         brief = ['A folded line that steps between the full and half bar height.'],
         params = COMMON_S + [
             ('height', 'float', '0.12',
              'The height of the tall cells, as a fraction of the bar length.'),
             ('step', 'float', '0.5',
              'The height of the lowered cells, as a fraction of the bar height.'),
             DIVISIONS, SUB0, COLORS, NUMBERS, LABELS, KWARGS],
         kwargs = "{'step': 0.6}"),
    dict(cls = 'ScaleBarDivision', catalog = 'ScaleBar', member = 'Division',
         img = 'scalebar_division.png', wide = True,
         brief = ['A single line with marks, the first division subdivided.'],
         params = COMMON_S + [
             ('height', 'float', '0.12',
              'The mark height, as a fraction of the bar length.'),
             DIVISIONS, SUB2,
             ('marks', 'dict', "{'division': 1.0, 'subdivision': 0.6}",
              'The mark heights of the main divisions and of the subdivisions, as '
              'fractions of the bar height.'),
             ('midpoint', 'bool', 'False',
              'Whether to draw one extra short mark at the middle of the first '
              'division.'),
             NUMBERS, LABELS, KWARGS],
         kwargs = "{'midpoint': True}"),
    dict(cls = 'ScaleBarDoubleDivision', catalog = 'ScaleBar',
         member = 'DoubleDivision', img = 'scalebar_doubledivision.png', wide = True,
         brief = ['Two parallel lines with the marks drawn between them.'],
         params = COMMON_S + [
             ('height', 'float', '0.08',
              'The gap between the two lines, as a fraction of the bar length.'),
             DIVISIONS, SUB0,
             ('marks', 'dict', "{'division': 1.0, 'subdivision': 0.5}",
              'The mark heights of the main divisions and of the subdivisions, as '
              'fractions of the gap between the lines.'),
             NUMBERS, LABELS, KWARGS],
         kwargs = None),
]


def wrap(text, width = 86):
    '''按文档页的折行宽度切分一句说明。'''

    lines = textwrap.wrap(text, width)

    return lines


def code_block(code):
    '''执行示例代码并取回真实输出，保证站点与实现一致。'''

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    plt.close('all')

    out = buf.getvalue()

    return out


def param_html(name, ptype, default, desc):
    '''一段参数说明，标题行加缩进描述。'''

    if ptype is None:
        head = f'<p style="margin-left: 2em;"><b>{name}</b>: </p>'
    else:
        head = (f'<p style="margin-left: 2em;"><b>{name}</b> = '
                f'<code style="text-indent: 0em;">{ptype}</code>. '
                f'<span style="color:#48566B;"> Default {default}</span>. </p>')

    lines = [head]
    for line in wrap(desc):
        lines.append(f'<p style="margin-left: 4em;">{line}</p>')

    return lines


def page_md(page):
    '''生成一个外观类页的 markdown。'''

    cls = page['cls']
    member = page['member']
    catalog = page['catalog']
    width = 300 if page.get('wide') else 150

    code = ('from gma.carto import inres\n'
            'from gma.carto.plot import MapFrame\n'
            '\n'
            'mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])\n')
    if page['kwargs']:
        code += (f"ma = mf.add_appearance(inres.{catalog}.{member}, "
                 f"app_kwargs = {page['kwargs']})\n")
    else:
        code += f'ma = mf.add_appearance(inres.{catalog}.{member})\n'
    code += 'print(ma)\n'

    out = code_block(code)

    body = [f'---\ntitle: {cls}\ndate: {DATE}\n---\n', '']

    head = (f'<p style="font-size: 120%;font-weight: bold;">'
            f'gma.carto.appearance.{cls}</p>'
            f'<span style="background-color:#EFF0FC;display: block;line-height:1.6;'
            f'border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] '
            f'</span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">'
            f'{cls}</span></span>')
    body.append(head)
    body.append('')
    body.append(f'<p><img src="/img/carto/{page["img"]}" width="{width}"></p>')

    for line in page['brief']:
        for sub in wrap(line):
            body.append(f'<p>{sub}</p>')

    body.append('')
    body.append('<p>The full parameter set this member takes, with the defaults of</p>')
    body.append('<p>the member:</p>')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Parameters:</p>')

    for name, ptype, default, desc in page['params']:
        body += param_html(name, ptype, default, desc)

    body.append('')
    body.append('## Example')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Example:</p>')
    body.append('')
    body.append('```python')
    body.append(code.rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('```text')
    body.append(out.rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('## Related')
    body.append('')
    body.extend([
        f'<p><a href="./{catalog}.html">{catalog}</a>: the catalog every built-in',
        f'<p>member sits in. <a href="./Appearance.html">Appearance</a>: the contract',
        f'<p>behind every appearance. '
        f'<a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>:',
        '<p>where an appearance is placed.</p>',
        '',
    ])

    md = '\n'.join(body)

    return md


def catalog_md(catalog, rows, example_code, custom = None):
    '''生成名表页：成员图 + 链接，参数交给各类页。'''

    cfg = {
        'Composs': ('compass',
                    'Catalog of the built-in compass appearances. Every member is an '
                    'appearance class, so give the member itself (not an instance) to '
                    '<code>MapFrame.add_appearance</code>, or pass the extra parameters '
                    'through <code>app_kwargs</code> of that method.'),
        'ScaleBar': ('scale bar',
                     'Catalog of the built-in scale bar appearances. Every member is an '
                     'appearance class, so give the member itself (not an instance) to '
                     '<code>MapFrame.add_appearance</code>, or pass the extra parameters '
                     'through <code>app_kwargs</code> of that method.'),
    }[catalog]

    body = [f'---\ntitle: {catalog}\ndate: {DATE}\n---\n', '']
    body.append(f'<p style="font-size: 120%;font-weight: bold;">'
                f'gma.carto.inres.{catalog}</p>'
                f'<span style="background-color:#EFF0FC;display: block;'
                f'line-height:1.6;border-radius: 0.3rem;">'
                f'<span style="color: gray;font-size:90%;">[instance] </span>'
                f'<span style="color: #616AE5; font-weight: bold;font-size: 150%;">'
                f'{catalog}</span></span>')
    body.append('')
    for line in wrap(cfg[1]):
        body.append(f'<p>{line}</p>')
    body.append('<p>Main entry: <code>from gma.carto import inres</code>.</p>')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Members:</p>')
    body.append('')
    body.append('|Style|Shape|')
    body.append('|---|---|')
    for member, cls, img, desc, wide in rows:
        w = 300 if wide else 90
        body.append(
            f'|<a href="./{cls}.html"><img src="/img/carto/{img}" width="{w}">'
            f'<br><strong>{member}</strong></a>|{desc}|')
    body.append('')
    body.append('<p>Each picture is the real output of the member with its default</p>')
    body.append('<p>parameters. A member documents the whole parameter set it takes,</p>')
    body.append('<p>with its own defaults, on its own page.</p>')
    body.append('')
    body.append('## Example')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Example:</p>')
    body.append('')
    body.append('```python')
    body.append(example_code.rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('```text')
    body.append(code_block(example_code).rstrip('\n'))
    body.append('```')
    body.append('')

    if custom:
        body.append('## Custom')
        body.append('')
        for line in custom:
            body.append(f'<p>{line}</p>')
        body.append('')

    body.append('## Related')
    body.append('')
    body.append('<p><a href="./Appearance.html">Appearance</a>: the contract behind every')
    body.append('<p>appearance, and how to register one of your own.')
    body.append('<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an')
    body.append('<p>appearance is placed.</p>')
    body.append('')

    md = '\n'.join(body)

    return md


for page in PAGES:
    path = os.path.join(DOCS, f'{page["cls"]}.md')
    with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
        f.write(page_md(page))
    print('wrote', path)

ROWS = {}
for page in PAGES:
    desc = page['brief'][0]
    ROWS.setdefault(page['catalog'], []).append(
        (page['member'], page['cls'], page['img'], desc, page.get('wide', False)))

ORDER = {'Composs': ['Arrow', 'Bullseye', 'Chevron', 'Cross', 'Dial', 'Needle', 'Rose',
                     'Star'],
         'ScaleBar': ['Ticks', 'Alternating', 'DoubleAlternating', 'Hollow', 'Stepped',
                      'Division', 'DoubleDivision']}

EXAMPLE_COMPASS = '''from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Arrow)
mb = mf.add_appearance(inres.Composs.Dial, loc = (0.7, 0),
                       app_kwargs = {'ticks': 16})
print(ma)
print(mb)
'''

EXAMPLE_SCALEBAR = '''from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.ScaleBar.Alternating, loc = (0.04, 0.08),
                       app_kwargs = {'divisions': 5})
mb = mf.add_appearance(inres.ScaleBar.DoubleDivision, loc = (0.04, 0.02))
print(ma)
print(mb)
'''

CUSTOM = ['Subclass <code>MapAppearanceBase</code> and register the class, see',
          '<a href="./Appearance.html">Appearance</a> for the full contract and a worked',
          'example of a hand made compass.']

for catalog, order in ORDER.items():
    rows = sorted(ROWS[catalog], key = lambda r: order.index(r[0]))
    if catalog == 'Composs':
        md = catalog_md(catalog, rows, EXAMPLE_COMPASS, CUSTOM)
    else:
        md = catalog_md(catalog, rows, EXAMPLE_SCALEBAR, None)
    path = os.path.join(DOCS, f'{catalog}.md')
    with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
        f.write(md)
    print('wrote', path)
