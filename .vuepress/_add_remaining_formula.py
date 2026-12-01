# -*- coding: utf-8 -*-
"""Insert English API formula sections into the remaining GMA UserGuide pages.

The script is idempotent: an existing "## Formula" section is replaced before a
new one is inserted. No verification, comparison, or validation text is added.
"""
import os
import shutil

DOCS = r'D:\github\gma\docs\UserGuide'
BACKUP = r'D:\github\gma\.vuepress'

FLBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>'
NLBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>'
RET_LBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>'
REF_LBL = '<p style="font-size: 120%;color:#9298ED; font-weight: bold;">References:</p>'


PAGES = {}

# ---------------------------------------------------------------- math/correction
PAGES['math/correction/gamma'] = dict(
    formula=r"""
\text{Out}=c\left(\frac{x-x_{\min}}{\Delta x}\right)^{\gamma}\Delta x+x_{\min},
\qquad \Delta x=x_{\max}-x_{\min}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: input value.</p>
<p style="margin-left: 2em;"><b>x<sub>min</sub></b>, <b>x<sub>max</sub></b>: minimum and
maximum of the valid input values.</p>
<p style="margin-left: 2em;"><b>&Delta;x</b>: value range of the valid input data.</p>
<p style="margin-left: 2em;"><b>c</b>: correction factor (constant).</p>
<p style="margin-left: 2em;"><b>&gamma;</b>: gamma exponent (gamma_v).</p>
<p style="margin-left: 2em;">For uint8 input the lookup-table form is used:</p>
""",
    extra_formula=r"""
\text{Out}_{\mathrm{uint8}}=\min\!\left(255,\;255\,c\left(\frac{x}{255}\right)^{\gamma}\right)
""",
)

PAGES['math/correction/log'] = dict(
    formula=r"""
\text{Out}=\log_2\!\left(1+\frac{x-x_{\min}}{\Delta x}\right)\Delta x\,c+x_{\min}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: input value.</p>
<p style="margin-left: 2em;"><b>x<sub>min</sub></b>: minimum of the valid input values.</p>
<p style="margin-left: 2em;"><b>&Delta;x</b>: value range of the valid input data.</p>
<p style="margin-left: 2em;"><b>c</b>: correction factor (constant).</p>
<p style="margin-left: 2em;">When inverse is True, the exponential branch is used:</p>
""",
    extra_formula=r"""
\text{Out}=\left(2^{(x-x_{\min})/\Delta x}-1\right)\Delta x\,c+x_{\min}
""",
)

PAGES['math/correction/sigmoid'] = dict(
    formula=r"""
\text{Out}=\frac{\Delta x}{1+\exp\!\left(c\left(t-\frac{x-x_{\min}}{\Delta x}\right)\right)}+x_{\min}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: input value.</p>
<p style="margin-left: 2em;"><b>x<sub>min</sub></b>, <b>&Delta;x</b>: minimum and range of
the valid input values.</p>
<p style="margin-left: 2em;"><b>c</b>: slope factor inside the exponential (constant).</p>
<p style="margin-left: 2em;"><b>t</b>: cutoff of the S-curve in normalized space (default 0.5).</p>
<p style="margin-left: 2em;">When inverse is True, the complementary branch is used:</p>
""",
    extra_formula=r"""
\text{Out}=\Delta x\left[1-\frac{1}{1+\exp\!\left(c\left(t-\frac{x-x_{\min}}{\Delta x}\right)\right)}\right]+x_{\min}
""",
)

# ---------------------------------------------------------------- math/evaluation
PAGES['math/evaluation/D'] = dict(
    formula=r"""
D=1-\frac{\displaystyle\sum_{i=1}^{n}(P_i-O_i)^2}
{\displaystyle\sum_{i=1}^{n}\left(\left|P_i-\bar O\right|+\left|O_i-\bar O\right|\right)^2}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>O<sub>i</sub></b>: measured value (real).</p>
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: simulated value (pred).</p>
<p style="margin-left: 2em;"><b>O&#772;</b>: arithmetic mean of the measured values along axis.</p>
<p style="margin-left: 2em;"><b>n</b>: length of the data along axis.</p>
""",
)

PAGES['math/evaluation/MAE'] = dict(
    formula=r"""
\mathrm{MAE}=\left|\max_{1\le i\le n}v_i-\min_{1\le i\le n}v_i\right|,
\qquad v_i=O_i-P_i
""",
    notes=r"""
<p style="margin-left: 2em;"><b>v<sub>i</sub></b>: signed residual at index i.</p>
<p style="margin-left: 2em;"><b>O<sub>i</sub></b>: measured value (real).</p>
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: simulated value (pred).</p>
<p style="margin-left: 2em;"><b>n</b>: length of the data along axis.</p>
<p style="margin-left: 2em;">The function returns the peak-to-peak range of the signed
residuals; no averaging reduction is applied.</p>
""",
)

PAGES['math/evaluation/NRMSE'] = dict(
    formula=r"""
\mathrm{NRMSE}=\frac{\mathrm{RMSE}}{\bar O}
=\frac{\sqrt{\dfrac{1}{n}\displaystyle\sum_{i=1}^{n}(P_i-O_i)^2}}{\bar O},
\qquad \bar O=\frac{1}{n}\sum_{i=1}^{n}O_i
""",
    notes=r"""
<p style="margin-left: 2em;"><b>O<sub>i</sub></b>: measured value (real).</p>
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: simulated value (pred).</p>
<p style="margin-left: 2em;"><b>O&#772;</b>: arithmetic mean of the measured values along axis.</p>
<p style="margin-left: 2em;"><b>n</b>: length of the data along axis.</p>
<p style="margin-left: 2em;"><b>RMSE</b>: unnormalized root-mean-square error.</p>
""",
)

