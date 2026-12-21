---
title: Composs
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.Composs</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Composs</span></span>

<p>Catalog of the built-in compass appearances. Every member is an appearance</p>
<p>class, so give the member itself (not an instance) to <code>MapFrame.add_appearance</code>,</p>
<p>or pass the extra parameters through <code>app_kwargs</code> of that method.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>

|Style|Shape|
|---|---|
|<img src="/img/carto/compass_arrow.png" width="90"><br>**Arrow**|A single north arrow in two tones, black on one side and white on the other. It is the default compass of a map frame.|
|<img src="/img/carto/compass_bullseye.png" width="90"><br>**Bullseye**|Two concentric rings around a solid arrow.|
|<img src="/img/carto/compass_chevron.png" width="90"><br>**Chevron**|A dart shaped arrow with a V notch cut into its base.|
|<img src="/img/carto/compass_cross.png" width="90"><br>**Cross**|Four arrowheads pointing outward on the cardinal directions, kept apart from the centre by a gap.|
|<img src="/img/carto/compass_dial.png" width="90"><br>**Dial**|A thin rim with inward ticks and a solid arrow, the ticks are their own group.|
|<img src="/img/carto/compass_needle.png" width="90"><br>**Needle**|A magnetic needle, black in the north half, with a cross bar at its waist.|
|<img src="/img/carto/compass_rose.png" width="90"><br>**Rose**|An eight point rose labelled N, W, S and E, four arms black and four white.|
|<img src="/img/carto/compass_star.png" width="90"><br>**Star**|A four point star, labelled N. Every point is black on one side of its axis and white on the other.|

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (every member):</p>
<p style="margin-left: 2em;"><b>texts</b> = <code style="text-indent: 0em;">str or list</code>. <span style="color:#48566B;"> Default 'N'</span>. </p>
<p style="margin-left: 4em;">The direction text of the compass. Every member but Rose uses the first item</p>
<p style="margin-left: 4em;">only, Rose takes four items in the order north, west, south and east.</p>
<p style="margin-left: 2em;"><b>poly_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 2.5</span>. </p>
<p style="margin-left: 4em;">Width of the arrow head, as a multiple of the text width.</p>
<p style="margin-left: 2em;"><b>pad</b> = <code style="text-indent: 0em;">float or list</code>. <span style="color:#48566B;"> Default 0.2</span>. </p>
<p style="margin-left: 4em;">The gap between the text and the arrow head, then between the other texts.</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to <code>TextStyles</code>, such as family, size and color.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (Bullseye):</p>
<p style="margin-left: 2em;"><b>rings</b> = <code style="text-indent: 0em;">tuple of float</code>. <span style="color:#48566B;"> Default (1.0, 0.72)</span>. </p>
<p style="margin-left: 4em;">The radii of the two rings, as two multiples of the outer radius.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (Dial):</p>
<p style="margin-left: 2em;"><b>ticks</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 12</span>. </p>
<p style="margin-left: 4em;">The number of ticks on the rim. It has to be a multiple of 4, so the four</p>
<p style="margin-left: 4em;">cardinal ticks are always drawn.</p>
<p style="margin-left: 2em;"><b>tick_size</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.18</span>. </p>
<p style="margin-left: 4em;">The length of a tick, as a fraction of the radius. The cardinal ticks are a</p>
<p style="margin-left: 4em;">third longer.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(inres.Composs.Arrow)
mb = mf.add_appearance(inres.Composs.Dial, loc = (0.7, 0),
                       app_kwargs = {'ticks': 16})
print(ma)
print(mb)
```

```text
<MapAppearance:compass-CompassArrow>
<MapAppearance:compass-CompassDial>
```

## Custom

<p>Subclass <code>MapAppearanceBase</code> and register the class, see</p>
<p><a href="./Appearance.md">Appearance</a> for the full contract and a worked example of a</p>
<p>hand made compass.</p>
