# -*- coding: utf-8 -*-
"""Drop the per-page example-data download line, keep the one in README."""

import os
import re

ROOT = r'D:\github\gma\docs\UserGuide\climet'
KEEP = {'README.md'}

LINE = re.compile(r'^\s*<p[^>]*>\s*Example data:')

touched = []

for dirpath, _dirs, files in os.walk(ROOT):
    for name in files:
        if not name.endswith('.md') or name in KEEP:
            continue

        path = os.path.join(dirpath, name)

        with open(path, encoding = 'utf-8') as f:
            lines = f.read().split('\n')

        if not any(LINE.match(l) for l in lines):
            continue

        out = []
        skipped = False

        for line in lines:
            if LINE.match(line):
                skipped = True
                continue

            ## drop one blank line left behind by the removed block
            if skipped and line.strip() == '' and out and out[-1].strip() == '':
                skipped = False
                continue

            skipped = False
            out.append(line)

        with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
            f.write('\n'.join(out))

        touched.append(os.path.relpath(path, ROOT))

print('cleaned %d pages' % len(touched))
for t in sorted(touched):
    print('  ', t)