PAGES['math/evaluation/R2'] = dict(
    formula=r"""
R^2=1-\frac{\displaystyle\sum_{i=1}^{n}(P_i-O_i)^2}
{\displaystyle\sum_{i=1}^{n}(O_i-\bar O)^2}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>O<sub>i</sub></b>: measured value (real).</p>
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: simulated value (pred).</p>
<p style="margin-left: 2em;"><b>O&#772;</b>: arithmetic mean of the measured values along axis.</p>
<p style="margin-left: 2em;"><b>n</b>: length of the data along axis.</p>
""",
)

PAGES['math/evaluation/RMSE'] = dict(
    formula=r"""
\mathrm{RMSE}=\sqrt{\frac{1}{n}\displaystyle\sum_{i=1}^{n}(P_i-O_i)^2}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>O<sub>i</sub></b>: measured value (real).</p>
<p style="margin-left: 2em;"><b>P<sub>i</sub></b>: simulated value (pred).</p>
<p style="margin-left: 2em;"><b>n</b>: length of the data along axis.</p>
""",
)

PAGES['math/evaluation/corrcoef'] = dict(
    formula=r"""
r=\frac{\displaystyle\sum_{i=1}^{n}(O_i-\bar O)(P_i-\bar P)}
{\sqrt{\displaystyle\sum_{i=1}^{n}(O_i-\bar O)^2}\;
\sqrt{\displaystyle\sum_{i=1}^{n}(P_i-\bar P)^2}}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>O<sub>i</sub></b>, <b>P<sub>i</sub></b>: measured and simulated values.</p>
<p style="margin-left: 2em;"><b>O&#772;</b>, <b>P&#772;</b>: their arithmetic means.</p>
<p style="margin-left: 2em;"><b>n</b>: number of paired samples.</p>
<p style="margin-left: 2em;">The default method is Pearson's r. For method="spearman":</p>
""",
    extra_formula=r"""
\rho=r\!\left(\operatorname{rank}(O),\,\operatorname{rank}(P)\right)
""",
    extra_notes=r"""
<p style="margin-left: 2em;">For method="kendall", Kendall's tau-b is returned:</p>
""",
    extra_formula2=r"""
\tau_b=\frac{C-D}{\sqrt{(n_0-n_1)(n_0-n_2)}},
\qquad n_0=\frac{n(n-1)}{2}
""",
    extra_notes2=r"""
<p style="margin-left: 2em;"><b>C</b>, <b>D</b>: numbers of concordant and discordant pairs.</p>
<p style="margin-left: 2em;"><b>n<sub>1</sub></b>, <b>n<sub>2</sub></b>: numbers of tied pairs
in the two variables.</p>
<p style="margin-left: 2em;">The p-value is obtained from the selected SciPy test.</p>
""",
)

# ---------------------------------------------------------------- math/kernel
PAGES['math/kernel/aggregate'] = dict(
    formula=r"""
y_j=
\begin{cases}
\operatorname{op}\!\left(\left\{x_{js+k}\mid k=0,\ldots,s-1,\;x_{js+k}\ne v_n\right\}\right),
& x_{j s+\lfloor s/2\rfloor}\ne v_n \\[4pt]
v_n, & \text{otherwise}
\end{cases}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i</sub></b>: input element at index i.</p>
<p style="margin-left: 2em;"><b>s</b>: block length (size).</p>
<p style="margin-left: 2em;"><b>j</b>: output cell index; <b>k</b>: offset within the block.</p>
<p style="margin-left: 2em;"><b>v<sub>n</sub></b>: invalid-value flag (nodata).</p>
<p style="margin-left: 2em;"><b>op</b>: reduction function: Mean, Max, Min, Sum, or Median.</p>
<p style="margin-left: 2em;">Blocks are non-overlapping with stride s. Masked values are
excluded from the reduction; if the block center is masked, the output is set to v<sub>n</sub>.</p>
""",
)

# ---------------------------------------------------------------- math/prepro
PAGES['math/prepro/fill_nodata'] = dict(
    formula=r"""
x_i^{\mathrm{fill}}=x_a+\frac{i-a}{b-a}\left(x_b-x_a\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i</sub></b>: value at position i on the interpolation axis.</p>
<p style="margin-left: 2em;"><b>a</b>, <b>b</b>: nearest valid positions before and after i.</p>
<p style="margin-left: 2em;"><b>x<sub>a</sub></b>, <b>x<sub>b</sub></b>: values at those positions.</p>
<p style="margin-left: 2em;">At the ends of the axis, missing values are filled with the
first or last valid value:</p>
""",
    extra_formula=r"""
x_i^{\mathrm{fill}}=
\begin{cases}
x_{\mathrm{first\;valid}}, & i<i_{\mathrm{first\;valid}} \\[4pt]
x_{\mathrm{last\;valid}}, & i>i_{\mathrm{last\;valid}}
\end{cases}
""",
)

