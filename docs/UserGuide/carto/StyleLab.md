---
title: StyleLab
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.carto · 样式实验室</p>

<p>指北针、比例尺、标记形状都是样式，这里把 22 个样式放在一页里，各自带一套可调参数：改滑杆即时重绘，卡片底部的 Python 构造式同步更新，选中即可复制。</p>

<p>页面是单文件 HTML，自带绘图引擎，按 <code>gma.carto.appearance</code> 与 <code>gma.carto.inres</code> 的几何规则实时绘制，不加载任何外部脚本或字体。</p>

<p>关键入口：<code>gma.carto.inres.Composs.&lt;类名&gt;</code>（8 个指北针）、<code>gma.carto.inres.ScaleBar.&lt;类名&gt;</code>（7 个比例尺）、<code>gma.carto.inres.MarkerPath.&lt;类名&gt;</code>（7 种标记）。</p>

<iframe
  src="/demo/compass-styles.html"
  title="指北针、比例尺与标记形状 · 样式实验室"
  style="width: 100%; height: 1400px; border: 1px solid #e5e6eb; background: #fff; display: block; border-radius: 0.4rem;"
  loading="lazy">
</iframe>

<p style="color: gray; font-size: 90%;">页面较长，已按内容自动撑高；也可以<a href="/demo/compass-styles.html" target="_blank" rel="noopener">单独打开</a>。</p>

## 怎么用这一页

<p><b>1. 选样式。</b>标「已有」的是原本就有的成员，标「新增」的是这次补的成员，几何规则都与 gma 源码一致。</p>

<p><b>2. 调参数。</b>每张卡片下方是它自己的构造参数，一项一个控件。<code>size</code>、<code>rotate</code> 属于 <code>MarkerPathBase</code> 的公共参数，其余参数各自归自己，参数名与 Python 一致。</p>

<p><b>3. 抄代码。</b>卡片底部的 <code>code</code> 是当前设置对应的构造式，参数一行一个、带语法着色；框选复制即为可直接运行的 Python，无需再改。</p>
