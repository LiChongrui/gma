# -*- coding: utf-8 -*-
"""carto 外观类页生成：内容取自 docstring 与真实签名，不再另抄一份。"""
import contextlib
import inspect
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

PAGES = [
    ('CompassArrow', 'Composs', 'Arrow', 'compass_arrow.png', None),
    ('CompassStar', 'Composs', 'Star', 'compass_star.png', None),
    ('CompassRose', 'Composs', 'Rose', 'compass_rose.png', None),
    ('CompassCross', 'Composs', 'Cross', 'compass_cross.png', None),
    ('CompassNeedle', 'Composs', 'Needle', 'compass_needle.png', None),
    ('CompassChevron', 'Composs', 'Chevron', 'compass_chevron.png', None),
    ('CompassBullseye', 'Composs', 'Bullseye', 'compass_bullseye.png',
     "{'rings': (1.0, 0.6)}"),
    ('CompassDial', 'Composs', 'Dial', 'compass_dial.png', "{'ticks': 16}"),
    ('ScaleBarTicks', 'ScaleBar', 'Ticks', 'scalebar_ticks.png',
     "{'spindle': [0.25, 0.75]}"),
    ('ScaleBarAlternating', 'ScaleBar', 'Alternating', 'scalebar_alternating.png',
     "{'divisions': 5}"),
    ('ScaleBarDoubleAlternating', 'ScaleBar', 'DoubleAlternating',
     'scalebar_doublealternating.png', None),
    ('ScaleBarHollow', 'ScaleBar', 'Hollow', 'scalebar_hollow.png', None),
    ('ScaleBarStepped', 'ScaleBar', 'Stepped', 'scalebar_stepped.png',
     "{'step': 0.6}"),
    ('ScaleBarDivision', 'ScaleBar', 'Division', 'scalebar_division.png',
     "{'midpoint': True}"),
    ('ScaleBarDoubleDivision', 'ScaleBar', 'DoubleDivision',
     'scalebar_doubledivision.png', None),
]

WIDE = {'ScaleBarTicks', 'ScaleBarAlternating', 'ScaleBarDoubleAlternating',
        'ScaleBarHollow', 'ScaleBarStepped', 'ScaleBarDivision',
        'ScaleBarDoubleDivision'}

SECTIONS = ('Optional', 'Note', 'Examples', 'Returns', 'Attributes')


def escaped(value):
    '''默认值在页面里的写法，字符串用双引号。'''

    if isinstance(value, str):
        res = '"' + value + '"'
    else:
        res = repr(value)

    return res


def sig_html(cls):
    '''构造签名徽标：name = 默认值，默认值着色。'''

    parts = []
    for p in inspect.signature(cls.__init__).parameters.values():
        if p.name == 'self':
            continue
        if p.kind == p.VAR_KEYWORD:
            parts.append('**' + p.name)
            continue
        if p.default is p.empty:
            parts.append(p.name)
            continue
        parts.append(f'{p.name} = <span style="color:#48566B">'
                     f'{escaped(p.default)}</span>')

    res = '(' + ', '.join(parts) + '):'

    return res


def parse_doc(doc):
    '''拆出摘要与各段落：返回 (summary, [(section, [(head, [desc])])])。'''

    lines = doc.splitlines() if doc else []
    summary = lines[0].strip() if lines else ''
    sections = []
    i = 1
    while i < len(lines):
        line = lines[i].strip()
        is_title = (line in SECTIONS and i + 1 < len(lines)
                    and set(lines[i + 1].strip()) == {'-'})
        if not is_title:
            i += 1
            continue

        name = line
        i += 2
        entries = []
        head = None
        desc = []
        while i < len(lines):
            cur = lines[i]
            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ''
            if cur.strip() in SECTIONS and set(nxt) == {'-'}:
                break
            if cur and not cur.startswith('    '):
                if head:
                    entries.append((head, desc))
                head = cur.strip()
                desc = []
            elif cur.strip():
                desc.append(cur.strip())
            i += 1
        if head:
            entries.append((head, desc))
        sections.append((name, entries))

    return summary, sections


def split_param(head):
    '''把 `name = type. Default x.` 拆成三段，`**kwargs` 只有名字。'''

    if ' = ' not in head:
        return head, None, None
    name, rest = head.split(' = ', 1)
    if '. Default ' in rest:
        ptype, default = rest.split('. Default ', 1)
        default = default.rstrip('.')
    else:
        ptype, default = rest.rstrip('.'), None

    return name, ptype, default


def wrap(text, width):
    '''按指定宽度折行。'''
    lines = textwrap.wrap(text, width)

    return lines


def para(text, style = None):
    '''一个 HTML 段落：折行后的各行重新拼成通顺的一整段，避免出现未闭合的 <p>。'''
    body = ' '.join(text.split())
    if style:
        return f'<p style="{style}">{body}</p>'

    return f'<p>{body}</p>'


