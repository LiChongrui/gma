---
title: Contents
date: 2026-12-21
---

`gma.climet` provides the computation of climatic elements, the diagnosis of time series and a set of drought and moisture indices. It is organised in five submodules:

| submodule | contents |
|---|---|
| **astronomy** | astronomical quantities recommended by FAO-56: solar declination, Earth-Sun relative distance, extraterrestrial radiation, sunset hour angle, day light hours |
| **diagnosis** | homogeneity tests and change-point detection: Mann-Kendall, Pettitt, Buishand, SNHT; trend tests: MannKendallTrend, SenSlope, LinearTrend; multiple change points: MultiChangePoint; permutation p values: PValue |
| **et0** | potential evapotranspiration: Penman-Monteith (FAO-56), Hargreaves, Thornthwaite, Priestley-Taylor, Makkink |
| **index** | drought and moisture indices: SPI, SPEI, SWAP, SPIW, Standardize, CWDI, EDDI, MCI, PAP, PCI, RDI, RMI, SESR |
| **thermo** | thermodynamic diagnostics of moist air: saturation and actual vapor pressure, dew point, relative humidity, wet bulb temperature, potential temperature, lifting condensation level |

Every function page contains the **formula** (typeset with LaTeX), the **parameter and return descriptions**, the **explanation of the symbols** appearing in the formula, the **references**, and a **reproducible example**.

