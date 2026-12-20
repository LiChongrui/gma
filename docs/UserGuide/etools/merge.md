---
title: merge
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.etools.merge</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">merge</span><span style="font-style: italic; color: black;font-size: 120%;">(in_srcs, out_dst, **kwargs):</span></span>

<p>Merge all layers.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_srcs</b>: <code style="text-indent: 0em;">str||list</code>. </p>
<p style="margin-left: 4em;">The input vector items(file, layer or it's list).</p>
<p style="margin-left: 2em;"><b>out_dst</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The output vector file path.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>**kwargs</b>: </p>
<p style="margin-left: 4em;">Other parameters passed to translate.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Layer</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import etools, gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
merged = etools.merge([ly, ly], 'counties_merged.gpkg')
print(len(merged))
```

```text
12
```
