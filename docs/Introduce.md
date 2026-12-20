---
title: Introduce
date: 2026-12-21
subSidebar: false
---
<p style = "text-indent: 0em;"><strong  style = "color:#616AE5; size=3.5;">Geographic and Meteorological Analysis (gma)</strong>
 is a Python-based function package for rapid processing and analysis of geographic and meteorological data, as well as geospatial plotting.</p> 

::: info
GMA development ***draws on the operational logic and features of ArcGIS and QGIS***, while incorporating numerous original and unique functionalities with a distinctive code architecture philosophy.
:::

## Included Features

::: warning

GMA versions 1.x, 2.x, and 3.x are mutually incompatible! Versions 1.x and 2.x are no longer maintained.  **All content on this site is for version 3.x**, and the current release is **gma 3.0.6**.

:::

> + [**gio:** Raster/Vector Data Processing.](/docs/UserGuide/gio/) Includes reading and processing raster data, vector data, and geodatabases, ...
> 
> + [**driver:** Data Source Drivers.](/docs/UserGuide/driver/) Includes the drivers that open, create and copy raster and vector files, ...
> 
> + [**crs:** Coordinate Reference System.](/docs/UserGuide/crs/) Includes coordinate system, datum/ellipsoid, projection method creation, ...
> 
> + [**smc:** Spatial Miscellaneous Calculations.](/docs/UserGuide/smc/) Includes spatial queries, spatial interpolation, ...
> 
> + [**etools:** Extension Tools.](/docs/UserGuide/etools/) Includes surface analysis, image correction, mosaic, merge, ...
> 
> + [**carto:** Cartography.](/docs/UserGuide/carto/) Includes raster and vector data plotting, as well as generation of north arrows, scale bars, ...
> 
> + [**math:** Mathematical Operations.](/docs/UserGuide/math/) Includes data smoothing, evaluation, filtering, stretching, enhancement, ...
> 
> + [**climet:** Climatic and Meteorological Index Calculation.](/docs/UserGuide/climet/) Includes climate indices, potential evapotranspiration, ...
> 
> + [**rsvi:** Remote Sensing Vegetation Indices.](/docs/UserGuide/rsvi/) Includes calculation of remote sensing vegetation indices, ...
> 
> + [**const:** Constants.](/docs/UserGuide/const/) Includes the field, geometry, data type and resample constants shared by every module, ...

## Original Intent

For most researchers in geoscience or meteorology, data processing is a massive undertaking, often taking hours or even days. Without proper tools or methods, it becomes extremely challenging to handle multi-temporal datasets (e.g., time-series remote sensing data) or large-scale studies (e.g., national-level analysis).

Thus, the original purpose of building gma was to ***address these challenges***. As the library has evolved through successive versions, its capabilities have grown increasingly rich and robust, enabling it to solve an ever-widening range of problems.
