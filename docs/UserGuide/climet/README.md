---
title: Contents
date: 2026-11-21
---

`gma.climet` provides the computation of climatic elements, the diagnosis of time series and a set of drought and moisture indices. It is organised in four submodules:

| submodule | contents |
|---|---|
| **astronomy** | astronomical quantities recommended by FAO-56: solar declination, Earth-Sun relative distance, extraterrestrial radiation, sunset hour angle, day light hours |
| **diagnosis** | homogeneity tests and change-point detection: Mann-Kendall, Pettitt, Buishand, SNHT |
| **et0** | potential evapotranspiration: Hargreaves, Penman-Monteith (FAO-56), Thornthwaite |
| **index** | drought and moisture indices: SPI, SPEI, SWAP, CWDI, PAP, PCI, RMI |

Every function page contains the **formula** (typeset with LaTeX), the **parameter and return descriptions**, the **explanation of the symbols** appearing in the formula, the **references**, and a **reproducible example**.

<p style="font-size: 110%;color:#616AE5;">Example data: <a href="/data/daily_ERA5_1991-2020.csv">daily_ERA5_1991-2020.csv</a> (daily, 10958 days) and <a href="/data/monthly_ERA5_1991-2020.csv">monthly_ERA5_1991-2020.csv</a> (monthly, 360 months). Both are ERA5 reanalysis series for Urumqi (43.83&deg;N / 87.55&deg;E / 836 m), 1991&ndash;2020.</p>

All items(functions/classes/consts) in this module are as follows:
|No.|item|type|introduce|
|---|---|---|---|
|1|[climet.astronomy.day_light_hours](/docs/UserGuide/climet/astronomy/day_light_hours.html)|function|Calculate daylight hours (h) based on the method recommended by FAO-56.|
|2|[climet.astronomy.declination](/docs/UserGuide/climet/astronomy/declination.html)|function|Calculate declination (red) based on the method recommended by FAO-56.|
|3|[climet.astronomy.earth_sun_relative_distance](/docs/UserGuide/climet/astronomy/earth_sun_relative_distance.html)|function|Calculate sun earth relative distance (AU) based on the method recommended by FAO-56.|
|4|[climet.astronomy.solar_radiation_flux_oa](/docs/UserGuide/climet/astronomy/solar_radiation_flux_oa.html)|function|Calculate extraatmospheric solar radiation flux (MJ/m2) based on the method recommended by FAO-56.|
|5|[climet.astronomy.time_angle](/docs/UserGuide/climet/astronomy/time_angle.html)|function|Calculate hour angle based on the method recommended by FAO-56 (t).|
|6|[climet.diagnosis.Buishand](/docs/UserGuide/climet/diagnosis/Buishand.html)|function|Checks homogeneity test using Buishand's methods proposed in T. A. Buishand (1982).|
|7|[climet.diagnosis.MannKendall](/docs/UserGuide/climet/diagnosis/MannKendall.html)|function|Mutation test for time series data based on Mann-Kendall method.|
|8|[climet.diagnosis.Pettitt](/docs/UserGuide/climet/diagnosis/Pettitt.html)|function|Checks homogeneity test using A. N. Pettitt's (1979) method.|
|9|[climet.diagnosis.SNHT](/docs/UserGuide/climet/diagnosis/SNHT.html)|function|Checks homogeneity test using H. Alexandersson (1986) method.|
|10|[climet.et0.Hargreaves](/docs/UserGuide/climet/et0/Hargreaves.html)|function|Calculate daily potential evapotranspiration based on the Hargreaves (1998) method.|
|11|[climet.et0.PenmanMonteith](/docs/UserGuide/climet/et0/PenmanMonteith.html)|function|Calculate daily crop reference evapotranspiration based on the Penman-Monteith (FAO-56) method.|
|12|[climet.et0.Thornthwaite](/docs/UserGuide/climet/et0/Thornthwaite.html)|function|Calculate monthly potential evapotranspiration based on the Thornthwaite (1948) method.|
|13|[climet.index.CWDI](/docs/UserGuide/climet/index/CWDI.html)|function|Calculate Crop Water Deficit Index.|
|14|[climet.index.PAP](/docs/UserGuide/climet/index/PAP.html)|function|Calculate fluctuation of precipitation to multi-year averages.|
|15|[climet.index.PCI](/docs/UserGuide/climet/index/PCI.html)|function|Calculate Precipitation Concentration Index.|
|16|[climet.index.RMI](/docs/UserGuide/climet/index/RMI.html)|function|Calculate Relative Moisture Index.|
|17|[climet.index.SPEI](/docs/UserGuide/climet/index/SPEI.html)|function|Calculate the Standardized Precipitation Evapotranspiration Index.|
|18|[climet.index.SPI](/docs/UserGuide/climet/index/SPI.html)|function|Calculate the Standardized Precipitation Index.|
|19|[climet.index.SWAP](/docs/UserGuide/climet/index/SWAP.html)|function|Calculate the Standardized Weighted Average of Precipitation.|
