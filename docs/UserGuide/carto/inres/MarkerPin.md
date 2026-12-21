---
title: MarkerPin
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.MarkerPin</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">MarkerPin</span><span style="font-style: italic; color: black;font-size: 130%;">(head = <span style="color:#48566B">0.6</span>, points = <span style="color:#48566B">24</span>, **kwargs):</span></span>

<p>A map pin, a round head over a tapering tail that ends in a tip.</p>
<p><img src="/img/carto/marker_pin.png" width="150"></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>head</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.6</span>. </p>
<p style="margin-left: 4em;">The radius of the head, as a fraction of the half height of the pin.</p>
<p style="margin-left: 2em;"><b>points</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 24</span>. </p>
<p style="margin-left: 4em;">The number of vertices along the arc of the head, at least three.</p>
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

marker = inres.MarkerPath.Pin()
print(marker, marker.vertices.shape)
```

```text
Pin (34, 2)
```

## Related

<p><a href="./MarkerPath.html">MarkerPath</a>: the catalog every built-in shape sits in, and the parameters they share.</p>
<p><a href="/docs/UserGuide/carto/GeometryStyles.html">GeometryStyles</a>: where <code>pointmarkers</code> takes a shape.</p>
<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where the styled features are drawn.</p>
