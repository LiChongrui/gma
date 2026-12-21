---
title: MarkerInfinity
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.MarkerInfinity</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">MarkerInfinity</span><span style="font-style: italic; color: black;font-size: 130%;">(height = <span style="color:#48566B">0.8</span>, points = <span style="color:#48566B">50</span>, **kwargs):</span></span>

<p>An infinity sign, the lemniscate of Gerono.</p>
<p><img src="/img/carto/marker_infinity.png" width="150"></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>height</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.8</span>. </p>
<p style="margin-left: 4em;">The height of the two lobes, as a fraction of the width of the sign.</p>
<p style="margin-left: 2em;"><b>points</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 50</span>. </p>
<p style="margin-left: 4em;">The number of vertices along the curve, at least three.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters of MarkerPathBase, such as size and rotate.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Attributes:</p>
<p style="margin-left: 2em;"><b>name</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The member name of the shape, the class name without its prefix.</p>
<p style="margin-left: 2em;"><b>vertices</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">The vertex array of the shape, after size and rotation are applied.</p>
<p style="margin-left: 2em;"><b>codes</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">The path code of every vertex.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres

marker = inres.MarkerPath.Infinity()
print(marker, marker.vertices.shape)
```

```text
Infinity (50, 2)
```

## Related

<p><a href="./MarkerPath.html">MarkerPath</a>: the catalog every built-in shape sits in, and the parameters they share.</p>
<p><a href="/docs/UserGuide/carto/GeometryStyles.html">GeometryStyles</a>: where <code>pointmarkers</code> takes a shape.</p>
<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where the styled features are drawn.</p>
