"""China overview: one frame, every decoration in place.

Run: python examples/china_overview.py
Out: examples/figures/china_overview.png
"""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[72, 16, 136, 54])

mf.add_vector(inres.WorldLayer.Country, facecolors='#F5F2E7',
              edgecolors='#9AA3AE', linewidths=0.45)
mf.add_vector(inres.WorldLayer.Lake, facecolors='#CDE7F5',
              edgecolors='#7FB7DC', linewidths=0.35)
mf.add_vector(inres.WorldLayer.River, edgecolors='#7FB7DC', linewidths=0.45)

gl = mf.add_graticule(lon_range=range(70, 140, 15),
                      lat_range=range(15, 60, 10),
                      colors='#AEB6C2', linewidths=0.5,
                      linestyles=(0, (4, 3)))
gl.set_ticks()
gl.set_labels()

mf.add_appearance(inres.Composs.Rose, loc=(0.025, 0.80), size=0.11)
mf.add_appearance(inres.ScaleBar.Alternating, loc=(0.58, 0.07),
                  size=0.40,
                  app_kwargs={'length': 0.95, 'divisions': 2,
                              'decimals': 0, 'size': 6})

cities = [(116.40, 39.90, 'Beijing'), (121.47, 31.23, 'Shanghai'),
          (113.26, 23.13, 'Guangzhou'), (104.07, 30.67, 'Chengdu')]
for lon, lat, name in cities:
    mf.ax.plot(lon, lat, marker=inres.MarkerPath.Pin(), markersize=13,
               markerfacecolor='#D9534F', markeredgecolor='white',
               markeredgewidth=0.9, linestyle='none', zorder=6)
    mf.ax.text(lon + 1.4, lat + 0.6, name, fontsize=7.5,
               color='#3A3F45', zorder=6)

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/china_overview.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
