---
title: Install
date: 2026-12-21 
---

## Required

 + System: Windows 10+ (64-bit, amd64), 8 GB+ RAM.

::: warning Note
**gma** is currently <u>*not supported MacOS, Linux or other platforms*</u>.
:::

 + Python Version: <Badge text="3.12 ~ 3.15" vertical='middle'/>

 + Third-party library: [NumPy](https://numpy.org/) 2.4.1+, [Pandas](https://pandas.pydata.org/) 3.0.3+, [SciPy](https://scipy.org/) 1.17.0+, [Matplotlib](https://matplotlib.org/) 3.10.8+.

::: info

The raster, vector and projection runtime is built into GMA, so no additional installation is required.
:::

## Installation

```bash
pip install gma
```

::: tip 
PyPi Project: [https://pypi.org/project/gma/](https://pypi.org/project/gma/)

Wheels are built for CPython 3.12 to 3.15 on Windows x64, so `pip` needs no compiler.
:::

## Verifying

```python
## Import version info
from gma import __version__

## Import selected modules
from gma import climet, crs, driver, gio, math, rsvi, smc, etools, env, const

## Spatial plotting and built-in data
from gma.carto import plot, inres
```
