"""crs 文档页再设计的公共流程：真实样例数据 + 实测输出 + 幂等重建。

与 gio 版同源，差异点：
  * capture 的子进程 head 同时导入 gma.crs
  * 图片输出目录 public/img/crs，文档内引用 /img/crs/...
gma 必须第一个导入（否则 _core 的 DLL 加载失败）。
"""
import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import gio, crs
import io, os, re, shutil, tempfile, subprocess
from contextlib import redirect_stdout
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SRC = r'D:\BaiduNetdiskDownload\ne\第3章'
WORK = tempfile.mkdtemp(prefix='crsdoc_')
for _f in os.listdir(SRC):
    shutil.copy(os.path.join(SRC, _f), os.path.join(WORK, _f))
os.chdir(WORK)

DOCS = r'D:\github\gma\docs\UserGuide\crs'
IMGDIR = r'D:\github\gma\.vuepress\public\img\crs'
os.makedirs(IMGDIR, exist_ok=True)

LBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>'
EX_LBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>'


def restore_samples():
    """部分 gma 调用会写回打开的文件；每个示例前恢复样例数据，避免互相污染。"""
    for _f in ('Australia.shp', 'Australia.dbf', 'Australia.shx', 'Australia.prj', 'Australia.cpg'):
        _src = os.path.join(SRC, _f)
        if os.path.exists(_src):
            shutil.copy(_src, os.path.join(WORK, _f))


def capture(code):
    """每个示例在独立子进程中执行，避免 gma 对象累积导致的段错误互相影响。"""
    restore_samples()
    head = ("import sys, os\nsys.path.insert(0, r'D:\\github\\gma\\.vuepress\\_gma341')\n"
            "from gma import gio, crs\nimport numpy as np\n"
            "import matplotlib\nmatplotlib.use('Agg')\nimport matplotlib.pyplot as plt\n")
    script = os.path.join(WORK, '_capture_one.py')
    with open(script, 'w', encoding='utf-8') as f:
        f.write(head + code + '\n')
    try:
        p = subprocess.run([sys.executable, '-u', script], cwd=WORK,
                           capture_output=True, text=True, timeout=180)
    except subprocess.TimeoutExpired:
        return '[ERROR] timeout (180s)'
    if p.returncode != 0:
        tail = (p.stderr or '').strip().splitlines()[-1:] or [f'exit {p.returncode}']
        return '[ERROR] ' + tail[0][:160]
    return p.stdout.rstrip('\n')


def split_sections(body):
    starts = [i for i, l in enumerate(body) if l.startswith('### ')]
    out = []
    for k, st in enumerate(starts):
        name = re.match(r'### (\w+)', body[st]).group(1)
        end = starts[k + 1] if k + 1 < len(starts) else len(body)
        out.append((name, body[st:end]))
    return out


def clean_tail(sec):
    m = re.search(r'\n*<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>.*', sec, re.S)
    return sec[:m.start()] if m else sec


def example_block(code, output, name=None, page=None, images=None):
    s = EX_LBL + '\n\n```python\n' + code + '\n```\n\n```text\n' + output + '\n```'
    if images and name in images:
        s += f'\n\n![{images[name]}](/img/crs/{page.lower()}_{name}.png)'
    return s