PAGES['math/prepro/to_numeric_array'] = dict(
    formula=r"""
y_i=
\begin{cases}
x_i, & \mathrm{kind}(\mathbf{x})\in\{\mathrm{i},\,\mathrm{f},\,\mathrm{c}\} \\[4pt]
\mathrm{NaN}, & \text{coercion of }x_i\text{ fails}
\end{cases}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i</sub></b>: input element.</p>
<p style="margin-left: 2em;"><b>y<sub>i</sub></b>: output element.</p>
<p style="margin-left: 2em;"><b>kind(x)</b>: NumPy dtype kind of the input array; i = integer,
f = floating, c = complex.</p>
<p style="margin-left: 2em;"><b>NaN</b>: value assigned to elements that cannot be coerced
to a number.</p>
""",
)

# ---------------------------------------------------------------- math/smooth
PAGES['math/smooth/moving_average'] = dict(
    formula=r"""
\hat x_i=\frac{1}{m}\sum_{k=-(m-1)/2}^{(m-1)/2}x_{i+k}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i+k</sub></b>: input samples in the window centered at i.</p>
<p style="margin-left: 2em;"><b>m</b>: window length (window_size).</p>
<p style="margin-left: 2em;"><b>x&#770;<sub>i</sub></b>: smoothed value at position i.</p>
<p style="margin-left: 2em;">The function uses a first-order Savitzky-Golay filter, whose
interior coefficients reduce to 1/m for a symmetric odd window. The filter is applied
times passes along axis.</p>
""",
)

PAGES['math/smooth/savitzky_golay'] = dict(
    formula=r"""
\hat x_i=\sum_{k=-m_-}^{m_+}c_k\,x_{i+k},
\qquad
\mathbf{c}=(\mathbf{V}^{\top}\mathbf{V})^{-1}\mathbf{V}^{\top}\mathbf{e}_0,
\qquad
V_{k,j}=(k\delta)^j,\quad j=0,\ldots,p
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i+k</sub></b>: input samples in the window.</p>
<p style="margin-left: 2em;"><b>m</b>: window length; m&#8339; = floor((m-1)/2),
m&#8338; = m-1-m&#8339;.</p>
<p style="margin-left: 2em;"><b>p</b>: polynomial degree (polyorder).</p>
<p style="margin-left: 2em;"><b>&delta;</b>: sample spacing (delta).</p>
<p style="margin-left: 2em;"><b>V</b>: least-squares design matrix; <b>e<sub>0</sub></b>: unit vector
selecting the fitted value at the window center; <b>c</b>: filter coefficients.</p>
""",
)

# ---------------------------------------------------------------- math/stretch
PAGES['math/stretch/hist_equalize'] = dict(
    formula=r"""
y=C(x)\,(L_{\max}-L_{\min})+L_{\min},
\qquad
C_k=\frac{\displaystyle\sum_{j=0}^{k}H_j}{\displaystyle\sum_{j=0}^{B-1}H_j}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: valid input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>H<sub>j</sub></b>: histogram count in bin j.</p>
<p style="margin-left: 2em;"><b>B</b>: number of bins (bins).</p>
<p style="margin-left: 2em;"><b>C<sub>k</sub></b>: normalized cumulative histogram.</p>
<p style="margin-left: 2em;"><b>C(x)</b>: piecewise-linear interpolation of the cumulative
histogram at the bin centers.</p>
<p style="margin-left: 2em;"><b>L<sub>min</sub></b>, <b>L<sub>max</sub></b>: output endpoints
(min_label, max_label).</p>
""",
)

PAGES['math/stretch/max_min'] = dict(
    formula=r"""
y=\operatorname{clip}\!\left(
\frac{x-a}{b-a}(L_{\max}-L_{\min})+L_{\min},\;L_{\min},\;L_{\max}
\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>a</b>: lower input endpoint (MinV), default nanmin of valid data.</p>
<p style="margin-left: 2em;"><b>b</b>: upper input endpoint (MaxV), default nanmax of valid data.</p>
<p style="margin-left: 2em;"><b>L<sub>min</sub></b>, <b>L<sub>max</sub></b>: output endpoints
(min_label, max_label).</p>
""",
)

PAGES['math/stretch/percentage'] = dict(
    formula=r"""
y=\operatorname{clip}\!\left(
\frac{x-q_{p_{\mathrm{lo}}}}{q_{p_{\mathrm{hi}}}-q_{p_{\mathrm{lo}}}}
(L_{\max}-L_{\min})+L_{\min},\;L_{\min},\;L_{\max}
\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>q<sub>p</sub></b>: p-th percentile of the valid input values.</p>
<p style="margin-left: 2em;"><b>p<sub>lo</sub></b>: lower percentile (min_per, default 5).</p>
<p style="margin-left: 2em;"><b>p<sub>hi</sub></b>: upper percentile (max_per, default 95).</p>
<p style="margin-left: 2em;"><b>L<sub>min</sub></b>, <b>L<sub>max</sub></b>: output endpoints
(min_label, max_label).</p>
""",
)

PAGES['math/stretch/std'] = dict(
    formula=r"""
y=\operatorname{clip}\!\left(
\frac{x-(\mu-k\sigma)}{2k\sigma}(L_{\max}-L_{\min})+L_{\min},\;
L_{\min},\;L_{\max}
\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: input value; <b>y</b>: stretched output value.</p>
<p style="margin-left: 2em;"><b>&mu;</b>: mean of the valid input values.</p>
<p style="margin-left: 2em;"><b>&sigma;</b>: population standard deviation of the valid input values
(ddof = 0).</p>
<p style="margin-left: 2em;"><b>k</b>: number of standard deviations defining the endpoints
(NUMofSTD, default 2).</p>
<p style="margin-left: 2em;"><b>L<sub>min</sub></b>, <b>L<sub>max</sub></b>: output endpoints
(min_label, max_label).</p>
""",
)

