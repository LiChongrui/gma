---
title: VirtualVectorGeoDatabase
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.VirtualVectorGeoDatabase</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">VirtualVectorGeoDatabase</span><span style="font-style: italic; color: black;font-size: 130%;">(gma_lys, **kwargs):</span></span>

<p>A GeoDatabase built from several layers, all of them kept in memory as one database.</p>
<p>Every property and method is inherited from GeoDatabase, see the <a href="/docs/UserGuide/gio/GeoDatabase.html">GeoDatabase page</a>.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>gma_lys</b>: <code style="text-indent: 0em;">str, GeoDatabase, Layer or list</code>. </p>
<p style="margin-left: 4em;">Layers, databases or paths to combine.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Options of the layer, such as its name.</p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
vdb = gio.VirtualVectorGeoDatabase([ly])

print(type(vdb).__name__, vdb.layer_names)
print('features:', len(vdb.get_layer(0)))
```

```text
VirtualVectorGeoDatabase ['vec_counties']
features: 6
```
