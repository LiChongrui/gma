---
title: PValue
date: 2026-11-21
---

<p style="font-size: 120%;font-weight: bold;">gma.climet.diagnosis.PValue</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">PValue</span><span style="font-style: italic; color: black;font-size: 120%;">(data, test = <span style="color:#48566B">"Pettitt"</span>, axis = <span style="color:#48566B">None</span>, method = <span style="color:#48566B">"Q"</span>, n_sim = <span style="color:#48566B">1000</span>, seed = <span style="color:#48566B">None</span>):</span></span>

<p>Monte-Carlo (permutation) p value for the homogeneity tests, for the cases where the asymptotic distribution of the statistic should not be trusted.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>data</b>: <code style="text-indent: 0em;">array</code>. </p>
<p style="margin-left: 4em;">Data to be tested.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>test </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Pettitt'</span>. </p>
<p style="margin-left: 4em;">Test to be evaluated. Supported tests include:</p>
<p style="margin-left: 6em;">'Pettitt', 'SNHT', 'Buishand'.</p>
<p style="margin-left: 2em;"><b>axis </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Calculation axis. If not set (None), multidimensional data will be expanded to 1 dimension for calculation.</p>
<p style="margin-left: 2em;"><b>method </b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'Q'</span>. </p>
<p style="margin-left: 4em;">Buishand method, used only when test = Buishand. Supported methods include:</p>
<p style="margin-left: 6em;">'Q', 'Range', 'LL Ratio', 'U'.</p>
<p style="margin-left: 2em;"><b>n_sim </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 1000</span>. </p>
<p style="margin-left: 4em;">Number of permutations.</p>
<p style="margin-left: 2em;"><b>seed </b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Random seed for reproducible permutations.</p>

## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
\begin{aligned}
\hat{p} &= \frac{1 + \#\left\{\, s^{*}_{b} \ge s \,\right\}}{1 + B}, \quad b = 1 \ldots B
\end{aligned}
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>
<p style="margin-left: 2em;"><b>s</b>: statistic observed on the series; <b>s<sup>*</sup><sub>b</sub></b>: the same statistic recomputed on the b-th random permutation of the same values; <b>B</b>: n_sim. The p value is the share of permutations that reach the observed statistic, with one added to both counts so that it never reaches zero.</p>
<p style="margin-left: 2em;">The null hypothesis is that the series is exchangeable, so the p value assumes no distribution at all. The statistic is recomputed after shuffling the values, which keeps the marginal distribution intact and destroys the order.</p>
<p style="margin-left: 2em;">The permutation destroys serial correlation, so for a strongly autocorrelated series the p value is anti-conservative: the real series behaves less freely than its permutations. This is the same caveat as the asymptotic p values of Pettitt and Buishand, only easier to see here.</p>
<p style="margin-left: 2em;">The statistic and the change point position do not depend on the number of permutations; only the p value does. Set seed when the value has to be reproducible.</p>
<p style="margin-left: 2em;">The count uses (1 + hits) / (1 + B) rather than hits / B, which keeps the p value strictly positive so that it can be used in a log-likelihood or compared with alpha without producing a zero.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p><b>Type</b>: <code style="text-indent: 0em;">namedtuple</code>. </p>
<p style="margin-left: 4em;"><b>p</b>: Permutation p value.</p>
<p style="margin-left: 4em;"><b>stat</b>: Observed statistic.</p>
<p style="margin-left: 4em;"><b>loc</b>: Probable change point location index (Start from 1).</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>
<p style="text-indent: 2em;">Pettitt A N. A non-parametric approach to the change-point problem[J]. Journal of the Royal Statistical Society: Series C, 1979, 28(2): 126-135.</p>
<p style="text-indent: 2em;">Buishand T A. Some methods for testing the homogeneity of rainfall records[J]. Journal of Hydrology, 1982, 58(1-2): 11-27.</p>

## Example

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import sample_data
from gma.climet import diagnosis

d = sample_data.get('monthly')
pre = d.data['pr']
ann = pre.reshape(30, 12).sum(axis = 1)
res = diagnosis.PValue(ann, test = 'Pettitt', seed = 2026)
print('p %.4f  loc %d' % (res.p, res.loc))
```

```text
p 0.0240  loc 10
```