# ---------------------------------------------------------------- rsvi
PAGES['rsvi/NDVI'] = dict(
    formula=r"""
\mathrm{NDVI}=\frac{\rho_{\mathrm{nir}}-\rho_{\mathrm{red}}}
{\rho_{\mathrm{nir}}+\rho_{\mathrm{red}}}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;">The index is computed elementwise on arrays of identical shape.</p>
""",
)

PAGES['rsvi/NDBI'] = dict(
    formula=r"""
\mathrm{NDBI}=\frac{\rho_{\mathrm{swir}}-\rho_{\mathrm{nir}}}
{\rho_{\mathrm{swir}}+\rho_{\mathrm{nir}}}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>swir</sub></b>: short-wave infrared band reflectance.</p>
""",
)

PAGES['rsvi/NDWI'] = dict(
    formula=r"""
\mathrm{NDWI}=\frac{\rho_{\mathrm{green}}-\rho_{\mathrm{nir}}}
{\rho_{\mathrm{green}}+\rho_{\mathrm{nir}}}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>&rho;<sub>green</sub></b>: green band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
""",
)

PAGES['rsvi/EVI'] = dict(
    formula=r"""
\mathrm{EVI}=2.5\,
\frac{\rho_{\mathrm{nir}}-\rho_{\mathrm{red}}}
{\rho_{\mathrm{nir}}+6\rho_{\mathrm{red}}-7.5\rho_{\mathrm{blue}}+1}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>&rho;<sub>blue</sub></b>: blue band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>red</sub></b>: red band reflectance.</p>
<p style="margin-left: 2em;"><b>&rho;<sub>nir</sub></b>: near-infrared band reflectance.</p>
<p style="margin-left: 2em;">The constants 2.5, 6, 7.5, and the additive 1 follow the
configured EVI expression.</p>
""",
)

PAGES['rsvi/TVDI'] = dict(
    formula=r"""
L_w(v)=a_w v+b_w,\qquad L_d(v)=a_d v+b_d
""",
    notes=r"""
<p style="margin-left: 2em;"><b>v</b>: vegetation index value at a pixel.</p>
<p style="margin-left: 2em;"><b>T</b>: land surface temperature at the same pixel.</p>
<p style="margin-left: 2em;"><b>a<sub>w</sub></b>, <b>b<sub>w</sub></b>: slope and intercept
of the fitted wet-edge line.</p>
<p style="margin-left: 2em;"><b>a<sub>d</sub></b>, <b>b<sub>d</sub></b>: slope and intercept
of the fitted dry-edge line.</p>
<p style="margin-left: 2em;">The wet and dry edges are fitted with a first-degree polynomial
in each vegetation-index bin. The temperature vegetation dryness index is:</p>
""",
    extra_formula=r"""
\mathrm{TVDI}(v,T)=\frac{T-L_w(v)}{L_d(v)-L_w(v)}
=\frac{T-(a_w v+b_w)}{(a_d v+b_d)-(a_w v+b_w)}
""",
)

# ---------------------------------------------------------------- smc/interp
PAGES['smc/interp/idw'] = dict(
    formula=r"""
\hat z(s_0)=\frac{\displaystyle\sum_{i=1}^{k}d_i^{-p}z_i}
{\displaystyle\sum_{i=1}^{k}d_i^{-p}}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: value of the i-th nearest input sample.</p>
<p style="margin-left: 2em;"><b>d<sub>i</sub></b>: distance from the prediction location s<sub>0</sub>
to that sample.</p>
<p style="margin-left: 2em;"><b>p</b>: distance exponent (power).</p>
<p style="margin-left: 2em;"><b>k</b>: number of nearest samples (search_radius).</p>
<p style="margin-left: 2em;">Zero distances are replaced by a small positive value before
the weights are formed.</p>
""",
)

PAGES['smc/interp/nearest'] = dict(
    formula=r"""
\hat z(s_0)=z_{i^*},\qquad i^*=\arg\min_i\,d(s_0,s_i)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: value of input sample i.</p>
<p style="margin-left: 2em;"><b>d(s<sub>0</sub>, s<sub>i</sub>)</b>: distance from the prediction
location to sample i.</p>
<p style="margin-left: 2em;"><b>i&#42;</b>: index of the single nearest sample.</p>
""",
)

