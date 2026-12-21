---
title: DriverStatistics
date: 2026-12-21
---

<p style="font-size: 120%;font-weight: bold;">gma.driver.DriverStatistics</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">DriverStatistics</span><span style="font-style: italic; color: black;font-size: 130%;">():</span></span>

<p>All the drivers available in the current build, grouped by the abilities they support.</p>
<p>The class takes no argument and loads every driver when it is created.</p>

## Example

```python
from gma import driver

st = driver.DriverStatistics()
print('total  :', len(st))

names = [d.name for d in st.rasters]
print('GTiff  :', 'GTiff' in names)

names = [d.name for d in st.vectors]
print('shp    :', 'ESRI Shapefile' in names)

print('lookup :', st['GTiff'])
print('update :', st['GTiff'].updatable)
```

```text
total  : 205
GTiff  : True
shp    : True
lookup : GTiff - Raster
update : True
```

<p>The total is the number of drivers of the installed build, so it can differ between machines. The membership tests and the lookup by name hold on any build.</p>

## Method

### <code style="background: none; padding: 0;">st[indices]</code>

<p>Get a driver by position or by name.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>indices</b>: <code style="text-indent: 0em;">int or str</code>. </p>
<p style="margin-left: 4em;">Position of the driver, or its name (case insensitive). An unknown name raises an error.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Driver</b></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

st = driver.DriverStatistics()

print(st['GTiff'])
print(st['gtiff'].name)
print(st['ESRI Shapefile'].category)
```

```text
GTiff - Raster
GTiff
Vector
```

### <code style="background: none; padding: 0;">len(st)</code>

<p>Number of drivers.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>int</b></p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import driver

st = driver.DriverStatistics()

print(len(st), len(st.rasters) <= len(st))
```

```text
205 True
```

## Property

| Property | Type | Description |
| --- | --- | --- |
| `creatables` | list | Drivers that can create a data source. |
| `rasters` | list | Drivers whose category contains `Raster`. |
| `updatables` | list | Drivers that can update a data source. |
| `vectors` | list | Drivers whose category contains `Vector`. |
| `virtualios` | list | Drivers that support virtual data sources. |

```python
from gma import driver

st = driver.DriverStatistics()

print('all       :', len(st))
print('rasters   :', len(st.rasters))
print('vectors   :', len(st.vectors))
print('creatables:', len(st.creatables))
print('updatables:', len(st.updatables))
print('virtualios:', len(st.virtualios))
print('is_raster :', sum(d.is_raster for d in st))
```

```text
all       : 205
rasters   : 144
vectors   : 75
creatables: 77
updatables: 23
virtualios: 170
is_raster : 144
```
