---
title: extract_values
date: 2026-08-15
---

<p style="font-size: 120%;font-weight: bold;">gma.smc.extraction.extract_values</p><span style="background-color:#F4F4F5;display: block;line-height:1.5;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[function] </span><span style="color: #616AE5; font-weight: bold;font-size: 125%;">extract_values</span><span style="font-style: italic; color: black;font-size: 120%;">(points, in_ds):</span></span>

<p>Extracting data from raster dataset based on point coordinates.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>points</b>: <code style="text-indent: 0em;">list||tuple||array</code>. </p>
<p style="margin-left: 4em;">The X (longitude), Y (latitude) coordinates of the point to be transformed.</p>
<p style="margin-left: 2em;"><b>in_ds</b>: <code style="text-indent: 0em;">Dataset</code>. </p>
<p style="margin-left: 4em;">A gma raster dataset.</p>
## Formula

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Formula:</p>

$$
c=\operatorname{int}\!\left(\frac{x-g_0}{g_1}\right),
\qquad
r=\operatorname{int}\!\left(\frac{y-g_3}{g_5}\right)
$$

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Notes:</p>

<p style="margin-left: 2em;"><b>x</b>, <b>y</b>: coordinates of the input point.</p>
<p style="margin-left: 2em;"><b>g<sub>0</sub></b>, <b>g<sub>1</sub></b>: origin X and pixel width
from the raster geotransform.</p>
<p style="margin-left: 2em;"><b>g<sub>3</sub></b>, <b>g<sub>5</sub></b>: origin Y and pixel height
from the raster geotransform.</p>
<p style="margin-left: 2em;"><b>c</b>, <b>r</b>: raster column and row index.</p>
<p style="margin-left: 2em;">The extracted value is v<sub>b</sub> = z<sub>b</sub>(r, c), where
z<sub>b</sub> is band b of the raster.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">DataFrame</code>. </p>