PAGES['smc/interp/rbf'] = dict(
    formula=r"""
F(x)=\sum_{i=1}^{n}c_i\,\phi\!\left(\left\|x-x_i\right\|\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>: evaluation point; <b>x<sub>i</sub></b>: input sample location.</p>
<p style="margin-left: 2em;"><b>r = ||x - x<sub>i</sub>||</b>: Euclidean distance between them.</p>
<p style="margin-left: 2em;"><b>c<sub>i</sub></b>: radial basis coefficient.</p>
<p style="margin-left: 2em;"><b>&phi;</b>: radial kernel selected by kernel. The supported
kernels are:</p>
""",
    extra_formula=r"""
\begin{aligned}
\phi_{\mathrm{linear}}(r)&=-r\\
\phi_{\mathrm{thin\ plate\ spline}}(r)&=r^{2}\log r\\
\phi_{\mathrm{cubic}}(r)&=r^{3}\\
\phi_{\mathrm{quintic}}(r)&=-r^{5}\\
\phi_{\mathrm{multiquadric}}(r)&=-\sqrt{1+r^{2}}\\
\phi_{\mathrm{inverse\ multiquadric}}(r)&=\frac{1}{\sqrt{1+r^{2}}}\\
\phi_{\mathrm{inverse\ quadratic}}(r)&=\frac{1}{1+r^{2}}\\
\phi_{\mathrm{gaussian}}(r)&=e^{-r^{2}}
\end{aligned}
""",
    extra_notes=r"""
<p style="margin-left: 2em;">Each evaluation uses the search_radius nearest samples.</p>
""",
)

PAGES['smc/interp/b_spline'] = dict(
    formula=r"""
z(x,y)=\sum_{i=1}^{n_x}\sum_{j=1}^{n_y}
c_{ij}\,B_{i,k_x}(x)\,B_{j,k_y}(y)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>B<sub>i,kx</sub></b>, <b>B<sub>j,ky</sub></b>: B-spline basis
functions of degree kx in x and ky in y.</p>
<p style="margin-left: 2em;"><b>c<sub>ij</sub></b>: fitted spline coefficient.</p>
<p style="margin-left: 2em;"><b>n<sub>x</sub></b>, <b>n<sub>y</sub></b>: number of basis
functions along each axis.</p>
<p style="margin-left: 2em;"><b>z(x, y)</b>: interpolated surface value.</p>
""",
)

PAGES['smc/interp/trend'] = dict(
    formula=r"""
z(x,y)=c_0+\sum_{d=1}^{p}\sum_{a=0}^{d}c_{a,d-a}\,x^{a}y^{\,d-a}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>, <b>y</b>: planar coordinates.</p>
<p style="margin-left: 2em;"><b>p</b>: polynomial order (order).</p>
<p style="margin-left: 2em;"><b>c<sub>0</sub></b>, <b>c<sub>a,d-a</sub></b>: polynomial
coefficients fitted by least squares.</p>
<p style="margin-left: 2em;">For a geographic CRS, three-dimensional Cartesian coordinates
are used:</p>
""",
    extra_formula=r"""
z(X,Y,Z)=c_0+\sum_{d=1}^{p}\sum_{a=0}^{d}\sum_{b=0}^{d-a}
c_{a,b,d-a-b}\,X^{a}Y^{b}Z^{\,d-a-b}
""",
)

PAGES['smc/interp/kriging'] = dict(
    formula=r"""
\hat\gamma(h)=\frac{1}{2\,|N(h)|}
\sum_{(i,j)\in N(h)}(z_i-z_j)^2
""",
    notes=r"""
<p style="margin-left: 2em;"><b>h</b>: separation distance.</p>
<p style="margin-left: 2em;"><b>N(h)</b>: set of sample pairs in the lag bin h.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: sample value.</p>
<p style="margin-left: 2em;">The experimental semivariance is fitted with one of the
configured semivariogram models, then used in the kriging system.</p>
""",
    extra_formula=r"""
\begin{aligned}
\gamma_{\mathrm{Linear}}(h)&=s h+n\\
\gamma_{\mathrm{Power}}(h)&=s h^{e}+n\\
\gamma_{\mathrm{Gaussian}}(h)&=p\left[1-\exp\!\left(-\frac{h^{2}}{(4r/7)^{2}}\right)\right]+n\\
\gamma_{\mathrm{Exponential}}(h)&=p\left[1-\exp\!\left(-\frac{h}{r/3}\right)\right]+n\\
\gamma_{\mathrm{Spherical}}(h)&=
\begin{cases}
p\left(\dfrac{3h}{2r}-\dfrac{h^{3}}{2r^{3}}\right)+n,&h\le r\\[3pt]
p+n,&h>r
\end{cases}\\
\gamma_{\mathrm{HoleEffect}}(h)&=p\left[1-\left(1-\frac{h}{r/3}\right)\exp\!\left(-\frac{h}{r/3}\right)\right]+n
\end{aligned}
""",
    extra_notes=r"""
<p style="margin-left: 2em;"><b>s</b>: slope (Slope); <b>e</b>: exponent (Exponent).</p>
<p style="margin-left: 2em;"><b>p</b>: partial sill (PSill); <b>r</b>: range (Range);
<b>n</b>: nugget (Nugget).</p>
<p style="margin-left: 2em;">For ordinary kriging, the constrained system is:</p>
""",
    extra_formula2=r"""
\mathbf A=
\begin{bmatrix}
-\gamma(h_{ij})&1\\
\mathbf 1^{\top}&0
\end{bmatrix},
\qquad
\mathbf b_0=
\begin{bmatrix}
-\gamma(h_{i0})\\
1
\end{bmatrix},
\qquad
\mathbf x=\mathbf A^{-1}\mathbf b_0
""",
    extra_notes2=r"""
<p style="margin-left: 2em;"><b>h<sub>ij</sub></b>: distance between samples i and j;
<b>h<sub>i0</sub></b>: distance from sample i to the prediction location.</p>
<p style="margin-left: 2em;"><b>x</b>: solution vector. The estimate and variance are:</p>
""",
    extra_formula3=r"""
\hat z(s_0)=\sum_{i=1}^{k}x_i z_i,
\qquad
\sigma^{2}(s_0)=-\mathbf x^{\top}\mathbf b_0
""",
    extra_notes3=r"""
<p style="margin-left: 2em;">For universal kriging, the normalized nearest-neighbor weights
are used:</p>
""",
    extra_formula4=r"""
\mathbf u=\mathbf b\,\mathbf A^{-1},
\qquad
w_i=\frac{u_i}{\displaystyle\sum_{j\in\mathcal N}u_j},
\qquad
\hat z(s_0)=\sum_{i\in\mathcal N}w_i z_i
""",
    extra_notes4=r"""
<p style="margin-left: 2em;"><b>N</b>: set of the k nearest samples (search_radius).</p>
<p style="margin-left: 2em;"><b>w<sub>i</sub></b>: normalized weight;
<b>&sigma;<sup>2</sup></b>: kriging variance returned as sigma_sq.</p>
""",
)

