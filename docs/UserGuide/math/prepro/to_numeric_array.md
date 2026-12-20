---
title: to_numeric_array
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.prepro.to_numeric_array</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">to_numeric_array</span><span style="font-style: italic; color: black;font-size: 120%;">(data):</span></span>

<p>Force the input into a numeric array, unconvertible values become nan.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">All data types</code>. </p>
<p style="margin-left: 4em;">Data that needs to be transformed.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
y_i=
\begin{cases}
x_i, & \mathrm{kind}(\mathbf{x})\in\{\mathrm{i},\,\mathrm{f},\,\mathrm{c}\} \\[4pt]
\mathrm{NaN}, & \text{coercion of }x_i\text{ fails}
\end{cases}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x<sub>i</sub></b>: input element.</p>
<p style="margin-left: 2em;"><b>y<sub>i</sub></b>: output element.</p>
<p style="margin-left: 2em;"><b>kind(x)</b>: NumPy dtype kind of the input array; i = integer,
f = floating, c = complex.</p>
<p style="margin-left: 2em;"><b>NaN</b>: value assigned to elements that cannot be coerced
to a number.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma.math import prepro

data = ['12.5', '8', '20.75']
arr = prepro.to_numeric_array(data)
print(arr)
```

```text
[12.5   8.   20.75]
```
