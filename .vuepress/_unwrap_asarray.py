# -*- coding: utf-8 -*-
"""Drop the redundant np.asarray(...) wrappers around climet index / et0 calls.

climet.index.* and climet.et0.* already return ndarray, so wrapping them in
np.asarray(...).ravel() only restates what the call already does.
"""

import os
import sys

PREFIXES = ('climet.index.', 'climet.et0.')


def match_close(text, open_idx):
    '''index of the ')' matching the '(' at open_idx'''

    depth = 0

    for i in range(open_idx, len(text)):
        c = text[i]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                return i

    raise ValueError('unbalanced parentheses')


def clean(text):

    count = 0
    i = 0

    while True:
        k = text.find('np.asarray(', i)
        if k < 0:
            break

        inner_start = k + len('np.asarray(')

        if not text.startswith(PREFIXES, inner_start):
            i = k + len('np.asarray(')
            continue

        close = match_close(text, k + len('np.asarray'))

        end = close + 1
        if text.startswith('.ravel()', end):
            end += len('.ravel()')

        inner = text[inner_start:close]

        line_start = text.rfind('\n', 0, k) + 1
        prefix = text[line_start:k]

        body = inner.split('\n')
        if len(body) > 1:
            col = len(prefix) + body[0].find('(') + 1
            body = [body[0]] + [' ' * col + l.strip() for l in body[1:]]

        text = text[:line_start] + prefix + '\n'.join(body) + text[end:]
        count += 1
        i = line_start + len(prefix) + len(body[0])

    return text, count


if __name__ == '__main__':

    targets = []

    for root in sys.argv[1:]:
        if os.path.isfile(root):
            targets.append(root)
        else:
            for dirpath, _dirs, files in os.walk(root):
                for name in files:
                    if name.endswith('.md') or name.endswith('.py'):
                        targets.append(os.path.join(dirpath, name))

    total = 0

    for path in targets:
        with open(path, encoding = 'utf-8') as f:
            src = f.read()

        new, n = clean(src)

        if n:
            with open(path, 'w', encoding = 'utf-8', newline = '\n') as f:
                f.write(new)
            print('%2d  %s' % (n, path))
            total += n

    print('total %d' % total)
