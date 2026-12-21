"""Pad the example figures into 10:7 gallery thumbnails.

Every card in the gallery shares one aspect ratio, so each figure is
centred on a 1200 x 840 white sheet before it goes into the site.

Run: python examples/make_thumbs.py
Out: .vuepress/public/example/<name>.png
"""

import glob
import os

from PIL import Image

SRC = 'examples/figures'
DST = '.vuepress/public/example'
SIZE = (1200, 840)

os.makedirs(DST, exist_ok=True)
for src in sorted(glob.glob(os.path.join(SRC, '*.png'))):
    name = os.path.splitext(os.path.basename(src))[0]
    im = Image.open(src).convert('RGB')
    im.thumbnail(SIZE, Image.LANCZOS)
    sheet = Image.new('RGB', SIZE, 'white')
    box = ((SIZE[0] - im.width) // 2, (SIZE[1] - im.height) // 2)
    sheet.paste(im, box)
    out = os.path.join(DST, name + '.png')
    sheet.save(out, optimize=True)
    print(name, im.size, '->', sheet.size)
