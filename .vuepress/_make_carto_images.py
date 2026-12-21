# -*- coding: utf-8 -*-
"""carto 文档配图：指北针与比例尺的成员图，逐路径按样式表还原真实输出。"""
import os

import gma  # noqa: F401
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import PathPatch

from gma.carto import inres

IMGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      'public', 'img', 'carto')
os.makedirs(IMGDIR, exist_ok = True)

COMPASSES = ['Arrow', 'Bullseye', 'Chevron', 'Cross', 'Dial', 'Needle', 'Rose',
             'Star']
SCALEBARS = ['Ticks', 'Alternating', 'DoubleAlternating', 'Hollow', 'Stepped',
             'Division', 'DoubleDivision']


def pick(style, key, i, default):
    '''取第 i 个要素的样式值，标量复用，短表按 matplotlib 规则循环。'''

    val = style.get(key, default)
    if isinstance(val, (list, tuple)):
        item = val[i % len(val)]
    else:
        item = val

    return item


def clear(color):
    '''把 None 与 'none' 统一成不着色，RGBA 元组原样返回。'''

    if color is None:
        face = 'none'
    elif isinstance(color, str) and color == 'none':
        face = 'none'
    else:
        face = color

    return face


def draw(ax, app, groups, bar = False):
    '''把一个外观的全部路径画到坐标轴。'''

    for gname, el in groups.items():
        if gname in ('unit', 'label'):
            style = dict(app._def_text_style.get(gname, {}))
            items = el if isinstance(el, (list, tuple)) else [el]
            for item in items:
                ax.annotate(item.s, (item.x, item.y), **style)
            continue

        style = app._def_geom_style.get(gname, {})
        if isinstance(el, LineCollection):
            for i, path in enumerate(el._paths):
                patch = PathPatch(path, facecolor = 'none',
                                  edgecolor = clear(pick(style, 'edgecolors', i,
                                                         'black')),
                                  linewidth = pick(style, 'linewidths', i, 1.0),
                                  capstyle = 'projecting')
                ax.add_patch(patch)
        else:
            ## 分段类把每格的填充色直接烘进集合，样式表只补边线与线宽
            fills = el.get_facecolor()
            for i, path in enumerate(el._paths):
                face = fills[i % len(fills)] if len(fills) else 'black'
                patch = PathPatch(path,
                                  facecolor = clear(
                                      pick(style, 'facecolors', i, face)
                                      if 'facecolors' in style else face),
                                  edgecolor = clear(pick(style, 'edgecolors', i,
                                                         'black')),
                                  linewidth = pick(style, 'linewidths', i, 0.2),
                                  joinstyle = 'miter')
                ax.add_patch(patch)

    ax.set_aspect('equal', adjustable = 'datalim')
    ax.autoscale_view()
    if bar:
        ## 单位与数字在图形之外，先按它们自身的范围撑开数据边界
        fig = ax.get_figure()
        fig.canvas.draw()
        inv = ax.transData.inverted()
        for tx in ax.texts:
            bb = tx.get_window_extent(renderer = fig.canvas.get_renderer())
            ax.update_datalim([inv.transform((bb.x0, bb.y0)),
                               inv.transform((bb.x1, bb.y1))])
        ax.autoscale_view()
        ax.margins(0.04)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


for name in COMPASSES:
    fig = plt.figure(figsize = (2.2, 2.6), dpi = 240)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    app = getattr(inres.Composs, name)()
    groups = app.build()
    if not isinstance(groups, dict):
        groups = {'base': groups}
    draw(ax, app, groups)

    out = os.path.join(IMGDIR, f'compass_{name.lower()}.png')
    fig.savefig(out, dpi = 240, facecolor = 'white', bbox_inches = 'tight',
                pad_inches = 0.04)
    plt.close(fig)
    print('saved', out)

for name in SCALEBARS:
    fig = plt.figure(figsize = (3.4, 1.4), dpi = 240)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    app = getattr(inres.ScaleBar, name)()
    draw(ax, app, app.build(), bar = True)

    out = os.path.join(IMGDIR, f'scalebar_{name.lower()}.png')
    fig.savefig(out, dpi = 240, facecolor = 'white', bbox_inches = 'tight',
                pad_inches = 0.04)
    plt.close(fig)
    print('saved', out)
