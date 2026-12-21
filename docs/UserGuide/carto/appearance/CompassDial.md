---
title: CompassDial
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.appearance.CompassDial</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">CompassDial</span><span style="font-style: italic; color: black;font-size: 130%;">(texts = <span style="color:#48566B">"N"</span>, poly_size = <span style="color:#48566B">2.5</span>, pad = <span style="color:#48566B">0.2</span>, ticks = <span style="color:#48566B">12</span>, tick_size = <span style="color:#48566B">0.18</span>, **kwargs):</span></span>

<p>A rim of inward ticks around a solid arrow.</p>
<p><img src="/img/carto/compass_dial.png" width="150"></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>texts</b> = <code style="text-indent: 0em;">str or list</code>. <span style="color:#48566B;"> Default 'N'</span>. </p>
<p style="margin-left: 4em;">The direction label. Only the first item is used when a list is given.</p>
<p style="margin-left: 2em;"><b>poly_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2.5</span>. </p>
<p style="margin-left: 4em;">The width of the arrow head, as a multiple of the text width.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The gap between the text and the shape, then between the other texts.</p>
<p style="margin-left: 2em;"><b>ticks</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 12</span>. </p>
<p style="margin-left: 4em;">The number of ticks on the rim. It has to be a multiple of 4, so the four</p>
<p style="margin-left: 4em;">cardinal ticks are always drawn.</p>
<p style="margin-left: 2em;"><b>tick_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.18</span>. </p>
<p style="margin-left: 4em;">The length of a tick, as a fraction of the radius. The cardinal ticks are a</p>
<p style="margin-left: 4em;">third longer.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters of TextStyles, such as family, size and color.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Note:</p>
<p>The rim and the arrow form the group 'base', the ticks the group 'mark'.</p>
<p>A tick can therefore be styled apart from the dial.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Dial,
                       app_kwargs = {'ticks': 16})
print(ma)
```

```text
<MapAppearance:compass-CompassDial>
```

## Related

<p><a href="./Composs.html">Composs</a>: the catalog every built-in
<p>member sits in. <a href="./Appearance.html">Appearance</a>: the contract
<p>behind every appearance. <a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>:
<p>where an appearance is placed.</p>
