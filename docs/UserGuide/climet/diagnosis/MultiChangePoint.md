---
title: MultiChangePoint
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.MultiChangePoint</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">MultiChangePoint</span><span style="font-style: italic; color: black;font-size: 120%;">(data, axis = <span style="color:#48566B">None</span>, alpha = <span style="color:#48566B">0.05</span>, min_size = <span style="color:#48566B">10</span>, max_segments = <span style="color:#48566B">None</span>):</span></span>

<p>Detect multiple change points in a series by binary segmentation, splitting a segment only when the Pettitt test on it is significant.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>alpha </b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.05</span>. </p>
<p style="margin-left: 4em;">Significance level. A segment is split only when the Pettitt test on it gives p &lt; alpha.</p>
<p style="margin-left: 2em;"><b>min_size </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 10</span>. </p>
<p style="margin-left: 4em;">Minimum length of a segment. A candidate point is rejected when either side is shorter than this, which is what keeps the recursion from cutting noise into pieces.</p>
<p style="margin-left: 2em;"><b>max_segments </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Upper limit of the number of change points. Default(None) means no limit.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
U_{k} &= \sum_{i=1}^{k} \sum_{j=k+1}^{n} \operatorname{sgn}\!\left(x_j - x_i\right), \quad
K = \arg\max_{k} \left|U_{k}\right| \\[4pt]
\text{split }[a,\,b) \text{ at } K \;\Longleftrightarrow\;
p_{\text{Pettitt}}\!\left(x_{a:b}\right) < \alpha \;\wedge\; \min\!\left(K-a,\; b-K\right) \ge m
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>U<sub>k</sub></b>: Pettitt statistic of a sub-segment, the Mann-Whitney count of the two sides of the candidate point k; <b>K</b>: the point that maximizes its absolute value; <b>m</b>: min_size; <b>&alpha;</b>: the significance level of the split.</p>
<p style="margin-left: 2em;">The recursion looks at the whole series, splits it at the most significant point, and then repeats on each half with the same three controls. Splitting stops when no segment has a significant point or when a candidate is too close to either end.</p>
<p style="margin-left: 2em;">The method assumes a piecewise constant series, that is, breaks in the mean. A series carrying a persistent trend has a significant Pettitt point inside almost every segment, so binary segmentation of it returns a run of spurious change points. Run <b>MannKendallTrend</b> first and treat the segments with care when a trend is present.</p>
<p style="margin-left: 2em;"><b>loc</b> values start from 1 and are the position of the last observation of the segment before the break, which is also where the next segment starts; <b>bounds</b> runs from 0 to the length of the series and contains those positions, so the segments are bounds[0:1], bounds[1:2], and so on.</p>
<p style="margin-left: 2em;">The three controls are what make the result reproducible: with a loose alpha or a small min_size the recursion will happily split an ordinary noisy series into many segments.</p>
<p style="margin-left: 2em;">For a single series the three fields hold arrays directly; for multidimensional data each element holds the result of one series.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;"><b>loc</b>: Index of the change points, starting from 1, in time order. Each value is the position of the last observation of the segment before the break, which is also where the next segment starts.</p>
<p style="margin-left: 4em;"><b>p</b>: Pettitt p value at each change point.</p>
<p style="margin-left: 4em;"><b>bounds</b>: Segment boundaries, from 0 through the length of the series.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Pettitt A N. A non-parametric approach to the change-point problem[J]. Journal of the Royal Statistical Society: Series C, 1979, 28(2): 126-135.</p>
<p style="text-indent: 2em;">Scott A J, Knott M. A cluster analysis method for grouping means in the analysis of variance[J]. Biometrics, 1974, 30(3): 507-512.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.climet import diagnosis

d = sample_data.get('monthly')
pre = d.data['pr']
ann = pre.reshape(30, 12).sum(axis = 1)
res = diagnosis.MultiChangePoint(ann)
print(res.loc)
print(res.bounds)
```

```text
[10]
[ 0 10 30]
```
