---
title: MarkerPath
date: 2026-12-20
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.MarkerPath</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">MarkerPath</span></span>

<p>A factory of custom marker shapes. Every shape is a method that returns a</p>
<p><code>matplotlib.path.Path</code>, so the result can be given to</p>
<p><code>pointmarkers</code> of <code>GeometryStyles</code> or to matplotlib directly.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>
<p style="margin-left: 2em;"><b>Flower</b>: <code style="text-indent: 0em;">method</code>. </p>
<p style="margin-left: 4em;">A six petal flower.</p>
<p style="margin-left: 2em;"><b>Spiral</b>: <code style="text-indent: 0em;">method</code>. </p>
<p style="margin-left: 4em;">A two turn spiral, the radius grows with the angle.</p>
<p style="margin-left: 2em;"><b>Heart</b>: <code style="text-indent: 0em;">method</code>. </p>
<p style="margin-left: 4em;">A heart, normalized to [-1, 1] before scaling.</p>
<p style="margin-left: 2em;"><b>Gear</b>: <code style="text-indent: 0em;">method</code>. </p>
<p style="margin-left: 4em;">A gear wheel, the teeth are given by counts and radii.</p>
<p style="margin-left: 2em;"><b>Infinity</b>: <code style="text-indent: 0em;">method</code>. </p>
<p style="margin-left: 4em;">An infinity sign, the lemniscate of Gerono.</p>

## Method

### Flower<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(size = 1.0)</span>

<p>Build the flower path, six petals joined at the origin.</p>

<p style="margin-left: 2em;"><b>size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.0</span>. </p>
<p style="margin-left: 4em;">The petal length.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.path.Path</code>. </p>

### Spiral<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(size = 1.0)</span>

<p>Build the spiral path, sampled at 50 points.</p>

<p style="margin-left: 2em;"><b>size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.0</span>. </p>
<p style="margin-left: 4em;">The radius of the outer turn.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.path.Path</code>. </p>

### Heart<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(size = 1.0)</span>

<p>Build the heart path, sampled at 100 points.</p>

<p style="margin-left: 2em;"><b>size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.0</span>. </p>
<p style="margin-left: 4em;">The half width and the half height of the heart.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.path.Path</code>. </p>

### Gear<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(n_teeth = 8, outer_r = 1.0, inner_r = 0.7, tooth_depth = 0.2)</span>

<p>Build the gear path, three points per tooth and a closed outline.</p>

<p style="margin-left: 2em;"><b>n_teeth</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 8</span>. </p>
<p style="margin-left: 4em;">The number of teeth.</p>
<p style="margin-left: 2em;"><b>outer_r</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.0</span>. </p>
<p style="margin-left: 4em;">The radius of the tooth root.</p>
<p style="margin-left: 2em;"><b>inner_r</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.7</span>. </p>
<p style="margin-left: 4em;">The radius of the tooth valley.</p>
<p style="margin-left: 2em;"><b>tooth_depth</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The extra radius of the tooth tip, added to outer_r.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.path.Path</code>. </p>

### Infinity<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(size = 1.0)</span>

<p>Build the infinity path, sampled at 50 points.</p>

<p style="margin-left: 2em;"><b>size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 1.0</span>. </p>
<p style="margin-left: 4em;">The scale of the curve.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.path.Path</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres

heart = inres.MarkerPath.Heart(size = 2)
gear = inres.MarkerPath.Gear(n_teeth = 6)
print(type(heart).__name__, heart.vertices.shape)
print(gear.vertices.shape)
```

```text
Path (100, 2)
(19, 2)
```
