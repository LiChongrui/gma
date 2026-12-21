---
title: Appearance
date: 2026-12-21
---


<p style="font-size: 120%;font-weight: bold;">gma.carto.appearance</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[module] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">appearance</span></span>

<p>A map appearance is anything that draws itself in a corner of a map frame: a compass,</p>
<p>a scale bar, a legend or a small decoration of your own. <code>MapFrame.add_appearance</code></p>
<p>places it, and the same contract drives the built-in styles and your own ones.</p>
<p>Main entry: <code>from gma.carto import appearance</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Contents:</p>
<p style="margin-left: 2em;"><b>MapAppearanceBase</b>: the contract every appearance follows.</p>
<p style="margin-left: 2em;"><b>build</b>: what your class returns.</p>
<p style="margin-left: 2em;"><b>Style tables</b>: the two dicts that style the result.</p>
<p style="margin-left: 2em;"><b>register_appearance</b>: make your class reachable by name.</p>
<p style="margin-left: 2em;"><b>CompassBase</b> and <b>ScaleBarBase</b>: the two mid level bases.</p>

## MapAppearanceBase

<p>Subclass <code>MapAppearanceBase</code> and write <code>build</code>. Nothing else is</p>
<p>required, and the three parts below are what <code>MapAppearance</code> reads back.</p>

<p style="margin-left: 2em;"><b>mtype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'custom'</span>. </p>
<p style="margin-left: 4em;">The kind of the appearance. It is shown by <code>str()</code> and it is the key</p>
<p style="margin-left: 4em;">of <code>MapFrame._map_appearances</code>, so all compasses share one kind.</p>
<p style="margin-left: 2em;"><b>_def_geom_style</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {}</span>. </p>
<p style="margin-left: 4em;">Group name -> collection keywords, see <b>Style tables</b>.</p>
<p style="margin-left: 2em;"><b>_def_text_style</b> = <code style="text-indent: 0em;">dict</code>. <span style="color:#48566B;"> Default {}</span>. </p>
<p style="margin-left: 4em;">Group name -> text keywords, see <b>Style tables</b>.</p>
<p style="margin-left: 2em;"><b>build</b>() = <code style="text-indent: 0em;">dict or artist</code>. </p>
<p style="margin-left: 4em;">The only method you must write, see <b>build</b> below.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional (every appearance):</p>
<p style="margin-left: 2em;"><b>map_frame</b> = <code style="text-indent: 0em;">MapFrame</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">The frame to draw in. <code>MapAppearance</code> fills it in, so pass it only when you</p>
<p style="margin-left: 4em;">build an appearance by hand. Default(None) works in relative 0 ~ 1 coordinates.</p>
<p style="margin-left: 2em;"><b>loc</b> = <code style="text-indent: 0em;">tuple</code>. <span style="color:#48566B;"> Default (0, 0)</span>. </p>
<p style="margin-left: 4em;">The relative position (0 ~ 1) of the lower left corner, see</p>
<p style="margin-left: 4em;"><a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>.<code>add_appearance</code>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Helper:</p>
<p style="margin-left: 2em;"><b>_frame_span_</b>(pad = 0.1) = <code style="text-indent: 0em;">tuple</code>. </p>
<p style="margin-left: 4em;">Turn the footprint of the appearance into <code>(crs, (x, y), pads, length)</code>:</p>
<p style="margin-left: 4em;">the crs of the frame, the lower left corner in that crs, the pads in the same</p>
<p style="margin-left: 4em;">units and the usable length of the appearance. It is what a scale bar needs, and</p>
<p style="margin-left: 4em;">a compass may ignore it and lay out its geometry in relative units.</p>

## build

<p><code>build</code> returns the artists of one plot, and <code>MapAppearance</code> normalises</p>
<p>them to their own bounds afterwards, so the coordinates may start anywhere.</p>

