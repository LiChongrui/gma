---
title: FieldType
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.FieldType</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">FieldType</span><span style="font-style: italic; color: black;font-size: 130%;">(name = <span style="color:#48566B">None</span>, dtype = <span style="color:#48566B">"String"</span>):</span></span>

<p>The definition of one field: name, data type, width and precision.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>name</b> =: <code style="text-indent: 0em;">str or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Name of the field. None for the name of the data type.</p>
<p style="margin-left: 2em;"><b>dtype</b> =: <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'String'</span>. </p>
<p style="margin-left: 4em;">Data type of the field. Valid names are 'Integer',</p>
<p style="margin-left: 4em;">'IntegerList', 'Integer64', 'Integer64List', 'Real', 'RealList',</p>
<p style="margin-left: 4em;">'String', 'StringList', 'WideString', 'WideStringList',</p>
<p style="margin-left: 4em;">'Binary', 'Date', 'Time' and 'DateTime'.</p>

## Example

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ftype = ly.ftypes[2]

print(ftype)
print(ftype.name, ftype.ftype, ftype.width, ftype.precision)
```

```text
"AREA_KM2" - Type:"Real", Width:12, Precision:2
AREA_KM2 Real 12 2
```

## Method

### set_precision<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(precision)</span>

<p>Set the number of decimal digits of this field.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>precision</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">The digits after the decimal point.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

ftype = gio.FieldType('AREA_KM2', 'Real')

print('before:', ftype)
ftype.set_precision(4)
print('after :', ftype)
```

```text
before: "AREA_KM2" - Type:"Real", Width:0, Precision:0
after : "AREA_KM2" - Type:"Real", Width:0, Precision:4
```

### set_type<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(f_dtype)</span>

<p>Set the data type of this field.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>f_dtype</b>: <code style="text-indent: 0em;">str or int</code>. </p>
<p style="margin-left: 4em;">The new data type, such as 'Integer', or its code.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

ftype = gio.FieldType('CODE', 'String')

print('before:', ftype)
ftype.set_type('Integer')
print('after :', ftype)
```

```text
before: "CODE" - Type:"String", Width:0, Precision:0
after : "CODE" - Type:"Integer", Width:0, Precision:0
```

### set_width<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(width)</span>

<p>Set the width of this field in characters.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>width</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">The new width.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

ftype = gio.FieldType('NAME', 'String')

print('before:', ftype)
ftype.set_width(24)
print('after :', ftype)
```

```text
before: "NAME" - Type:"String", Width:0, Precision:0
after : "NAME" - Type:"String", Width:24, Precision:0
```

## Property

|Property|Type|Description|
| --- | --- | --- |
| `name` | str | Name of the field |
| `ftype` | str | Data type of the field |
| `width` | int | Width of the field in characters |
| `precision` | int | Number of decimal digits |
| `default` | str or None | Default value of the field |

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ftype = ly.ftypes[2]

print('name     :', ftype.name)
print('type     :', ftype.ftype)
print('width    :', ftype.width)
print('precision:', ftype.precision)
print('default  :', ftype.default)
```

```text
name     : AREA_KM2
type     : Real
width    : 12
precision: 2
default  : None
```