def rebuild(page, base, base_out, examples, properties=None, returns=None,
            images=None, order=None, extra_head='', insert_at='method',
            sections=None, strip=(), implicit_kind=None, base_images=(), dry_run=False):
    """重建 crs 页面。

    page       : 页面名（不含扩展名）
    base       : 类级示例代码（放在签名卡后、## Method 前）
    base_out   : 类级示例的实测输出
    examples   : {成员名: 示例代码}
    properties : {成员名: 示例代码}
    returns    : {成员名: (类型, 说明)}
    images     : {成员名: 图片 alt 文本}
    order      : 方法段的展示顺序（None = 按文档原顺序）
    extra_head : 追加在底座示例之后的说明文字
    insert_at  : 'method'（## Method 前）| 'property'（## Property 前）
                  | 'end'（文件末尾）| 'before_inherit'（继承卡片前）
    sections   : {'Method': {成员名: 小节正文}, 'Property': {...}}
                 —— 页面里本来没有该成员小节时，用它新建小节
    strip      : 需要从页面中删除的旧内容（正则列表）
    implicit_kind : 页面没有 '## Method' 标题时，'### ' 小节归属的段（'Method'/'Property'）
    base_images   : [(alt, 文件名)]，插在类级示例之后
    """
    MD = os.path.join(DOCS, page + '.md')
    BAK = r'D:\github\gma\.vuepress\_' + page + '_before_redesign.md'
    properties = properties or {}
    returns = returns or {}
    images = images or {}
    sections = sections or {}
    cfg_strip = list(strip)

    results = {}
    for name, code in examples.items():
        results[name] = capture(code)
        print(f'--- {name} ---\n{results[name]}\n')
    prop_results = {}
    for name, code in properties.items():
        prop_results[name] = capture(code)
        print(f'--- prop:{name} ---\n{prop_results[name]}\n')

    if dry_run:
        print('[DRY RUN] no files written')
        return ''

    if not os.path.exists(BAK):
        shutil.copy(MD, BAK)
    lines = open(MD, encoding='utf-8').read().splitlines()
    idx_method = next((i for i, l in enumerate(lines) if l.strip() == '## Method'), None)
    idx_property = next((i for i, l in enumerate(lines) if l.strip() == '## Property'), None)
    explicit_method = idx_method is not None
    explicit_property = idx_property is not None
    implicit = None
    if idx_method is None and implicit_kind:
        # 页面没有 '## Method' 标题，但有 '### ' 小节：把首个 ### 行当作方法段起点
        idx_method = next((i for i, l in enumerate(lines) if l.startswith('### ')), None)
        if idx_method is not None:
            implicit = implicit_kind

    def process_method(sec_lines, name):
        sec = clean_tail('\n'.join(sec_lines))
        m = re.search(r'\n*<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>.*?(?=\n\n|\n###|\Z)', sec, re.S)
        if m:
            sec = sec[:m.start()] + sec[m.end():]
        sec = sec.rstrip('\n')
        out = sec
        if name in returns:
            typ, desc = returns[name]
            out += ('\n\n' + LBL + f'\n<p style="margin-left: 2em;"><b>Type</b>: '
                    f'<code style="text-indent: 0em;">{typ}</code>. </p>'
                    f'\n<p style="margin-left: 4em;">{desc}</p>')
        return out + '\n\n' + example_block(examples[name], results[name], name, page, images)

    def process_property(sec_lines, name):
        return (clean_tail('\n'.join(sec_lines)).rstrip('\n')
                + '\n\n' + example_block(properties[name], prop_results[name]))

    base_block = '## Example\n\n```python\n' + base + '\n```\n\n```text\n' + base_out + '\n```\n'
    if extra_head:
        base_block += '\n' + extra_head + '\n'
    for alt, fname in base_images:
        base_block += f'\n![{alt}](/img/crs/{fname})\n'

    method_secs, prop_secs = [], []
    if idx_method is not None and idx_property is not None and not implicit:
        method_secs = [process_method(sec, n) for n, sec in split_sections(lines[idx_method + 1:idx_property])]
        prop_lines = lines[idx_property:]
        old_tail = next((i for i, l in enumerate(prop_lines) if l.strip() == '## Example'), None)
        if old_tail is not None:
            prop_lines = prop_lines[:old_tail]
        prop_secs = [process_property(sec, n) for n, sec in split_sections(prop_lines)]
    elif idx_method is not None:
        _from = idx_method if implicit else idx_method + 1
        method_secs = [process_method(sec, n) for n, sec in split_sections(lines[_from:])]
        if implicit == 'Property':
            method_secs, prop_secs = prop_secs, method_secs
    elif idx_property is not None:
        prop_lines = lines[idx_property:]
        old_tail = next((i for i, l in enumerate(prop_lines) if l.strip() == '## Example'), None)
        if old_tail is not None:
            prop_lines = prop_lines[:old_tail]
        prop_secs = [process_property(sec, n) for n, sec in split_sections(prop_lines)]

    # 页面里本来没有的小节：按 sections 配置新建
    have_m = {n for n, _ in split_sections(
        lines[idx_method + 1:idx_property] if (idx_method is not None and idx_property is not None)
        else (lines[idx_method + 1:] if idx_method is not None else []))}
    have_p = {n for n, _ in split_sections(
        lines[idx_property:] if idx_property is not None else [])}
    for name in examples:
        if name not in have_m and name in sections.get('Method', {}):
            method_secs.append(process_method(sections['Method'][name].splitlines(), name))
    for name in properties:
        if name not in have_p and name in sections.get('Property', {}):
            prop_secs.append(process_property(sections['Property'][name].splitlines(), name))

    if order:
        by_name = dict(method_secs)
        method_secs = [by_name[n] for n in order if n in by_name]

    # ---- 划分：head（类说明）/ 分节 / tail（分节之外的尾部内容）
    n = len(lines)
    if insert_at == 'before_constants':
        idx_c = next((i for i, l in enumerate(lines) if l.strip() == '## Constants'), None)
        if idx_c is not None:
            head_text = '\n'.join(lines[:idx_c])
            tail_text = '\n'.join(lines[idx_c:])
        else:
            head_text = '\n'.join(lines)
            tail_text = ''
    else:
        sec_starts = [i for i in (idx_method, idx_property) if i is not None]
        if sec_starts:
            first_sec = min(sec_starts)
            head_text = '\n'.join(lines[:first_sec])
            tail_text = '\n'.join(lines[n:])
        else:
            head_text = '\n'.join(lines)
            tail_text = ''

    if insert_at == 'before_inherit':
        joined = '\n'.join(lines)
        m = re.search(r'<div class="inherit-card">', joined)
        if m:
            line_no = joined[:m.start()].count('\n')
            tail_text = '\n'.join(lines[line_no:])

    # 去掉旧的类级示例块（head 与 tail 都可能残留）
    head_text = re.sub(r'\n*## Example\n.*\Z', '', head_text, flags=re.S).rstrip('\n')
    tail_text = re.sub(r'\n*## Example\n.*\Z', '', tail_text, flags=re.S).rstrip('\n')
    for pat in cfg_strip:
        head_text = re.sub(pat, '', head_text, flags=re.S)
        tail_text = re.sub(pat, '', tail_text, flags=re.S)

    parts = [head_text, '\n\n', base_block]
    if method_secs:
        parts += ['\n## Method\n\n', '\n\n\n'.join(method_secs)]
    if prop_secs:
        parts += ['\n\n\n## Property\n\n', '\n\n\n'.join(prop_secs)]
    if tail_text:
        parts += ['\n\n', tail_text]
    new_md = ''.join(parts) + '\n'
    open(MD, 'w', encoding='utf-8', newline='\n').write(new_md)

    n_ex = new_md.count(EX_LBL)
    n_ret = new_md.count(LBL)
    n_img = new_md.count('](/img/crs/')
    print(f'\n[OK] {page}: Example {n_ex}/{len(examples)+len(properties)} | '
          f'Returns {n_ret}/{len(returns)} | images {n_img}/{len(images)} | '
          f'lines {len(lines)} -> {len(new_md.splitlines())}')
    return new_md


def save(fig, page, name):
    fig.tight_layout()
    p = os.path.join(IMGDIR, f'{page.lower()}_{name}.png')
    fig.savefig(p, dpi=110)
    plt.close(fig)
    print('[IMG] ' + os.path.basename(p))
