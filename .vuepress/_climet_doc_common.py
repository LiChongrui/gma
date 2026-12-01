"""climet 文档页重设计的公共流程：真实数据 + 实测输出 + 幂等重建。

用法：每个页面脚本提供配置并调用 run(cfg)。
约定：
  * 每个函数页面重新组织为：标题块 → 描述 → 参数 → Formula → Returns → Example
  * 公式用 LaTeX（KaTeX 渲染），示例输出全部为真实执行捕获的 stdout
  * 旧的 Parameters / References 段原样保留
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

PY = r'C:\Users\suppe\anaconda3\python.exe'      # Python 3.12（gma 3.0.4.1 的 pyd 为 cp312）
GMA = r'D:\github\gma\.vuepress\_gma341'
DOCS = r'D:\github\gma\docs\UserGuide\climet'
IMGDIR = r'D:\github\gma\.vuepress\public\img\climet'
DATADIR = r'D:\github\gma\.vuepress\public\data'
BACKUP = r'D:\github\gma\.vuepress'

WORK = tempfile.mkdtemp(prefix='climetdoc_')
os.makedirs(os.path.join(WORK, 'data'), exist_ok=True)
for _f in ('monthly_ERA5_1991-2020.csv', 'daily_ERA5_1991-2020.csv'):
    shutil.copy(os.path.join(DATADIR, _f), os.path.join(WORK, 'data', _f))
os.makedirs(IMGDIR, exist_ok=True)

LBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>'
FLBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>'
NLBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>'
ELBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>'
REFLBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>'

HEAD = ("import sys, os\n"
        "sys.path.insert(0, r'D:\\github\\gma\\.vuepress\\_gma341')\n"
        "from gma import climet\n"
        "import numpy as np\n"
        "import csv\n")


def capture(code, timeout=600):
    """在独立子进程中执行示例代码，返回真实 stdout。"""
    script = os.path.join(WORK, '_cap.py')
    with open(script, 'w', encoding='utf-8') as f:
        f.write(HEAD + code + '\n')
    try:
        p = subprocess.run([PY, '-u', script], cwd=WORK, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return '[ERROR] timeout'
    if p.returncode != 0:
        tail = (p.stderr or '').strip().splitlines()[-2:] or [f'exit {p.returncode}']
        return '[ERROR] ' + ' | '.join(t.strip() for t in tail)[:200]
    return p.stdout.rstrip('\n')


def parse_page(rel):
    """解析旧页面：返回 (front_matter, head_block, desc, params, returns, refs)。

    始终以「首次重设计前的备份」为解析源，保证脚本可重复执行而结果一致。
    旧页面里的 Parameters / Returns / References 都是上游 docstring 的英文原文，
    直接沿用即可。
    """
    path = os.path.join(DOCS, rel + '.md')
    bak = os.path.join(BACKUP, '_' + rel.replace('/', '_') + '_before_redesign.md')
    src = bak if os.path.exists(bak) else path
    raw = open(src, 'rb').read()
    try:
        txt = raw.decode('utf-8')          # 旧文件混有 GBK 字节
    except UnicodeDecodeError:
        txt = raw.decode('gb18030', errors='replace')
    txt = txt.replace('\r\n', '\n')
    m = re.match(r'---\r?\n(.*?)\r?\n---\r?\n', txt, re.S)
    fm = m.group(1)
    body = txt[m.end():].strip('\n')

    lines = body.split('\n')
    head = lines[0].strip()
    rest = '\n'.join(lines[1:])

    # 描述：紧跟标题块的第一段 <p>...</p>
    dm = re.search(r'<p>.*?</p>', rest, re.S)
    desc = dm.group(0) if dm else ''

    # 参数段：Parameters → Returns 之间
    p_tag = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:'
    r_tag = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:'
    f_tag = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:'
    i_par = rest.find(p_tag)
    i_ret = rest.find(r_tag)
    i_ref = rest.find(f_tag)
    params = ''
    returns = ''
    refs = ''
    if i_par >= 0:
        end = i_ret if i_ret >= 0 else len(rest)
        params = rest[i_par:end]
    if i_ret >= 0:
        end = i_ref if i_ref > i_ret else len(rest)
        r_lines = rest[i_ret:end].split('\n')
        if r_lines and r_tag in r_lines[0]:
            r_lines = r_lines[1:]
        returns = '\n'.join(r_lines).strip('\n')
    if i_ref >= 0:
        refs = rest[i_ref:]
    return fm, head, desc, params.strip('\n'), returns, refs.strip('\n')


def _ref_items(block):
    """从 References 块中取出条目行（去掉 References 标签行与空行）。"""
    if not block:
        return []
    return [l for l in block.split('\n')
            if l.strip() and not l.startswith(REFLBL)]


def _ref_line(text):
    """把一条文献规范化为带缩进样式的段落行。"""
    text = text.strip()
    if text.startswith('<p'):
        return text
    return f'<p style="text-indent: 2em;">{text}</p>'


def build(rel, title, formula, notes, returns, examples, images=None,
          extra_top='', extra_refs=None, drop_refs=None):
    """生成并写回单个函数页面。

    formula 为裸 LaTeX（不含 $$），由本函数包成独立公式块；
    构建期由 .vuepress/markdown-it-katex.mjs 渲染成 KaTeX HTML。
    """
    backup(rel)          # 首次运行时留档，之后始终以备份为解析源（幂等）
    fm, head, desc, params, old_returns, refs = parse_page(rel)
    if returns is None:
        returns = old_returns

    parts = ['---', f'title: {title}', 'date: 2026-11-21', '---', '']
    parts.append(head)
    parts.append('')
    if extra_top:
        parts.append(extra_top)
        parts.append('')
    parts.append(desc)
    parts.append('')
    if params:
        parts.append(params)
        parts.append('')

    # ---- Formula ----
    parts.append('## Formula')
    parts.append('')
    parts.append(FLBL)
    parts.append('')
    parts.append('$$')
    parts.append(formula.strip())
    parts.append('$$')
    parts.append('')
    if notes:
        parts.append(NLBL)
        parts.append('')
        parts.append(notes.strip())
        parts.append('')

    # ---- Returns ----
    parts.append(LBL)
    parts.append('')
    parts.append(returns.strip())
    parts.append('')

    # ---- Example ----
    parts.append('## Example')
    parts.append('')
    for i, (code, cap) in enumerate(examples):
        if i:
            parts.append('')
        parts.append(ELBL)
        parts.append('')
        parts.append('```python')
        parts.append(code.strip('\n'))
        parts.append('```')
        parts.append('')
        parts.append('```text')
        parts.append(cap.strip('\n'))
        parts.append('```')
        parts.append('')

    if images:
        for img in images:
            parts.append(f'![{img[1]}]({img[0]})')
            parts.append('')

    # ---- References ----
    # 旧页面的 References 原样保留；extra_refs 补充公式出处（同一文献不重复）。
    # drop_refs 用于剔除上游 docstring 里被文件名污染 / 明显残缺的条目。
    items = [_ref_line(l) for l in _ref_items(refs)]
    for pat in (drop_refs or []):
        items = [it for it in items if pat not in it]
    for r in (extra_refs or []):
        line = _ref_line(r)
        if line not in items:
            items.append(line)
    if items:
        parts.append(REFLBL)
        parts.append('')
        for it in items:
            parts.append(it)
        parts.append('')

    out = '\n'.join(parts).rstrip('\n') + '\n'
    path = os.path.join(DOCS, rel + '.md')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    return path


def backup(rel):
    """首次重设计前备份旧页面。"""
    src = os.path.join(DOCS, rel + '.md')
    dst = os.path.join(BACKUP, '_' + rel.replace('/', '_') + '_before_redesign.md')
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copy(src, dst)
