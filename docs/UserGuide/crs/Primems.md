---
title: Primems
date: 2026-11-20
---

<p style="font-size: 120%;font-weight: bold;">gma.crs.Primems</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[const] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Primems</span></span>

<p>Prime meridian object. Longitude values in degrees.</p>
<p>Attribute names are derived from the PROJ database and accessed directly as instance attributes:</p>

## Example

```python
from gma import crs

print(crs.Primems.Greenwich)
print(crs.Primems.Luoyang)
print(crs.Primems.Paris)

# A geographic coordinate system on a different prime meridian
gcs = crs.GeographicCoordinateSystem(primem=crs.Primems.Luoyang)

print('prime meridian:', gcs.primem)
print('central longitude:', gcs.central_longitude)
```

```text
0.0
112.5522641
2.5969213
prime meridian: (112.5522641, 'GMA Primem')
central longitude: 112.5522641
```

<p>Prime meridians are given in degrees of longitude. They decide where longitude zero is.</p>


## Constants

| Constant | Longitude (degrees) |
| --- | --- |
| `Athens` | 23.4258815 |
| `Bern` | 7.26225 |
| `Bogota` | -74.04513 |
| `Brussels` | 4.220471 |
| `Copenhagen` | 12.34399 |
| `Ferro` | -17.4 |
| `Greenwich` | 0.0 |
| `Jakarta` | 106.482779 |
| `Lisbon` | -9.0754862 |
| `Luoyang` | 112.5522641 |
| `Madrid` | -3.411455 |
| `Oslo` | 10.43225 |
| `Paris` | 2.5969213 |
| `Rome` | 12.27084 |
| `Stockholm` | 18.03298 |
