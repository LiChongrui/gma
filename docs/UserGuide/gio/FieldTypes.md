---
title: FieldTypes
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.FieldTypes</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">FieldTypes</span><span style="font-style: italic; color: black;font-size: 130%;">(ftypes = <span style="color:#48566B">None</span>):</span></span>

<p>The field definitions of a vector data, kept in order.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ftypes</b> =: <code style="text-indent: 0em;">list or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Field definitions to hold. Each item is a FieldType, or a pair</p>
<p style="margin-left: 4em;">of (name, data type). None for an empty set.</p>

<p>A set is also a sequence: <code>len(ftypes)</code>, <code>ftypes[i]</code> and iteration return <a href="/docs/UserGuide/gio/FieldType.html">FieldType</a> objects.</p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ftypes = ly.ftypes

print(len(ftypes))
print(ftypes.names)
print(ftypes.ftypes)
```

```text
3
['NAME', 'CODE', 'AREA_KM2']
['String', 'Integer', 'Real']
```

## Method

### add_ftype<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ftype)</span>

<p>Add one field definition to this set.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>ftype</b>: <code style="text-indent: 0em;">FieldType</code>. </p>
<p style="margin-left: 4em;">The field definition to add.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

ftypes = gio.FieldTypes([('NAME', 'String')])
ftypes.add_ftype(gio.FieldType('CODE', 'Integer'))

print(len(ftypes))
print(ftypes.names)
```

```text
2
['NAME', 'CODE']
```

## Property

|Property|Type|Description|
| --- | --- | --- |
| `names` | list | Name of every field |
| `ftypes` | list | Data type of every field |

```python
from gma import gio

ftypes = gio.FieldTypes([('NAME', 'String'),
                         ('CODE', 'Integer')])

print(ftypes[0])
for ftype in ftypes:
    print(ftype.name, end=' ')
print()
```

```text
"NAME" - Type:"String", Width:0, Precision:0
NAME CODE 
```