PAGES['smc/interp/natural_neighbor'] = dict(
    formula=r"""
\hat z(s_0)=\frac{\displaystyle\sum_{i=1}^{n}A_i z_i}
{\displaystyle\sum_{i=1}^{n}A_i},
\qquad
A_i=\operatorname{area}\!\left(V(s_0)\cap V_i\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>V<sub>i</sub></b>: Voronoi cell of input sample i.</p>
<p style="margin-left: 2em;"><b>V(s<sub>0</sub>)</b>: cell formed around the inserted prediction
point by the new Voronoi vertices.</p>
<p style="margin-left: 2em;"><b>A<sub>i</sub></b>: area of the intersection of V(s<sub>0</sub>)
and V<sub>i</sub>.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: sample value;
<b>z&#770;(s<sub>0</sub>)</b>: interpolated value.</p>
<p style="margin-left: 2em;">Points with fewer than three distinct new vertices use the
IDW fallback defined by nn.idw.search_radius and nn.idw.power.</p>
""",
)

# ---------------------------------------------------------------- smc/extraction
PAGES['smc/extraction/extract_values'] = dict(
    formula=r"""
c=\operatorname{int}\!\left(\frac{x-g_0}{g_1}\right),
\qquad
r=\operatorname{int}\!\left(\frac{y-g_3}{g_5}\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>, <b>y</b>: coordinates of the input point.</p>
<p style="margin-left: 2em;"><b>g<sub>0</sub></b>, <b>g<sub>1</sub></b>: origin X and pixel width
from the raster geotransform.</p>
<p style="margin-left: 2em;"><b>g<sub>3</sub></b>, <b>g<sub>5</sub></b>: origin Y and pixel height
from the raster geotransform.</p>
<p style="margin-left: 2em;"><b>c</b>, <b>r</b>: raster column and row index.</p>
<p style="margin-left: 2em;">The extracted value is v<sub>b</sub> = z<sub>b</sub>(r, c), where
z<sub>b</sub> is band b of the raster.</p>
""",
)

PAGES['smc/extraction/zonal_statistics'] = dict(
    formula=r"""
S_j=f\!\left(A_j\right)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>A<sub>j</sub></b>: masked array of raster pixels clipped to
feature j, with input nodata masked out.</p>
<p style="margin-left: 2em;"><b>f</b>: aggregation callable (agg_fun).</p>
<p style="margin-left: 2em;"><b>S<sub>j</sub></b>: statistic for feature j.</p>
<p style="margin-left: 2em;">The default aggregation is the sum of the valid pixel values:</p>
""",
    extra_formula=r"""
S_j^{(\mathrm{default})}=\sum_{p\in A_j}v_p
""",
)

# ---------------------------------------------------------------- smc/query
PAGES['smc/query/calculate_area'] = dict(
    formula=r"""
A_{\mathrm{proj}}=\frac{1}{2}
\left|\sum_{i=1}^{n}\left(x_i y_{i+1}-x_{i+1}y_i\right)\right|
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i</sub></b>, <b>y<sub>i</sub></b>: projected coordinates
of vertex i.</p>
<p style="margin-left: 2em;"><b>n</b>: number of vertices; indices are cyclic.</p>
<p style="margin-left: 2em;">For a geographic CRS the spherical area is used:</p>
""",
    extra_formula=r"""
A_{\mathrm{geo}}=\frac{r^{2}}{2}
\left|\sum_{i=1}^{n}\left(\lambda_{i+1}-\lambda_{i-1}\right)\sin\varphi_i\right|
""",
    extra_notes=r"""
<p style="margin-left: 2em;"><b>&lambda;<sub>i</sub></b>, <b>&phi;<sub>i</sub></b>: longitude
and latitude in radians.</p>
<p style="margin-left: 2em;"><b>r</b>: mean radius derived from the CRS semi-major and
semi-minor axes.</p>
<p style="margin-left: 2em;">The result is converted to the requested unit by dividing by
the square meters per unit:</p>
""",
    extra_formula2=r"""
A_{\mathrm{out}}=\frac{A}{u_A}
""",
)

