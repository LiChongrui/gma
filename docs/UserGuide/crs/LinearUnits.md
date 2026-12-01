---
title: LinearUnits
date: 2026-11-20
---

<p style="font-size: 120%;font-weight: bold;">gma.crs.LinearUnits</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[const] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">LinearUnits</span></span>

<p>Linear units object. Conversion factors relative to the metre.</p>
<p>Attribute names are derived from the PROJ database and accessed directly as instance attributes:</p>

## Example

```python
from gma import crs

print(crs.LinearUnits.METRE)
print(crs.LinearUnits.FOOT)
print(crs.LinearUnits.KILOMETRE)

# The linear unit carried by a projected coordinate system
pcs = crs.ProjectedCoordinateSystem()
value, unit = pcs.linear_units

print('linear unit:', value, unit)
```

```text
1.0
0.3048
1000.0
linear unit: 1.0 metre
```

<p>Linear units are conversion factors relative to the metre. They are what a projected coordinate system uses to measure its coordinates.</p>


## Constants

| Constant | Value (to metre) |
| --- | --- |
| `CENTIMETRE` | 0.01 |
| `CHAIN` | 20.1168 |
| `DECIMETER` | 0.01 |
| `FATHOM` | 1.8288 |
| `FOOT` | 0.3048 |
| `INCH` | 0.0254 |
| `KILOMETRE` | 1000.0 |
| `LINK` | 0.201168 |
| `METRE` | 1.0 |
| `MILLIMETRE` | 0.001 |
| `YARD` | 0.9144 |
