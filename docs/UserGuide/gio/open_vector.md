---
title: open_vector
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.open_vector</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">open_vector</span><span style="font-style: italic; color: black;font-size: 120%;">(in_src, name_or_id = <span style="color:#48566B">0</span>, allowed_drivers = <span style="color:#48566B">[]</span>, open_options = <span style="color:#48566B">[]</span>, sibling_files = <span style="color:#48566B">[]</span>):</span></span>

<p>Open one layer of a vector file as a Layer.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_src</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">Path of the vector file.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name_or_id</b> = <code style="text-indent: 0em;">int or str</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Layer id or name inside the file.</p>
<p style="margin-left: 2em;"><b>allowed_drivers</b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Driver names allowed to open the file.</p>
<p style="margin-left: 2em;"><b>open_options</b> = <code style="text-indent: 0em;">dict or list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Open options as name=value pairs.</p>
<p style="margin-left: 2em;"><b>sibling_files</b> = <code style="text-indent: 0em;">list</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Auxiliary files that belong to the file.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Layer</code>. </p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(type(ly).__name__, ly.gtype, len(ly))
print('name  :', ly.name)
print('bounds:', tuple(round(v, 2) for v in ly.bounds))
print('first :', ly.get_feature(0).fields['NAME'])
```

```text
Layer Polygon 6
name  : vec_counties
bounds: (584180.0, 4370940.0, 587780.0, 4374540.0)
first : County 1
```
