"""Mean elevation per county: raster statistics onto a classed polygon map.

Run: python examples/zonal_elevation.py
Out: examples/figures/zonal_elevation.png
"""

import gma
import matplotlib
matplotlib.use('Agg')
import numpy as np
from gma import gio, smc, sample_data as sd
from gma.carto import inres
from gma.carto.plot import MapFrame

# Step 1 - open the raster and the polygon layer that share one CRS
dem = gio.open_raster(sd.path('dem'))
counties = gio.open_vector(sd.path('counties'))

# Step 2 - one mean value per polygon, in feature order
stats = smc.extraction.zonal_statistics(counties, dem, agg_fun=np.mean)

# Step 3 - write the values back into the attribute table as a new field
counties.add_field('mean_ele', 'FLOAT')
for fid, value in enumerate(stats['statistics']):
    feat = counties.get_feature(fid)
    feat['mean_ele'] = round(float(value), 1)
    counties.set_feature(feat, fid)

# Step 4 - map the new field as four quantile classes
compass = inres.Composs.Dial(size=9)
bar = inres.ScaleBar.Alternating(length=0.22, divisions=2, decimals=0,
                                 unit='m', size=9)

mf = MapFrame()
pv = mf.add_vector(counties, field='mean_ele', method='quantile', k=4,
                   cmap='YlOrBr', edgecolors='#5F5F5F', linewidths=0.8)
pv.add_legend(title='Mean elevation (m)', loc=(0.03, 0.12))
mf.add_graticule(lon_range=[94.00, 94.02], lat_range=[39.48, 39.50],
                 colors='#AEB6C2', linewidths=0.5, linestyles=(0, (4, 3)))
mf.add_appearance(compass, loc=(0.06, 0.78), size=0.065)
mf.add_appearance(bar, loc=(0.58, 0.16))

fig = mf.ax.figure
fig.set_size_inches(7.2, 6.4)
fig.savefig(r'examples/figures/zonal_elevation.png', dpi=150,
            bbox_inches='tight', pad_inches=0.06)
print(stats.round(1).to_string())