|Item|Type|Description|
|---|---|---|
|[climet.astronomy.day_light_hours](/docs/UserGuide/climet/astronomy/day_light_hours.html)|function|Calculate daylight hours (h) based on the method recommended by FAO-56.|
|[climet.astronomy.declination](/docs/UserGuide/climet/astronomy/declination.html)|function|Calculate declination (red) based on the method recommended by FAO-56.|
|[climet.astronomy.earth_sun_relative_distance](/docs/UserGuide/climet/astronomy/earth_sun_relative_distance.html)|function|Calculate sun earth relative distance (AU) based on the method recommended by FAO-56.|
|[climet.astronomy.solar_radiation_flux_oa](/docs/UserGuide/climet/astronomy/solar_radiation_flux_oa.html)|function|Calculate extraatmospheric solar radiation flux (MJ/m2) based on the method recommended by FAO-56.|
|[climet.astronomy.time_angle](/docs/UserGuide/climet/astronomy/time_angle.html)|function|Calculate hour angle based on the method recommended by FAO-56 (t).|
|[climet.diagnosis.Buishand](/docs/UserGuide/climet/diagnosis/Buishand.html)|function|Checks homogeneity test using Buishand's methods proposed in T. A. Buishand (1982).|
|[climet.diagnosis.LinearTrend](/docs/UserGuide/climet/diagnosis/LinearTrend.html)|function|Calculate the ordinary least squares trend of a series.|
|[climet.diagnosis.MannKendall](/docs/UserGuide/climet/diagnosis/MannKendall.html)|function|Mutation test for time series data based on Mann-Kendall method.|
|[climet.diagnosis.MannKendallTrend](/docs/UserGuide/climet/diagnosis/MannKendallTrend.html)|function|Calculate the Mann-Kendall trend test of a series.|
|[climet.diagnosis.MultiChangePoint](/docs/UserGuide/climet/diagnosis/MultiChangePoint.html)|function|Detect multiple change points in a series by binary segmentation.|
|[climet.diagnosis.Pettitt](/docs/UserGuide/climet/diagnosis/Pettitt.html)|function|Checks homogeneity test using A. N. Pettitt's (1979) method.|
|[climet.diagnosis.PValue](/docs/UserGuide/climet/diagnosis/PValue.html)|function|Monte-Carlo (permutation) p value for homogeneity tests.|
|[climet.diagnosis.SenSlope](/docs/UserGuide/climet/diagnosis/SenSlope.html)|function|Calculate the Sen's slope (Theil-Sen estimator) of a series.|
|[climet.diagnosis.SNHT](/docs/UserGuide/climet/diagnosis/SNHT.html)|function|Checks homogeneity test using H. Alexandersson (1986) method.|
|[climet.et0.Hargreaves](/docs/UserGuide/climet/et0/Hargreaves.html)|function|Calculate daily potential evapotranspiration based on the Hargreaves (1998) method.|
|[climet.et0.Makkink](/docs/UserGuide/climet/et0/Makkink.html)|function|Calculate daily crop reference evapotranspiration based on the Makkink (1957) method.|
|[climet.et0.PenmanMonteith](/docs/UserGuide/climet/et0/PenmanMonteith.html)|function|Calculate daily crop reference evapotranspiration based on the Penman-Monteith (FAO-56) method.|
|[climet.et0.PriestleyTaylor](/docs/UserGuide/climet/et0/PriestleyTaylor.html)|function|Calculate daily crop reference evapotranspiration based on the Priestley-Taylor (1972) method.|
|[climet.et0.Thornthwaite](/docs/UserGuide/climet/et0/Thornthwaite.html)|function|Calculate monthly potential evapotranspiration based on the Thornthwaite (1948) method.|
|[climet.index.CWDI](/docs/UserGuide/climet/index/CWDI.html)|function|Calculate Crop Water Deficit Index.|
|[climet.index.EDDI](/docs/UserGuide/climet/index/EDDI.html)|function|Calculate the Evaporative Demand Drought Index.|
|[climet.index.MCI](/docs/UserGuide/climet/index/MCI.html)|function|Calculate the Meteorological Drought Composite Index.|
|[climet.index.PAP](/docs/UserGuide/climet/index/PAP.html)|function|Calculate fluctuation of precipitation to multi-year averages.|
|[climet.index.PCI](/docs/UserGuide/climet/index/PCI.html)|function|Calculate Precipitation Concentration Index.|
|[climet.index.RDI](/docs/UserGuide/climet/index/RDI.html)|function|Calculate the Reconnaissance Drought Index.|
|[climet.index.RMI](/docs/UserGuide/climet/index/RMI.html)|function|Calculate Relative Moisture Index.|
|[climet.index.SESR](/docs/UserGuide/climet/index/SESR.html)|function|Calculate the Standardized Evapotranspiration Stress Ratio.|
|[climet.index.SPEI](/docs/UserGuide/climet/index/SPEI.html)|function|Calculate the Standardized Precipitation Evapotranspiration Index.|
|[climet.index.SPI](/docs/UserGuide/climet/index/SPI.html)|function|Calculate the Standardized Precipitation Index.|
|[climet.index.SPIW](/docs/UserGuide/climet/index/SPIW.html)|function|Calculate the Standardized Weighted Average Precipitation.|
|[climet.index.Standardize](/docs/UserGuide/climet/index/Standardize.html)|function|Standardize a series by fitting a distribution to its accumulated values.|
|[climet.index.SWAP](/docs/UserGuide/climet/index/SWAP.html)|function|Calculate the Standardized Weighted Average of Precipitation.|
|[climet.index.Palmers](/docs/UserGuide/climet/index/Palmers.html)|function|Calculate the four Palmer indices in one pass.|
|[climet.index.scPDSI](/docs/UserGuide/climet/index/scPDSI.html)|function|Calculate the self-calibrating Palmer Drought Severity Index.|
|[climet.thermo.DewPoint](/docs/UserGuide/climet/thermo/DewPoint.html)|function|Calculate the dew point temperature by inverting the Tetens equation.|
|[climet.thermo.LCL](/docs/UserGuide/climet/thermo/LCL.html)|function|Calculate the lifting condensation level after Bolton (1980).|
|[climet.thermo.PotentialTemperature](/docs/UserGuide/climet/thermo/PotentialTemperature.html)|function|Calculate the potential temperature by the Poisson equation.|
|[climet.thermo.RelativeHumidity](/docs/UserGuide/climet/thermo/RelativeHumidity.html)|function|Calculate the relative humidity from the air temperature and the dew point.|
|[climet.thermo.SaturationVaporPressure](/docs/UserGuide/climet/thermo/SaturationVaporPressure.html)|function|Calculate the saturation vapor pressure after the Tetens equation of FAO-56.|
|[climet.thermo.VaporPressure](/docs/UserGuide/climet/thermo/VaporPressure.html)|function|Calculate the actual vapor pressure.|
|[climet.thermo.WetBulbTemperature](/docs/UserGuide/climet/thermo/WetBulbTemperature.html)|function|Calculate the wet bulb temperature by solving the psychrometric equation.|

## Example

```python
from gma import sample_data
from gma.climet import astronomy, index

d = sample_data.get('monthly')
print(index.SPI(d.data['pr']).round(2)[:5])
print(astronomy.day_light_hours([15, 46, 74], 39.5).round(2).ravel())
```

```text
[ 0.24 -0.36  0.95 -1.93  1.94]
[ 9.51 10.51 11.7 ]
```
