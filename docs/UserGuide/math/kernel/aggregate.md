---
title: aggregate
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.math.kernel.aggregate</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">aggregate</span><span style="font-style: italic; color: black;font-size: 120%;">(data, size = <span style="color:#48566B">3</span>, nodata = <span style="color:#48566B">None</span>, axis = <span style="color:#48566B">None</span>, method = <span style="color:#48566B">"Max"</span>):</span></span>

<p>Aggregate an array by non-overlapping windows.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be calculated.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>size </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 3</span>. </p>
<p style="margin-left: 4em;">Window size. Each axis of the output is shortened by this
factor.</p>
<p style="margin-left: 2em;"><b>nodata </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Invalid value in input array. This value will not participate in the aggregation calculation and is automatically set by default (None).</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int||list</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. Automatically expand to all axis by default (None).</p>
<p style="margin-left: 2em;"><b>method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Max'</span>. </p>
<p style="margin-left: 4em;">Aggregation method. Indicate how the value of each output cell is determined.</p>
<p style="margin-left: 4em;">Supported methods include:</p>
<p style="margin-left: 4em;">'Mean', 'Max', 'Min', 'Sum', 'Median'.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
y_j=
\begin{cases}
\operatorname{op}\!\left(\left\{x_{js+k}\mid k=0,\ldots,s-1,\;x_{js+k}\ne v_n\right\}\right),
& x_{j s+\lfloor s/2\rfloor}\ne v_n \\[4pt]
v_n, & \text{otherwise}
\end{cases}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x<sub>i</sub></b>: input element at index i.</p>
<p style="margin-left: 2em;"><b>s</b>: block length (size).</p>
<p style="margin-left: 2em;"><b>j</b>: output cell index; <b>k</b>: offset within the block.</p>
<p style="margin-left: 2em;"><b>v<sub>n</sub></b>: invalid-value flag (nodata).</p>
<p style="margin-left: 2em;"><b>op</b>: reduction function: Mean, Max, Min, Sum, or Median.</p>
<p style="margin-left: 2em;">Blocks are non-overlapping with stride s. Masked values are
excluded from the reduction; if the block center is masked, the output is set to v<sub>n</sub>.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">array</code>. </p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.math import kernel

d = sample_data.get('monthly')
pr = d.data['pr']
agg = kernel.aggregate(pr, size = 2, method = 'Mean')
print(agg.round(2)[:6])
```

```text
[ 7.69 17.24 50.68 18.84 27.71  9.22]
```
