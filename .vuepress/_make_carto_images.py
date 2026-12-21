# -*- coding: utf-8 -*-
"""carto 文档配图：指北针成员图，逐路径按样式表还原真实输出。"""
import os

import gma  # noqa: F401
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch

from gma.carto import inres

IMGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      'public', 'img', 'carto')
os.makedirs(IMGDIR, exist_ok = True)

MEMBERS = ['Arrow', 'Bullseye', 'Chevron', 'Cross', 'Dial', 'Needle', 'Rose',
           'Star']


def pick(style, key, i, default):
    '''取第 i 个要素的样式值，标量则复用。'''

    val = style.get(key, default)
    if isinstance(val, (list, tuple)):
        item = val[i] if i < len(val) else val[-1]
    else:
        item = val

    return item


def clear(color):
    '''把 None 与 'none' 统一成不着色。'''

    face = 'none' if color in (None, 'none') else color

    return face


def draw(ax, app):
    '''把一个外观的全部路径画到坐标轴。'''

    groups = app.build()
    if not isinstance(groups, dict):
        groups = {'base': groups}

    for gname, coll in groups.items():
        style = app._def_geom_style.get(gname, {})
        for i, path in enumerate(coll._paths):
            if gname == 'mark':
                patch = PathPatch(path, facecolor = 'none', edgecolor = 'black',
                                  linewidth = 1.0, joinstyle = 'miter')
            else:
                patch = PathPatch(path,
                                  facecolor = clear(pick(style, 'facecolors', i,
                                                         'black')),
                                  edgecolor = clear(pick(style, 'edgecolors', i,
                                                         'black')),
                                  linewidth = pick(style, 'linewidths', i, 0.2),
                                  joinstyle = 'miter')
            ax.add_patch(patch)

    ax.set_aspect('equal', adjustable = 'datalim')
    ax.autoscale_view()
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


for name in MEMBERS:
    fig = plt.figure(figsize = (2.2, 2.6), dpi = 240)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    draw(ax, getattr(inres.Composs, name)())

    out = os.path.join(IMGDIR, f'compass_{name.lower()}.png')
    fig.savefig(out, dpi = 240, facecolor = 'white', bbox_inches = 'tight',
                pad_inches = 0.04)
    plt.close(fig)
    print('saved', out)