<p style="margin-left: 2em;"><b>dict</b>: group name -> element. </p>
<p style="margin-left: 4em;">An element is a collection, a <code>PlotText</code>, or a list of them. The group</p>
<p style="margin-left: 4em;">only names a slot in the two style tables.</p>
<p style="margin-left: 2em;"><b>artist or list</b>: </p>
<p style="margin-left: 4em;">A bare element is taken as group 'base', which is what the compasses return.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Rules:</p>
<p style="margin-left: 2em;"><b>Only gma collections</b>: </p>
<p style="margin-left: 4em;">Use <code>appearance.PolyCollection</code> and <code>appearance.LineCollection</code> and set</p>
<p style="margin-left: 4em;">their <code>_paths</code>, a list of <code>matplotlib.path.Path</code>. They carry the bounds that</p>
<p style="margin-left: 4em;"><code>MapAppearance</code> reads to scale the sub axes, a raw matplotlib collection does not.</p>
<p style="margin-left: 2em;"><b>Leave empty groups out</b>: </p>
<p style="margin-left: 4em;">A collection without a path has no bounds and breaks the layout. Skip the group</p>
<p style="margin-left: 4em;">instead of adding an empty collection to it.</p>
<p style="margin-left: 2em;"><b>Closed paths need a repeated point</b>: </p>
<p style="margin-left: 4em;">The code 79 of <code>matplotlib.path.Path</code> is CLOSEPOLY and it consumes its vertex,</p>
<p style="margin-left: 4em;">so repeat the first point and use the codes <code>[1, 2, 2, 2, 79]</code> for a filled quad.</p>
<p style="margin-left: 2em;"><b>Text as text</b>: </p>
<p style="margin-left: 4em;">A <code>PlotText</code> is an annotation at a point of the frame. It stays readable at any</p>
<p style="margin-left: 4em;">size. A compass instead converts its letters to paths, so they scale with the arrow.</p>

## Style tables

<p>Both tables are keyed by the group names of <code>build</code>, and each entry is a dict of</p>
<p>matplotlib keywords. A group without an entry is drawn with the matplotlib defaults.</p>

<p style="margin-left: 2em;"><b>_def_geom_style</b>: </p>
<p style="margin-left: 4em;">Keywords of <code>matplotlib.collections.Collection</code>, such as <code>facecolors</code>,</p>
<p style="margin-left: 4em;"><code>edgecolors</code>, <code>linewidths</code> and <code>capstyle</code>. A list of colors is applied per path.</p>
<p style="margin-left: 2em;"><b>_def_text_style</b>: </p>
<p style="margin-left: 4em;">Keywords of <code>matplotlib.text.Text</code>, such as <code>ha</code>, <code>va</code>, <code>color</code> and</p>
<p style="margin-left: 4em;"><code>fontproperties</code>.</p>

<p>One plot can override a group without touching the class, for example</p>
<p><code>add_appearance('CompassStar', coll_prop_base = {'edgecolors': 'grey'},</code></p>
<p><code>text_prop_base = {'color': 'grey'})</code>. The keywords of <code>plot</code> win over the style</p>
<p>tables, and they only last for that plot.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">The two mid level bases:</p>
<p style="margin-left: 2em;"><b>CompassBase</b>: </p>
<p style="margin-left: 4em;">Adds <code>texts</code>, <code>poly_size</code>, <code>pad</code> and a <code>TextStyles</code> built from the remaining</p>
<p style="margin-left: 4em;">keywords, plus <code>_get_text_patch_</code> that turns a letter into a path.</p>
<p style="margin-left: 2em;"><b>ScaleBarBase</b>: </p>
<p style="margin-left: 4em;">Adds <code>unit</code>, <code>pad</code> and <code>length</code>, the <code>unit</code> -> distance conversion in</p>
<p style="margin-left: 4em;"><code>_distance_</code>, and the same <code>TextStyles</code> handling. Subclass it for a new bar and</p>
<p style="margin-left: 4em;">you only draw the geometry.</p>

## register_appearance

<p>An appearance is reached by a name, and the name is the class name. Register your class</p>
<p>once, then <code>add_appearance</code> accepts it as a string like the built-in ones.</p>