def code_block(code):
    '''执行示例代码并取回真实输出，保证站点与实现一致。'''

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    plt.close('all')

    out = buf.getvalue()

    return out


def page_md(cls_name, catalog, member, img, app_kwargs):
    '''生成一个外观类页的 markdown。'''

    cls = getattr(getattr(inres, catalog), member)
    summary, _ = parse_doc(inspect.getdoc(cls))
    init_sections = parse_doc(inspect.getdoc(cls.__init__))[1]
    width = 300 if cls_name in WIDE else 150

    code = ('from gma.carto import inres\n'
            'from gma.carto.plot import MapFrame\n'
            '\n'
            'mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])\n')
    if app_kwargs:
        code += (f'ma = mf.add_appearance(inres.{catalog}.{member},\n'
                 f'                       app_kwargs = {app_kwargs})\n')
    else:
        code += f'ma = mf.add_appearance(inres.{catalog}.{member})\n'
    code += 'print(ma)\n'

    out = code_block(code)

    body = [f'---\ntitle: {cls_name}\ndate: {DATE}\n---\n', '']

    head = (f'<p style="font-size: 120%;font-weight: bold;">'
            f'gma.carto.appearance.{cls_name}</p>'
            f'<span style="background-color:#EFF0FC;display: block;line-height:1.6;'
            f'border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] '
            f'</span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">'
            f'{cls_name}</span><span style="font-style: italic; color: '
            f'black;font-size: 130%;">{sig_html(cls)}</span></span>')
    body.append(head)
    body.append('')
    body.append(para(summary))
    body.append(f'<p><img src="/img/carto/{img}" width="{width}"></p>')

    for name, entries in init_sections:
        body.append('')
        body.append(f'<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                    f'{name}:</p>')
        if name != 'Optional':
            for head, desc in entries:
                body.append(para(' '.join([head] + desc)))
            continue
        for head, desc in entries:
            pname, ptype, default = split_param(head)
            if ptype is None:
                body.append(f'<p style="margin-left: 2em;"><b>{pname}</b>: </p>')
            else:
                body.append(
                    f'<p style="margin-left: 2em;"><b>{pname}</b> = '
                    f'<code style="text-indent: 0em;">{ptype}</code>. '
                    f'<span style="color:#48566B;"> Default {default}</span>. </p>')
            body.append(para(' '.join(desc), 'margin-left: 4em;'))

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
        f'<p><a href="./{catalog}.html">{catalog}</a>: the catalog every built-in '
        'member sits in.</p>',
        '<p><a href="./Appearance.html">Appearance</a>: the contract behind every '
        'appearance.</p>',
        '<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an '
        'appearance is placed.</p>',
        '',
    ])

    md = '\n'.join(body)

    return md


def catalog_md(catalog, rows, example_code, custom = None):
    '''生成名表页：成员图 + 链接，参数交给各类页。'''

    intro = {
        'Composs': 'Catalog of the built-in compass appearances. Every member is an '
                   'appearance class, so give the member itself (not an instance) to '
                   '<code>MapFrame.add_appearance</code>, or pass the extra parameters '
                   'through <code>app_kwargs</code> of that method.',
        'ScaleBar': 'Catalog of the built-in scale bar appearances. Every member is an '
                    'appearance class, so give the member itself (not an instance) to '
                    '<code>MapFrame.add_appearance</code>, or pass the extra parameters '
                    'through <code>app_kwargs</code> of that method.',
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
    body.append(para(intro))
    body.append('<p>Main entry: <code>from gma.carto import inres</code>.</p>')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Members:</p>')
    body.append('')
    body.append('|Style|Shape|')
    body.append('|---|---|')
    for member, cls_name, img, desc, wide in rows:
        w = 300 if wide else 90
        body.append(
            f'|<a href="./{cls_name}.html"><img src="/img/carto/{img}" width="{w}">'
            f'<br><strong>{member}</strong></a>|{desc}|')
    body.append('')
    body.append(para('Each picture is the real output of the member with its default '
                     'parameters. The parameters of a member are on its own page.'))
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
        body.append(para(' '.join(custom)))
        body.append('')

    body.append('## Related')
    body.append('')
    body.extend([
        '<p><a href="./Appearance.html">Appearance</a>: the contract behind every '
        'appearance, and how to register one of your own.</p>',
        '<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an '
        'appearance is placed.</p>',
        '',
    ])
    body.append('')

    md = '\n'.join(body)

    return md


ROWS = {}
for cls_name, catalog, member, img, app_kwargs in PAGES:
    path = os.path.join(DOCS, f'{cls_name}.md')
    with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
        f.write(page_md(cls_name, catalog, member, img, app_kwargs))
    print('wrote', path)

    cls = getattr(getattr(inres, catalog), member)
    summary = parse_doc(inspect.getdoc(cls))[0]
    ROWS.setdefault(catalog, []).append(
        (member, cls_name, img, summary, cls_name in WIDE))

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
