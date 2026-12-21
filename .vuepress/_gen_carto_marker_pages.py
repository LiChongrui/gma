# -*- coding: utf-8 -*-
"""carto 标记形状页生成：内容取自 docstring 与真实签名，不再另抄一份。"""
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
from gma._algos.carto.resources import MarkerPathBase

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs',
                    'UserGuide', 'carto', 'inres')
DOCS = os.path.normpath(DOCS)

DATE = '2026-12-21'

PAGES = [
    ('Flower', 'marker_flower.png'),
    ('Gear', 'marker_gear.png'),
    ('Heart', 'marker_heart.png'),
    ('Infinity', 'marker_infinity.png'),
    ('Pin', 'marker_pin.png'),
    ('Spiral', 'marker_spiral.png'),
    ('Star', 'marker_star.png'),
]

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


def param_html(entries):
    '''`Optional` 段：参数名加类型与默认值，说明右四列。'''

    body = []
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

    return body


def attr_html(entries):
    '''`Attributes` 段：成员名、类型与说明。'''

    body = []
    for head, desc in entries:
        pname, ptype = head.rstrip('.').split(': ', 1)
        body.append(f'<p style="margin-left: 2em;"><b>{pname}</b>: '
                    f'<code style="text-indent: 0em;">{ptype}</code>. </p>')
        body.append(para(' '.join(desc), 'margin-left: 4em;'))

    return body


def page_md(member, cls_name, img):
    '''生成一个标记形状类页的 markdown。'''

    cls = getattr(inres.MarkerPath, member)
    summary = parse_doc(inspect.getdoc(cls))[0]
    sections = dict(parse_doc(inspect.getdoc(cls.__init__))[1])
    attributes = dict(parse_doc(inspect.getdoc(MarkerPathBase.__init__))[1])

    code = ('from gma.carto import inres\n'
            '\n'
            f'marker = inres.MarkerPath.{member}()\n'
            'print(marker, marker.vertices.shape)\n')
    out = code_block(code)

    body = [f'---\ntitle: {cls_name}\ndate: {DATE}\n---\n', '']

    head = (f'<p style="font-size: 120%;font-weight: bold;">'
            f'gma.carto.inres.{cls_name}</p>'
            f'<span style="background-color:#EFF0FC;display: block;line-height:1.6;'
            f'border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] '
            f'</span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">'
            f'{cls_name}</span><span style="font-style: italic; color: '
            f'black;font-size: 130%;">{sig_html(cls)}</span></span>')
    body.append(head)
    body.append('')
    body.append(para(summary))
    body.append(f'<p><img src="/img/carto/{img}" width="150"></p>')

    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Optional:</p>')
    body.extend(param_html(sections['Optional']))

    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Attributes:</p>')
    body.extend(attr_html(attributes['Attributes']))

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
        '<p><a href="./MarkerPath.html">MarkerPath</a>: the catalog every built-in '
        'shape sits in, and the parameters they share.</p>',
        '<p><a href="/docs/UserGuide/carto/GeometryStyles.html">GeometryStyles</a>: '
        'where <code>pointmarkers</code> takes a shape.</p>',
        '<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where the '
        'styled features are drawn.</p>',
        '',
    ])

    md = '\n'.join(body)

    return md


