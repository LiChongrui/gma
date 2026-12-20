---
title: TextStyles
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.plot.TextStyles</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">TextStyles</span><span style="font-style: italic; color: black;font-size: 130%;">(**kwargs):</span></span>

<p>Style table of texts: font, color, size and position.</p>
<p>Main entry: <code>from gma.carto.plot import TextStyles</code>.</p>
<p>Every parameter may be a single value or a list, and the rows cycle over it,
so the labels of a layer take the text styles in turn.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>family</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font family. If it is a list, assign a different family to each style.</p>
<p style="margin-left: 4em;">Default(None) matplotlib.pyplot.rcParams['font.family'].</p>
<p style="margin-left: 2em;"><b>color</b> = <code style="text-indent: 0em;">str, tuple, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The text color. If it is a list, assign a different color to each style.</p>
<p style="margin-left: 4em;">Default(None) matplotlib.pyplot.rcParams['text.color'].</p>
<p style="margin-left: 2em;"><b>style</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font style, 'normal', 'italic' or 'oblique'. If it is a list, assign a</p>
<p style="margin-left: 4em;">different style to each style. Default(None) 'normal'.</p>
<p style="margin-left: 2em;"><b>variant</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font variant, 'normal' or 'small-caps'. If it is a list, assign a different</p>
<p style="margin-left: 4em;">variant to each style. Default(None) 'normal'.</p>
<p style="margin-left: 2em;"><b>weight</b> = <code style="text-indent: 0em;">str, int, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font weight, a value in the range 0-1000 or one of 'ultralight', 'light',</p>
<p style="margin-left: 4em;">'normal', 'regular', 'book', 'medium', 'roman', 'semibold', 'demibold',</p>
<p style="margin-left: 4em;">'demi', 'bold', 'heavy', 'extra bold', 'black'. If it is a list, assign a</p>
<p style="margin-left: 4em;">different weight to each style. Default(None) matplotlib.pyplot.rcParams['font.weight'].</p>
<p style="margin-left: 2em;"><b>stretch</b> = <code style="text-indent: 0em;">str, int, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font stretch, a value in the range 0-1000 or one of 'ultra-condensed',</p>
<p style="margin-left: 4em;">'condensed', 'normal', 'expanded', 'ultra-expanded'. If it is a list, assign a</p>
<p style="margin-left: 4em;">different stretch to each style. Default(None) 'normal'.</p>
<p style="margin-left: 2em;"><b>size</b> = <code style="text-indent: 0em;">float, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font size. If it is a list, assign a different size to each style.</p>
<p style="margin-left: 4em;">Default(None) matplotlib.pyplot.rcParams['font.size'].</p>
<p style="margin-left: 2em;"><b>fname</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The path of a font file to load. If it is a list, assign a different font file</p>
<p style="margin-left: 4em;">to each style.</p>
<p style="margin-left: 2em;"><b>math_fontfamily</b> = <code style="text-indent: 0em;">str, list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The font family of math texts, such as 'dejavusans', 'stix' or 'cm'.</p>
<p style="margin-left: 4em;">Default(None) matplotlib.pyplot.rcParams['mathtext.fontset'].</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other text parameters, such as <code>xytext</code> for the label offset or <code>ha</code> and <code>va</code> for the anchor, kept in the style table and passed to the labels.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Attributes:</p>
<p style="margin-left: 2em;"><b>info</b>: <code style="text-indent: 0em;">pandas.DataFrame</code>. </p>
<p style="margin-left: 4em;">One row per style group, with the columns font (a</p>
<p style="margin-left: 4em;">matplotlib.font_manager.FontProperties) and color, plus one</p>
<p style="margin-left: 4em;">column per keyword argument passed in.</p>

<p>Reads a group with <code>style[i]</code>, which returns the parameters of the i-th
row and cycles when i is larger than the row number.</p>

<p>Used by <code>PlotVector.add_labels</code> to style the labels of a layer.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto.plot import TextStyles

ts = TextStyles(family = 'serif', color = 'black',
                size = 8, xytext = (2, 2))
print(len(ts.info), list(ts.info.columns))
print(ts[0]['color'], ts[0]['xytext'].tolist())
```

```text
1 ['font', 'color', 'xytext']
#000000ff [2, 2]
```
