"""Station network: half of Luoyang is more than 20 km from a weather station.

What a rain gauge network can resolve depends on spacing, not on count. Voronoi
cells split the prefecture into the ground each station is nearest to; a 3 km grid
then measures how far every patch of ground sits from its station, and the worst
patch is where a new station would earn the most.

The seven cells run from 962 to 4 477 km². On the 3 km grid 48.8 percent of the
cells lie beyond 20 km from any station, the far end of the county gap is 49.5 km,
and the emptiest patch is 76.5 km from the nearest gauge. The seven seats enclose
only 4 773 km² between them, 31 percent of the prefecture.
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
total = one.calculate_geometry(area = 'Area')[0].fields['Area'] / 1e6

# 2. Voronoi cells cut to the prefecture: the ground each station answers for
cells = stat.voronoi_diagram(ext_frame_size = 20000).clip(one)
cells = cells.calculate_geometry(area = 'Cell', keep_fields = True)
sizes = sorted(ft.fields['Cell'] / 1e6 for ft in cells)

# 3. Distance from every county seat to its nearest station
names = {ft.fid: ft.fields['县级'] for ft in county}
gaps = county.centroid().distance(stat)
per_county = gaps.calculate_statistics({'min': ['distance']}, case = 'self_fid')
seats = sorted((ft.fields['distance_min'] / 1e3, names[ft.fields['self_fid']])
               for ft in per_county)

# 4. A 3 km grid over the prefecture, and the distance of every cell to a station
grid = one.gen_grid(size = 3000).clip(one)
grid_d = grid.distance(stat)
grid_min = grid_d.calculate_statistics({'min': ['distance']}, case = 'self_fid')

# 5. The emptiest cells: how far, how many, and where the worst one sits
worst = sorted((ft.fields['distance_min'], ft.fields['self_fid'])
               for ft in grid_min)[-1]
vacant = [ft for ft in grid_min if ft.fields['distance_min'] > 20000]
far = grid.query(f'SELECT * FROM {grid.name} WHERE fid = {worst[1]}')
cx, cy = far[0].geom.centroid().bounds[:2]
lon, lat = smc.query.coord_transform([(cx, cy)], in_crs = proj,
                                     out_crs = 'EPSG:4326')[0]

# 6. The ring each station can claim at 20 km, drawn to show the gaps
rings = stat.buffer(distance = 20000)

# 7. What the network spans at all: the triangles the seven seats enclose
mesh = stat.delaunay_triangulation().calculate_geometry(area = 'Mesh')
mesh_area = sum(ft.fields['Mesh'] for ft in mesh) / 1e6

# 7. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

# 8. The window, a little wider than the prefecture
xb0, yb0, xb1, yb1 = bnd.bounds
pad_x, pad_y = 0.09 * (xb1 - xb0), 0.09 * (yb1 - yb0)
bounds = (xb0 - pad_x, yb0 - pad_y, xb1 + pad_x, yb1 + pad_y)

# 9. A square panel, wide enough for the graticule labels to breathe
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

# 10. The frame, the cells as a quiet base, then the 20 km rings and the stations
fills = ['#C9D6DF', '#E4C7A1', '#B9CDA6', '#D8B4A0',
         '#A9BCCF', '#E0D2B8', '#C3B2C8']
mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
mf.set_border(linewidths = 1.0)
mf.add_vector(cells, facecolors = fills, edgecolors = 'none')
mf.add_vector(county, facecolors = 'none', edgecolors = '#8C8577',
              linewidths = 0.35)
mf.add_vector(rings, facecolors = 'none', edgecolors = '#B2182B',
              linewidths = 0.5, linestyles = (0, (5, 3)))
mf.add_vector(one.boundary(), facecolors = 'none', edgecolors = '#2F3742',
              linewidths = 1.0)
mf.add_vector(stat, facecolors = '#1D3557', edgecolors = '#FFFFFF',
              pointmarkers = 'o', pointsizes = 30, linewidths = 0.6)

# 11. The emptiest patch, ringed so that the eye finds it at once
far_pt = far[0].geom.centroid()
mf.add_vector(far_pt.buffer(5000), facecolors = 'none', edgecolors = '#B2182B',
              linewidths = 0.9)
mf.add_vector(far_pt, facecolors = '#B2182B', edgecolors = '#67000D',
              pointmarkers = '*', pointsizes = 60, linewidths = 0.4)

# 12. Graticules, ticks and labels on all four sides
gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
gtl.set_outline(linewidths = 0.5)
gtl.set_ticks(lengths = 0.010, linewidths = 0.7, edgecolors = 'black')
gtl.set_labels(size = 7, decimals = 1)

# 13. Compass and scale bar inside the frame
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

# 14. Name the sheet and give the numbers that the picture stands on
fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.20) / fig_h,
         'Ground each station answers for', ha = 'center', va = 'bottom',
         fontsize = 10)

fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.09) / fig_h,
         'Voronoi cells of seven stations, with a 20 km ring around each one',
         ha = 'center', va = 'bottom', fontsize = 8.5)

fig.text(0.5, 0.070, f'Cells hold {sizes[0]:,.0f} to {sizes[-1]:,.0f} km², a factor '
         f'of {sizes[-1] / sizes[0]:.1f}, and add up to {sum(sizes):,.0f} km²',
         ha = 'center', fontsize = 8.5)

fig.text(0.5, 0.044, f'{len(vacant) / len(grid_min):.1%} of the 3 km grid is beyond '
         f'20 km from a station; the farthest point is {worst[0] / 1e3:,.0f} km out, '
         f'at {lon:.3f} E {lat:.3f} N', ha = 'center', fontsize = 8.5)

fig.text(0.5, 0.018, f'The seven seats triangulate into {len(mesh)} triangles over '
         f'{mesh_area:,.0f} km², {mesh_area / total:.0%} of the prefecture',
         ha = 'center', fontsize = 8.5)

# 15. Save
fig.savefig('examples/figures/station_gap.png', bbox_inches = 'tight')

# 16. The audit trail: the cells, the county seats, the emptiest patch
print(f'{len(cells)} cells, {sizes[0]:,.1f} to {sizes[-1]:,.1f} km², '
      f'sum {sum(sizes):,.1f} km², mean {total / len(cells):,.1f} km²')
for gap, name in seats:
    print(f'  {name:<8} seat {gap:5.1f} km from the nearest station')
print(f'grid {len(grid)} cells, {len(vacant)} beyond 20 km '
      f'({len(vacant) / len(grid_min):.1%})')
print(f'farthest cell {worst[0] / 1e3:,.2f} km at {lon:.4f} E, {lat:.4f} N')
print(f'triangulation {len(mesh)} triangles, {mesh_area:,.1f} km², '
      f'{mesh_area / total:.1%} of the prefecture')