def catalog_md(rows):
    '''生成名表页：成员图 + 链接 + 共用参数 + 自建形状。'''

    intro = ('Catalog of the built-in marker shapes. Every member is a marker class, '
             'so instantiate the member where matplotlib takes a marker, or give the '
             'instance to <code>pointmarkers</code> of a geometry style.')

    shared = dict(parse_doc(inspect.getdoc(MarkerPathBase.__init__))[1])['Optional']

    example = '''from gma.carto import inres
from gma.carto.plot import GeometryStyles

markers = [inres.MarkerPath.Heart(), inres.MarkerPath.Star(points = 6)]
styles = GeometryStyles(pointmarkers = markers, pointsizes = [40, 60])
print(styles.info['pointmarkers'].to_list())
'''

    custom = '''import numpy as np
from matplotlib.path import Path
from gma.carto import inres

class MarkerDiamond(inres.MarkerPathBase):
    def _build_(self):
        vertices = np.array([[0.0, 1.0], [0.6, 0.0], [0.0, -1.0],
                             [-0.6, 0.0], [0.0, 1.0]])
        codes = [Path.MOVETO] + [Path.LINETO] * 4
        return Path(vertices, codes)

inres.register_marker(MarkerDiamond)
print(MarkerDiamond(), MarkerDiamond(rotate = 45).vertices.shape)
'''

    body = [f'---\ntitle: MarkerPath\ndate: {DATE}\n---\n', '']
    body.append('<p style="font-size: 120%;font-weight: bold;">'
                'gma.carto.inres.MarkerPath</p>'
                '<span style="background-color:#EFF0FC;display: block;'
                'line-height:1.6;border-radius: 0.3rem;">'
                '<span style="color: gray;font-size:90%;">[instance] </span>'
                '<span style="color: #616AE5; font-weight: bold;font-size: 150%;">'
                'MarkerPath</span></span>')
    body.append('')
    body.append(para(intro))
    body.append('<p>Main entry: <code>from gma.carto import inres</code>.</p>')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Members:</p>')
    body.append('')
    body.append('|Style|Shape|')
    body.append('|---|---|')
    for member, cls_name, img, desc in rows:
        body.append(
            f'|<a href="./{cls_name}.html"><img src="/img/carto/{img}" width="90">'
            f'<br><strong>{member}</strong></a>|{desc}|')
    body.append('')
    body.append(para('Each picture is the real output of the member with its default '
                     'parameters. The parameters of a member are on its own page.'))
    body.append('')
    body.append('## Shared parameters')
    body.append('')
    body.append(para('Every shape declares the two parameters below in '
                     'MarkerPathBase, the base class of all of them. A member passes '
                     'them through its own <code>**kwargs</code>.'))
    body.append('')
    body.extend(param_html(shared))
    body.append('')
    body.append('## Custom')
    body.append('')
    body.append(para('Subclass <code>MarkerPathBase</code>, implement '
                     '<code>_build_</code> to return a '
                     '<code>matplotlib.path.Path</code>, '
                     'then pass the class to <code>register_marker</code>. The class '
                     'name is the key, the same rule as the built-in catalog, so '
                     '<code>pointmarkers = "MarkerDiamond"</code> finds it.'))
    body.append('')
    body.append('```python')
    body.append(custom.rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('```text')
    body.append(code_block(custom).rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('## Example')
    body.append('')
    body.append('<p style="font-size: 120%;color:#9298ED; font-weight: bold;">'
                'Example:</p>')
    body.append('')
    body.append('```python')
    body.append(example.rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('```text')
    body.append(code_block(example).rstrip('\n'))
    body.append('```')
    body.append('')
    body.append('## Related')
    body.append('')
    body.extend([
        '<p><a href="/docs/UserGuide/carto/GeometryStyles.html">GeometryStyles</a>: '
        'where <code>pointmarkers</code> takes a shape.</p>',
        '<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where the '
        'styled features are drawn.</p>',
        '<p><a href="./WorldLayer.html">WorldLayer</a>: the other built-in resource '
        'besides a marker shape.</p>',
        '',
    ])
    body.append('')

    md = '\n'.join(body)

    return md


ROWS = []
for member, img in PAGES:
    cls = getattr(inres.MarkerPath, member)
    cls_name = cls.__name__
    path = os.path.join(DOCS, f'{cls_name}.md')
    with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
        f.write(page_md(member, cls_name, img))
    print('wrote', path)

    summary = parse_doc(inspect.getdoc(cls))[0]
    ROWS.append((member, cls_name, img, summary))

path = os.path.join(DOCS, 'MarkerPath.md')
with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
    f.write(catalog_md(ROWS))
print('wrote', path)
