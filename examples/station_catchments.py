"""Seven stations, seven catchments: `voronoi_diagram` on a real network.

The weather stations of Luoyang are spread over 15 234 km2 of hill and plain.
A Voronoi diagram turns them into catchments, each cell holding every point that
is nearer to its own station than to any other, and clipping the cells to the
prefecture turns them into an exact partition: the seven areas add up to the
prefecture itself.
"""

from gma import crs, gio, smc
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

# 0. An Albers projection fitted to Luoyang: 112E, standard parallels 33N/35N
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. The prefecture, its counties and the seven stations
bnd = gio.open_vector('examples/data/luoyang.gpkg')
county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
stat = gio.open_vector('examples/data/luoyang_stations.gpkg').to_crs(proj)
one = county.dissolve()
area = one.calculate_geometry(area = True)[0].fields['Area'] / 1e6

# 2. The diagram, cut to the prefecture so that no cell spills offshore
cells = stat.voronoi_diagram(ext_frame_size = 20000).clip(one)
cells = cells.calculate_geometry(area = 'Cell', keep_fields = True)
sizes = sorted(ft.fields['Cell'] / 1e6 for ft in cells)
span = sum(sizes)

# 3. Seven fills, one per station, in the order the stations come
fills = ['#C9D6DF', '#E4C7A1', '#B9CDA6', '#D8B4A0',
         '#A9BCCF', '#E0D2B8', '#C3B2C8']

# 4. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

# 5. The window, a little wider than the prefecture
xb0, yb0, xb1, yb1 = bnd.bounds
pad_x, pad_y = 0.09 * (xb1 - xb0), 0.09 * (yb1 - yb0)
bounds = (xb0 - pad_x, yb0 - pad_y, xb1 + pad_x, yb1 + pad_y)

# 6. A square panel, wide enough for the graticule labels to breathe
corners = smc.query.coord_transform([(bounds[0], bounds[1]), (bounds[2], bounds[1]),
                                     (bounds[2], bounds[3]), (bounds[0], bounds[3])],
                                    in_crs = 'EPSG:4326', out_crs = proj)
east, north = corners[:, 0], corners[:, 1]
asp = (east.max() - east.min()) / (north.max() - north.min())
fig_w, fig_h = 7.4, 6.4
box_w, pad_l, pad_b = 5.30, 0.62, 0.62
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)
ax = fig.add_axes((pad_l / fig_w, pad_b / fig_h, box_w / fig_w, box_h / fig_h))

# 7. The frame, the counties as a quiet base, and the seven catchments
mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
mf.set_border(linewidths = 1.0)
mf.add_vector(one, facecolors = '#F6F4EE', edgecolors = 'none')
mf.add_vector(cells, facecolors = fills, edgecolors = '#6B6455',
              linewidths = 0.7)
mf.add_vector(county, facecolors = 'none', edgecolors = '#8C8577',
              linewidths = 0.35)
mf.add_vector(one.boundary(), facecolors = 'none', edgecolors = '#2F3742',
              linewidths = 1.0)

# 8. The stations themselves, the points the cells are built around
mf.add_vector(stat, facecolors = '#1D3557', edgecolors = '#FFFFFF',
              pointmarkers = 'o', pointsizes = 30, linewidths = 0.6)

# 9. Graticules, ticks and labels on all four sides
gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
gtl.set_outline(linewidths = 0.5)
gtl.set_ticks(lengths = 0.010, linewidths = 0.7, edgecolors = 'black')
gtl.set_labels(size = 7, decimals = 1)

# 10. Compass and scale bar inside the frame
arw = inres.Composs.Arrow()
arw_ = mf.add_appearance(arw, loc = (0.09, 0.66), size = 0.045,
                         text_prop_label = {'fontsize': 7})
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0, unit = 'km',
                                 pad = (0.02, 0.13), height = 0.05)
halo = [pe.withStroke(linewidth = 1.4, foreground = 'white')]
scl_ = mf.add_appearance(scl, loc = (0.10, 0.10), size = 0.250,
                         text_prop_label = {'fontsize': 7, 'path_effects': halo},
                         text_prop_unit = {'fontsize': 7, 'path_effects': halo})

# 11. Name the sheet and give the numbers that the picture stands on
fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.20) / fig_h,
         'Catchment of every station', ha = 'center', va = 'bottom', fontsize = 10)

fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.09) / fig_h,
         f'Voronoi diagram of seven stations, clipped to the prefecture, '
         f'{len(cells)} cells', ha = 'center', va = 'bottom', fontsize = 8.5)

note = (f'Cell areas run from {sizes[0]:,.0f} to {sizes[-1]:,.0f} km², a factor of '
        f'{sizes[-1] / sizes[0]:.1f}, and add up to {span:,.0f} km², the prefecture exactly. '
        f'A station draws {span / len(cells):,.0f} km² of ground on average.')
fig.text(0.5, 0.035, note, ha = 'center', fontsize = 8.5)

# 12. Save
fig.savefig('examples/figures/station_catchments.png', bbox_inches = 'tight')
