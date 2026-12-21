# -*- coding: utf-8 -*-
"""carto 文档配图：标记形状的成员图，用真实 scatter 输出，不描一份示意轮廓。"""
import os

import gma  # noqa: F401
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from gma.carto import inres

IMGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      'public', 'img', 'carto')
os.makedirs(IMGDIR, exist_ok = True)

MEMBERS = ('Flower', 'Gear', 'Heart', 'Infinity', 'Pin', 'Spiral', 'Star')
FACE = '#BED2FF'
EDGE = '#3D4E8A'
SIZE = 44

for name in MEMBERS:
    marker = getattr(inres.MarkerPath, name)()
    fig = plt.figure(figsize = (1.0, 1.0), dpi = 240)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.scatter([0], [0], marker = marker, s = SIZE ** 2, facecolors = FACE,
               edgecolors = EDGE, linewidths = 0.8)
    ax.set_xlim(-0.75, 0.75)
    ax.set_ylim(-0.75, 0.75)
    ax.set_aspect('equal')
    ax.axis('off')

    out = os.path.join(IMGDIR, f'marker_{name.lower()}.png')
    fig.savefig(out, dpi = 240, facecolor = 'white', bbox_inches = 'tight',
                pad_inches = 0.02)
    plt.close(fig)
    print('saved', out)
