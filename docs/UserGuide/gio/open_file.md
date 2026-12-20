---
title: open_file
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.open_file</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">open_file</span><span style="font-style: italic; color: black;font-size: 120%;">(in_src, flag = <span style="color:#48566B">None</span>, allowed_drivers = <span style="color:#48566B">[]</span>, open_options = <span style="color:#48566B">[]</span>, sibling_files = <span style="color:#48566B">[]</span>):</span></span>

<p>Open a raster or vector file as a GeoDatabase.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_src</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">Path of the file to open.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>flag</b> = <code style="text-indent: 0em;">int or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Opening flag, None to choose it automatically.</p>
<p style="margin-left: 2em;"><b>allowed_drivers</b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Driver names allowed to open the file.</p>
<p style="margin-left: 2em;"><b>open_options</b> = <code style="text-indent: 0em;">dict or list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Open options as name=value pairs.</p>
<p style="margin-left: 2em;"><b>sibling_files</b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Auxiliary files that belong to the file.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">GeoDatabase</code>. </p>

## Example

```python
from gma import gio, sample_data

db = gio.open_file(sample_data.path('counties'))

print(type(db).__name__, db.driver)
print('layers:', db.layer_names)
print('count :', db.layer_count)
```

```text
GeoDatabase ESRI Shapefile - Vector
layers: ['vec_counties']
count : 1
```