PAGES['smc/query/calculate_distance'] = dict(
    formula=r"""
D_{\mathrm{proj}}=\sum_{i=1}^{n-1}
\sqrt{\left(x_{i+1}-x_i\right)^2+\left(y_{i+1}-y_i\right)^2}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x<sub>i</sub></b>, <b>y<sub>i</sub></b>: projected coordinates
of point i.</p>
<p style="margin-left: 2em;"><b>n</b>: number of input points; consecutive points form a
polyline.</p>
<p style="margin-left: 2em;">For a geographic CRS the great-circle distance is used:</p>
""",
    extra_formula=r"""
D_{\mathrm{geo}}=\sum_{i=1}^{n-1}2r\arcsin\sqrt{
\sin^{2}\frac{\varphi_{i+1}-\varphi_i}{2}
+\cos\varphi_i\cos\varphi_{i+1}
\sin^{2}\frac{\lambda_{i+1}-\lambda_i}{2}}
""",
    extra_notes=r"""
<p style="margin-left: 2em;"><b>&lambda;<sub>i</sub></b>, <b>&phi;<sub>i</sub></b>: longitude
and latitude in radians.</p>
<p style="margin-left: 2em;"><b>r</b>: mean radius derived from the CRS semi-major and
semi-minor axes.</p>
<p style="margin-left: 2em;">The result is converted to the requested unit by dividing by
the meters per unit:</p>
""",
    extra_formula2=r"""
D_{\mathrm{out}}=\frac{D}{u_L}
""",
)

PAGES['smc/query/coord_transform'] = dict(
    formula=r"""
(x',y')=\mathcal{T}_{c_{\mathrm{in}}\to c_{\mathrm{out}}}(x,y)
""",
    notes=r"""
<p style="margin-left: 2em;"><b>x</b>, <b>y</b>: source coordinates in in_crs.</p>
<p style="margin-left: 2em;"><b>x&prime;</b>, <b>y&prime;</b>: transformed coordinates
in out_crs.</p>
<p style="margin-left: 2em;"><b>T</b>: coordinate transformation operator established from
the source and target CRS.</p>
<p style="margin-left: 2em;"><b>c<sub>in</sub></b>, <b>c<sub>out</sub></b>: source and target
coordinate reference systems.</p>
""",
)

# ---------------------------------------------------------------- etools
PAGES['etools/aspect'] = dict(
    formula=r"""
\frac{\partial z}{\partial x}=
\frac{(z_{ne}+2z_e+z_{se})-(z_{nw}+2z_w+z_{sw})}{8\Delta_x},
\qquad
\frac{\partial z}{\partial y}=
\frac{(z_{nw}+2z_n+z_{ne})-(z_{sw}+2z_s+z_{se})}{8\Delta_y}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>nw</sub></b> ... <b>z<sub>se</sub></b>: elevations of
the eight cells in the 3&times;3 neighborhood; z<sub>0</sub> is the center cell.</p>
<p style="margin-left: 2em;"><b>&Delta;<sub>x</sub></b>, <b>&Delta;<sub>y</sub></b>: horizontal
sample spacing in the east-west and north-south directions.</p>
<p style="margin-left: 2em;">These are the Horn gradients. The ZevenbergenThorne option uses:</p>
""",
    extra_formula=r"""
\frac{\partial z}{\partial x}=\frac{z_e-z_w}{2\Delta_x},
\qquad
\frac{\partial z}{\partial y}=\frac{z_n-z_s}{2\Delta_y}
""",
    extra_notes=r"""
<p style="margin-left: 2em;">The aspect angle is:</p>
""",
    extra_formula2=r"""
A_{\mathrm{az}}=
\left[\operatorname{atan2}\!\left(-\frac{\partial z}{\partial x},
-\frac{\partial z}{\partial y}\right)\frac{180}{\pi}\right]\bmod 360^\circ
""",
    extra_notes2=r"""
<p style="margin-left: 2em;"><b>A<sub>az</sub></b>: azimuth, 0&deg; = north, 90&deg; = east,
increasing clockwise.</p>
<p style="margin-left: 2em;">With trigonometric=True the trigonometric angle is returned:</p>
""",
    extra_formula3=r"""
A_{\mathrm{trig}}=
\left[\operatorname{atan2}\!\left(-\frac{\partial z}{\partial y},
-\frac{\partial z}{\partial x}\right)\frac{180}{\pi}\right]\bmod 360^\circ
""",
)

PAGES['etools/hillshade'] = dict(
    formula=r"""
p=\frac{z_f}{s}\frac{\partial z}{\partial x},
\qquad
q=\frac{z_f}{s}\frac{\partial z}{\partial y}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>f</sub></b>: vertical exaggeration (z_factor).</p>
<p style="margin-left: 2em;"><b>s</b>: ratio of vertical units to horizontal units (scale).</p>
<p style="margin-left: 2em;"><b>&part;z/&part;x</b>, <b>&part;z/&part;y</b>: local terrain
gradients from the selected Horn or ZevenbergenThorne algorithm.</p>
<p style="margin-left: 2em;"><b>A</b>: illumination altitude in degrees.</p>
<p style="margin-left: 2em;"><b>&alpha;</b>: illumination azimuth in degrees, measured
clockwise from north.</p>
<p style="margin-left: 2em;">The illumination cosine and output hillshade value are:</p>
""",
    extra_formula=r"""
c=\frac{\sin A-\cos A\left(p\sin\alpha+q\cos\alpha\right)}
{\sqrt{1+p^2+q^2}}
""",
    extra_formula2=r"""
H=
\begin{cases}
1,&c<0\\
1+254\,c,&c\ge 0
\end{cases}
""",
    extra_notes=r"""
<p style="margin-left: 2em;">With combined=True the blended-shadow expression is applied:</p>
""",
    extra_formula3=r"""
c'=1-\frac{c\,\arctan\sqrt{p^2+q^2}}{\pi^2/4}
""",
)