<p style="margin-left: 2em;"><b>*appearances</b> = <code style="text-indent: 0em;">type</code>. </p>
<p style="margin-left: 4em;">The appearance classes, see <code>MapAppearanceBase</code>. A class without <code>build</code> is</p>
<p style="margin-left: 4em;">refused.</p>
<p style="margin-left: 2em;"><b>overwrite</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether a class may take a name that is already registered. Default(False) raises,</p>
<p style="margin-left: 4em;">so a typo in a class name cannot silently shadow a built-in style.</p>
<p style="margin-left: 2em;"><b>Return</b>: <code style="text-indent: 0em;">tuple of str</code>. </p>
<p style="margin-left: 4em;">The registered names, in the order given.</p>

## Example: a custom compass

<p>Two closed quads are enough. The codes <code>[1, 2, 2, 2, 79]</code> close the outline, and</p>
<p><code>_def_geom_style</code> decides the two tones.</p>

```python
import matplotlib.path as mpath

from gma.carto import appearance
from gma.carto.plot import MapFrame

class CompassCrosshair(appearance.MapAppearanceBase):
    '''A narrow cross of four points, with a letter above it.'''

    mtype = 'compass'

    _def_geom_style = {'base': dict(edgecolors = 'black', linewidths = 0.2,
                                    facecolors = ['black', 'white'])}

    def build(self):
        cross = appearance.PolyCollection()
        cross._paths = [
            mpath.Path([(0.0, 0.0), (0.05, 0.35), (0.10, 0.0), (0.05, 0.35),
                        (0.0, 0.0)], [1, 2, 2, 2, 79]),
            mpath.Path([(0.05, 0.35), (0.05, 0.0), (0.0, 0.35), (0.10, 0.35),
                        (0.05, 0.35)], [1, 2, 2, 2, 79])]
        return cross

print(appearance.register_appearance(CompassCrosshair))

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
ma = mf.add_appearance(CompassCrosshair, loc = (0.1, 0.7), size = 0.08)
print(ma)
```

```text
('CompassCrosshair',)
<MapAppearance:compass-CompassCrosshair>
```

## Example: a custom scale bar

<p>Subclass <code>ScaleBarBase</code> to keep the unit conversion. <code>_frame_span_</code> gives the</p>
<p>corner and the length in map units, <code>_distance_</code> gives the true length of the bar, and</p>
<p>the group names match the default style table.</p>

```python
import matplotlib.path as mpath

from gma.carto import appearance
from gma.carto.plot import MapFrame

class ScaleBarBracket(appearance.ScaleBarBase):
    '''A baseline with two end strokes and the two end labels.'''

    def build(self):
        mcrs, mloc, mpads, mlength = self._frame_span_(self._pad)
        x0, y0 = mloc
        h = mlength * 0.08
        dis = self._distance_(mcrs, mloc, mlength)

        main = appearance.LineCollection()
        main._paths = [
            mpath.Path([(x0, y0), (x0 + mlength, y0)], [1, 2]),
            mpath.Path([(x0, y0), (x0, y0 + h)], [1, 2]),
            mpath.Path([(x0 + mlength, y0), (x0 + mlength, y0 + h)], [1, 2])]

        y = y0 + h + mpads[0]
        labels = [appearance.PlotText(x0 + mlength * s, y, f'{round(s * dis, 1):g}')
                  for s in (0.0, 1.0)]
        unit = appearance.PlotText(x0 + mlength + mpads[0], y0, self._unit)

        return {'main': main, 'label': labels, 'unit': unit}

print(appearance.register_appearance(ScaleBarBracket))

mf = MapFrame(bounds = [93.9, 39.4, 94.1, 39.6])
mb = mf.add_appearance(ScaleBarBracket, loc = (0.1, 0.1),
                       app_kwargs = {'unit': 'km', 'length': 0.4})
print(mb)
```

```text
('ScaleBarBracket',)
<MapAppearance:scale bar-ScaleBarBracket>
```

## Related

<p><a href="/docs/UserGuide/carto/inres/Composs.html">Composs</a>: the three built-in</p>
<p>compasses. <a href="/docs/UserGuide/carto/inres/ScaleBar.html">ScaleBar</a>: the seven</p>
<p>built-in scale bars. <a href="/docs/UserGuide/carto/MapFrame.html">MapFrame</a>: where an</p>
<p>appearance is placed.</p>
