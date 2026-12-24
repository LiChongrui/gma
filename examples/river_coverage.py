"""River network: 777 km of water, and which counties it actually serves.

The river layer covers the middle reaches of the Yellow river basin, so the first
job is a clip: only the reaches inside Luoyang count. The clipped network is then
cut by county and summed, which gives length and drainage density per county, and
every reach is tested against every county to find the ones that cross a border.

The network holds 777 km inside 15 234 km², or 0.051 km per km². Length is spread
very unevenly: Songxian carries 171 km, Laochengqu only 3 km, and density runs from
0.023 to 0.284 km per km². Six of the eight named rivers cross a county line, the
Yi-Luo river reaching eight of the fourteen.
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

# 1. The prefecture, its counties and the regional river network
bnd = gio.open_vector('examples/data/luoyang.gpkg')
county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
riv = gio.open_vector('examples/data/luoyang_rivers.gpkg').to_crs(proj)
one = county.dissolve()
total = one.calculate_geometry(area = 'Area')[0].fields['Area'] / 1e6

# 2. Only the reaches inside the prefecture: the layer runs far beyond it
inner = riv.clip(one)
inner = inner.calculate_geometry(length = 'Length', keep_fields = True)
lengths = [(ft.fields['Length'] / 1e3, ft.fields['NAME']) for ft in inner]
network = sum(length for length, _ in lengths)

# 3. Length per county, summed from the cut reaches
seg = inner.intersection(county).calculate_geometry(length = 'Seg',
                                                    keep_fields = True)
per_county = seg.calculate_statistics({'sum': ['Seg']}, case = 'L1_县级')
area = county.calculate_geometry(area = 'Area', keep_fields = True)
mix = per_county.join(area, left_on = 'L1_县级', right_on = '县级')

# 4. Drainage density: metres of channel per square kilometre of county
rows = [(ft.fields['Seg_sum'] / 1e3, ft.fields['Seg_sum'] * 1e3 / ft.fields['Area'],
         ft.fields['L1_县级']) for ft in mix]
rows.sort(reverse = True)

# 5. Named rivers and the counties each one passes through
where = {}
for ft in inner:
    for ct in county:
        if ft.geom.intersects(ct.geom):
            where.setdefault(ft.fields['NAME'], set()).add(ct.fields['县级'])
shared = sorted(where, key = lambda name: -len(where[name]))
crossing = [name for name in shared if len(where[name]) > 1]

# 6. Width follows the stream order: trunk lines heavy, branches thin
widths = {1: 1.1, 4: 0.7, 5: 0.45}
lines = [widths[ft.fields['LEVEL_RIVE']] for ft in inner]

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

# 10. The frame, the ground, the county borders and then the network on top
mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
mf.set_border(linewidths = 1.0)
mf.add_vector(one, facecolors = '#F6F4EE', edgecolors = 'none')
mf.add_vector(county, facecolors = 'none', edgecolors = '#B4AC9C',
              linewidths = 0.35)
mf.add_vector(inner, facecolors = 'none', edgecolors = '#2A6F97', linewidths = lines)
mf.add_vector(one.boundary(), facecolors = 'none', edgecolors = '#2F3742',
              linewidths = 1.0)

# 11. Graticules, ticks and labels on all four sides
gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
gtl.set_outline(linewidths = 0.5)
gtl.set_ticks(lengths = 0.010, linewidths = 0.7, edgecolors = 'black')
gtl.set_labels(size = 7, decimals = 1)

# 12. Compass and scale bar inside the frame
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

# 13. Name the sheet and give the numbers that the picture stands on
fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.20) / fig_h,
         'River network of the prefecture', ha = 'center', va = 'bottom',
         fontsize = 10)

fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.09) / fig_h,
         'Reaches clipped to the prefecture, line weight by stream order',
         ha = 'center', va = 'bottom', fontsize = 8.5)

fig.text(0.5, 0.050, f'{network:,.0f} km of channel in {total:,.0f} km², '
         f'{network / total:.3f} km per km²', ha = 'center', fontsize = 8.5)

fig.text(0.5, 0.012, f'County length {rows[-1][0]:,.0f} to {rows[0][0]:,.0f} km, '
         f'density {min(r[1] for r in rows):.3f} to {max(r[1] for r in rows):.3f} '
         f'km per km²; {len(crossing)} of {len(where)} named rivers cross a border',
         ha = 'center', fontsize = 8.5)

# 14. Save
fig.savefig('examples/figures/river_coverage.png', bbox_inches = 'tight')

# 15. The audit trail behind the sheet
print(f'network {network:,.1f} km in {total:,.1f} km², {network / total:.4f} km/km²')
print(f'{len(inner)} reaches, longest {max(lengths)[0]:,.1f} km, '
      f'shortest {min(lengths)[0]:,.2f} km')
for length, density, name in rows:
    print(f'  {name:<8} {length:7.1f} km  {density:.3f} km/km²')
for name in shared:
    print(f'  {name:<10} {len(where[name])} counties')