---
title: Composs
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.inres.Composs</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[instance] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Composs</span></span>

<p>Catalog of the built-in compass appearances. Every member is an appearance class, so</p>
<p>give the member itself (not an instance) to <code>MapFrame.add_appearance</code>, or</p>
<p>pass the extra parameters through <code>app_kwargs</code> of that method.</p>
<p>Main entry: <code>from gma.carto import inres</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Members:</p>

|Style|Shape|
|---|---|
|<a href="./CompassArrow.html"><img src="/img/carto/compass_arrow.png" width="90"><br><strong>Arrow</strong></a>|A two-tone north arrow: black on one side, white on the other.|
|<a href="./CompassBullseye.html"><img src="/img/carto/compass_bullseye.png" width="90"><br><strong>Bullseye</strong></a>|Two concentric rings, drawn as outlines, around a solid arrow.|
|<a href="./CompassChevron.html"><img src="/img/carto/compass_chevron.png" width="90"><br><strong>Chevron</strong></a>|A dart shaped arrow, with a V notch cut into its base.|
|<a href="./CompassCross.html"><img src="/img/carto/compass_cross.png" width="90"><br><strong>Cross</strong></a>|Four arrowheads pointing outward, kept apart from the centre by a gap.|
|<a href="./CompassDial.html"><img src="/img/carto/compass_dial.png" width="90"><br><strong>Dial</strong></a>|A thin rim with inward ticks, and a solid arrow in the middle.|
|<a href="./CompassNeedle.html"><img src="/img/carto/compass_needle.png" width="90"><br><strong>Needle</strong></a>|A magnetic needle, black in the north half, with a cross bar at its waist.|
|<a href="./CompassRose.html"><img src="/img/carto/compass_rose.png" width="90"><br><strong>Rose</strong></a>|An eight point rose labelled N, W, S and E, four arms black and four white.|
|<a href="./CompassStar.html"><img src="/img/carto/compass_star.png" width="90"><br><strong>Star</strong></a>|A four point star, one half of every point black and the other white.|

<p>Each picture is the real output of the member with its default</p>
<p>parameters. The parameters of a member are on its own page, the</p>
<p>three it shares with the rest are on CompassBase.</p>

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
<p><a href="./Appearance.html">Appearance</a> for the full contract and a worked</p>
<p>example of a hand made compass.</p>

## Related

<p><a href="./Appearance.html">Appearance</a>: the contract behind every
<p>appearance, and how to register one of your own.
<p><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an
<p>appearance is placed.</p>