PAGES['etools/roughness'] = dict(
    formula=r"""
R=\max_{i\in\mathcal{N}}|z_i-z_0|,
\qquad
\mathcal{N}=\{nw,n,ne,w,e,sw,s,se\}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>0</sub></b>: elevation of the center cell.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: elevation of one of the eight surrounding
cells.</p>
<p style="margin-left: 2em;"><b>R</b>: roughness, the largest absolute elevation difference
between the center cell and its eight neighbors.</p>
""",
)

PAGES['etools/slope'] = dict(
    formula=r"""
g=\sqrt{\left(\frac{\partial z}{\partial x}\right)^2+
\left(\frac{\partial z}{\partial y}\right)^2}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>&part;z/&part;x</b>, <b>&part;z/&part;y</b>: eastward and
northward elevation gradients from the selected Horn or ZevenbergenThorne algorithm.</p>
<p style="margin-left: 2em;"><b>g</b>: magnitude of the local elevation gradient.</p>
<p style="margin-left: 2em;"><b>s</b>: ratio of vertical units to horizontal units (scale).</p>
<p style="margin-left: 2em;">When use_degree=True the slope is returned in degrees:</p>
""",
    extra_formula=r"""
S_{^\circ}=\arctan\!\left(\frac{g}{s}\right)\frac{180}{\pi}
""",
    extra_notes=r"""
<p style="margin-left: 2em;">When use_degree=False the slope is returned as a percentage:</p>
""",
    extra_formula2=r"""
S_{\%}=100\,\frac{g}{s}
""",
)

PAGES['etools/tpi'] = dict(
    formula=r"""
\mathrm{TPI}=z_0-\frac{1}{8}\sum_{i\in\mathcal{N}}z_i,
\qquad
\mathcal{N}=\{nw,n,ne,w,e,sw,s,se\}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>0</sub></b>: elevation of the center cell.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: elevation of each surrounding cell in the
3&times;3 window.</p>
<p style="margin-left: 2em;"><b>TPI</b>: topographic position index, the center elevation
minus the mean of the eight neighbors.</p>
""",
)

PAGES['etools/tri'] = dict(
    formula=r"""
\mathrm{TRI}=\sqrt{\sum_{i\in\mathcal{N}}(z_i-z_0)^2},
\qquad
\mathcal{N}=\{nw,n,ne,w,e,sw,s,se\}
""",
    notes=r"""
<p style="margin-left: 2em;"><b>z<sub>0</sub></b>: elevation of the center cell.</p>
<p style="margin-left: 2em;"><b>z<sub>i</sub></b>: elevation of each surrounding cell in the
3&times;3 window.</p>
<p style="margin-left: 2em;">This is the Riley form used by the underlying DEM processing
routine. The Wilson form is:</p>
""",
    extra_formula=r"""
\mathrm{TRI}_{W}=\frac{1}{8}\sum_{i\in\mathcal{N}}|z_i-z_0|
""",
)


def read_text(path):
    raw = open(path, 'rb').read()
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw.decode('gb18030', errors='replace')


def insert(rel, cfg):
    path = os.path.join(DOCS, rel + '.md')
    if not os.path.exists(path):
        raise FileNotFoundError(path)

    backup = os.path.join(BACKUP, '_' + rel.replace('/', '_') + '_before_formula.md')
    if not os.path.exists(backup):
        shutil.copy(path, backup)

    txt = read_text(path).replace('\r\n', '\n')

    # Remove a previous formula section, if present.
    if '## Formula' in txt:
        start = txt.index('## Formula')
        ends = []
        for marker in (RET_LBL, REF_LBL, '## Example'):
            idx = txt.find(marker, start)
            if idx >= 0:
                ends.append(idx)
        end = min(ends) if ends else len(txt)
        txt = txt[:start] + txt[end:]

    # Insert before the first following section marker.
    marks = []
    for marker in (RET_LBL, REF_LBL, '## Example'):
        idx = txt.find(marker)
        if idx >= 0:
            marks.append(idx)
    pos = min(marks) if marks else len(txt.rstrip('\n'))

    def display(tex):
        return '$$\n' + tex.strip('\n') + '\n$$\n'

    chunks = ['## Formula\n\n', FLBL + '\n\n', display(cfg['formula']), '\n']
    if cfg.get('extra_formula'):
        chunks.extend([display(cfg['extra_formula']), '\n'])
    if cfg.get('extra_formula2'):
        chunks.extend([display(cfg['extra_formula2']), '\n'])
    if cfg.get('extra_formula3'):
        chunks.extend([display(cfg['extra_formula3']), '\n'])
    if cfg.get('extra_formula4'):
        chunks.extend([display(cfg['extra_formula4']), '\n'])

    chunks.extend([NLBL + '\n\n', cfg['notes'].strip('\n') + '\n\n'])
    for key in ('extra_notes', 'extra_notes2', 'extra_notes3', 'extra_notes4'):
        if cfg.get(key):
            chunks.extend([cfg[key].strip('\n') + '\n\n'])

    txt = txt[:pos] + ''.join(chunks) + txt[pos:]
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)
    print(path)


if __name__ == '__main__':
    for rel in PAGES:
        insert(rel, PAGES[rel])
    print('inserted formula sections:', len(PAGES))
