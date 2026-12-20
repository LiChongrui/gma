---
title: list_dir
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.etools.list_dir</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">list_dir</span><span style="font-style: italic; color: black;font-size: 120%;">(in_path, recursive = <span style="color:#48566B">False</span>):</span></span>

<p>List all files or dirs (include memory path)!</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>in_path</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The input file path.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>recursive </b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether match any files and zero or more directories and subdirectories.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bytes</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import etools, sample_data

dem = sample_data.path('dem')
files = etools.list_dir(dem)
print(len(files), files[0].split('\\')[-1])
```

```text
1 grid_dem.tif
```
