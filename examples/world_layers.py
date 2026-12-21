"""World base layers: ocean, land, country and water on one frame."""

import gma
import matplotlib
matplotlib.use('Agg')
from gma.carto import inres
from gma.carto.plot import MapFrame

mf = MapFrame(bounds=[-180, -58, 180, 84])

mf.add_vector(inres.WorldLayer.Ocean, facecolors='#D6EAF7')
mf.add_vector(inres.WorldLayer.Land, facecolors='#F6F3E8',
              edgecolors='#B0B8C2', linewidths=0.25)
mf.add_vector(inres.WorldLayer.Lake, facecolors='#CDE7F5',
              edgecolors='#8FC4E8', linewidths=0.25)
mf.add_vector(inres.WorldLayer.River, edgecolors='#8FC4E8',
              linewidths=0.35)

gl = mf.add_graticule(lon_range=range(-180, 180, 60),
                      lat_range=range(-60, 90, 30),
                      colors='#AEB6C2', linewidths=0.45,
                      linestyles=(0, (4, 3)))
gl.set_ticks()
gl.set_labels()
mf.set_border(color='#9AA3AE', linewidth=0.6)

fig = mf.ax.figure
fig.set_size_inches(10, 4.8)
fig.savefig(r'examples/figures/world_layers.png', dpi=150,
            bbox_inches='tight', pad_inches=0.02)
print('ok')
