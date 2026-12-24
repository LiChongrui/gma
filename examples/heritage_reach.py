"""Heritage reach: how much of Luoyang lies within 3 km of a relic site?

The six protected relic polygons of Luoyang are small, but heritage planning asks
about their neighbourhood, not about their outline. A 3 km buffer turns them into
a walking band; cutting the band with the prefecture and with every county answers
three questions at once. How much ground is inside the band? Which counties it
never reaches? And how much of a 5 km sampling grid it actually touches?

The band covers 450.7 km2, 3.0 percent of the prefecture, and it falls inside
seven of the fourteen counties: the seven urban districts on the Luo river. The
other seven counties get nothing at all, and 32 of 701 grid cells carry the band.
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

# 1. The prefecture, its counties and the relic polygons
bnd = gio.open_vector('examples/data/luoyang.gpkg')
county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
her = gio.open_vector('examples/data/luoyang_heritage.gpkg').to_crs(proj)
one = county.calculate_geometry(area = 'Area', keep_fields = False).dissolve()
total = one.calculate_geometry(area = 'Area')[0].fields['Area'] / 1e6

# 2. The reach band: six relics buffered by 3 km and merged into one polygon
band = her.buffer(distance = 3000, dissolve = True)
band = band.calculate_geometry(area = 'Band', keep_fields = False)
gross = band[0].fields['Band'] / 1e6

# 3. The part of the band that falls inside the prefecture
inside = band.intersection(one).calculate_geometry(area = 'Inside')
covered = sum(ft.fields['Inside'] for ft in inside) / 1e6
share = covered / total

# 4. The band cut by county, summed per county: who is served, who is not
cut = band.intersection(county).calculate_geometry(area = 'Covered',
                                                   keep_fields = True)
per_county = cut.calculate_statistics({'sum': ['Covered']}, case = 'L1_县级')
served = [(ft.fields['Covered_sum'] / 1e6, ft.fields['L1_县级']) for ft in per_county]
served.sort(reverse = True)

# 5. What the band leaves over: the prefecture minus the band
left = one.erase(band).calculate_geometry(area = 'Left')
spared = sum(ft.fields['Left'] for ft in left) / 1e6

# 6. A 5 km grid: how many cells the band touches, how many it never reaches
grid = one.gen_grid(size = 5000).clip(one)
hit = grid.select_overlay(band, method = 'Intersects')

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

# 10. The frame, the counties as a quiet base, and the sampling grid under the band
mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
mf.set_border(linewidths = 1.0)
mf.add_vector(one, facecolors = '#F6F4EE', edgecolors = 'none')
mf.add_vector(grid, facecolors = 'none', edgecolors = '#D5D0C4',
              linewidths = 0.18)
mf.add_vector(county, facecolors = 'none', edgecolors = '#8C8577',
              linewidths = 0.45)

# 11. The cells the band touches, then the band itself, then the relics inside it
mf.add_vector(hit, facecolors = 'none', edgecolors = '#A6611A',
              linewidths = 0.35)
mf.add_vector(band, facecolors = '#DFC27D', edgecolors = '#8C5109',
              linewidths = 0.6)
mf.add_vector(her, facecolors = '#8C5109', edgecolors = '#5B3406',
              linewidths = 0.4)
mf.add_vector(one.boundary(), facecolors = 'none', edgecolors = '#2F3742',
              linewidths = 1.0)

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
         'Ground within 3 km of a relic site', ha = 'center', va = 'bottom',
         fontsize = 10)

fig.text((pad_l + box_w / 2) / fig_w, (pad_b + box_h + 0.09) / fig_h,
         f'Buffer of six relic polygons, clipped to the prefecture, over a '
         f'5 km grid', ha = 'center', va = 'bottom', fontsize = 8.5)

note = (f'{covered:,.0f} km² inside the band, {share:.1%} of {total:,.0f} km²; '
        f'{len(served)} of {len(county)} counties hold part of it, the largest '
        f'{served[0][0]:,.0f} km², and {len(hit)} of {len(grid)} grid cells touch it')
fig.text(0.5, 0.050, note, ha = 'center', fontsize = 8.5)

fig.text(0.5, 0.012, f'The band covers {gross:,.0f} km², so {spared:,.0f} km² of the '
         f'prefecture, {spared / total:.1%}, is out of its reach',
         ha = 'center', fontsize = 8.5)

# 15. Save
fig.savefig('examples/figures/heritage_reach.png', bbox_inches = 'tight')

# 16. The audit trail: what each county gets, and what is left over
print(f'prefecture {total:,.1f} km², band {gross:,.1f} km², inside {covered:,.1f} km² '
      f'({share:.2%})')
print(f'uncovered {spared:,.1f} km², grid {len(grid)} cells of 25 km², '
      f'{len(hit)} touched')
for amount, name in served:
    print(f'  {name:<8} {amount:8.1f} km²  {amount / total:.2%} of the prefecture')
spared_names = [ft.fields['县级'] for ft in county
                if ft.fields['县级'] not in {name for _, name in served}]
print(f'  untouched: {", ".join(spared_names)}')
