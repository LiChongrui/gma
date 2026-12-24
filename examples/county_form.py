"""County form: which of the fourteen counties is the least compact, and by how much?

Area alone does not say how hard a county is to administer. Three ratios compare
each county with the simplest shape that can hold it: circularity from the
perimeter, the share of the convex hull it fills, and the share of the minimum
bounding circle it fills. The minimum width in kilometres then says whether a
county is merely ragged or genuinely thin.

The fourteen counties span circularity 0.210 to 0.560 and hull fill 0.578 to 0.889.
Xigongqu is the least compact on two of the three counts, filling 58 percent of its
hull at a minimum width of 6.7 km; Songxian is the widest at 60.7 km and Mengjinqu
the least round at 0.210.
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

# 1. The counties, their area, perimeter shape and the tightest box around them
county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
geo = county.calculate_geometry(area = 'Area', circularity = 'Circ',
                                keep_fields = True)
hull = county.convex_hull().calculate_geometry(area = 'Hull')
circle = county.min_bounding_circle().calculate_geometry(area = 'Circle')
width = county.min_width().calculate_geometry(length = 'Width')

# 2. The three ratios that answer the question, one row per county
rows = []
for i, ft in enumerate(geo):
    rows.append({'i': i, 'name': ft.fields['县级'],
                 'area': ft.fields['Area'] / 1e6,
                 'circ': ft.fields['Circ'],
                 'hull': ft.fields['Area'] / hull[i].fields['Hull'],
                 'circle': ft.fields['Area'] / circle[i].fields['Circle'],
                 'width': width[i].fields['Width'] / 1e3})

# 3. The three counties worth drawing: the thinnest, the least round, the widest
thin = min(rows, key = lambda row: row['hull'])
round = min(rows, key = lambda row: row['circ'])
wide = max(rows, key = lambda row: row['width'])
panels = [('Xigong', thin), ('Mengjin', round), ('Songxian', wide)]

# 4. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 10.2, 5.4
box_w, gap, pad_l, pad_b = 2.55, 0.52, 0.42, 0.46
box_h = box_w

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for k, (label, row) in enumerate(panels):

    # 5. A square window around each county, so the three panels share one shape,
    #    wide enough for the bounding circle to sit inside the frame
    xb0, yb0, xb1, yb1 = county[row['i']].geom.bounds
    cx, cy = (xb0 + xb1) / 2, (yb0 + yb1) / 2
    radius = (circle[row['i']].fields['Circle'] / 3.141592653589793) ** 0.5
    half = max(0.62 * max(xb1 - xb0, yb1 - yb0), 1.25 * radius)
    lon, lat = smc.query.coord_transform([(cx - half, cy - half),
                                         (cx + half, cy + half)],
                                        in_crs = proj, out_crs = 'EPSG:4326').T
    bounds = (lon.min(), lat.min(), lon.max(), lat.max())

    # 6. Place the panel in the row
    x0 = pad_l + k * (box_w + gap)
    ax = fig.add_axes((x0 / fig_w, pad_b / fig_h, box_w / fig_w, box_h / fig_h))

    # 7. The county, then the hull and the bounding circle it is measured against
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
    mf.set_border(linewidths = 0.8)
    mf.add_vector(county[row['i']], facecolors = '#DCE4EA', edgecolors = '#2F3742',
                  linewidths = 0.7)
    mf.add_vector(hull[row['i']], facecolors = 'none', edgecolors = '#B2182B',
                  linewidths = 0.7, linestyles = (0, (4, 3)))
    mf.add_vector(circle[row['i']], facecolors = 'none', edgecolors = '#2166AC',
                  linewidths = 0.7, linestyles = (0, (2, 2)))

    # 8. The minimum width: the shortest way across the county
    mf.add_vector(width[row['i']], facecolors = 'none', edgecolors = '#1B7837',
                  linewidths = 1.4)

    # 9. Graticules and ticks, without printed labels: the panels are too small
    gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [33, 34, 35],
                           linewidths = 0.5, ls = (6, (6, 6)))
    gtl.set_outline(linewidths = 0.4)
    gtl.set_ticks(lengths = 0.012, linewidths = 0.5, edgecolors = 'black')

    # 10. Name the panel and give its numbers
    fig.text((x0 + box_w / 2) / fig_w, (pad_b + box_h + 0.16) / fig_h, label,
             ha = 'center', va = 'bottom', fontsize = 9)
    fig.text((x0 + box_w / 2) / fig_w, (pad_b + box_h + 0.05) / fig_h,
             f'hull {row["hull"]:.2f}, circle {row["circle"]:.2f}, '
             f'width {row["width"]:.1f} km', ha = 'center', va = 'bottom',
             fontsize = 7.5)

    # 11. Every panel carries its own compass and scale bar: the windows differ
    window = 2 * half / 1e3
    bar = min((5, 10, 15, 20, 25, 30, 40, 50), key = lambda v: abs(v - window / 3.2))
    arw = inres.Composs.Arrow()
    arw_ = mf.add_appearance(arw, loc = (0.865, 0.115), size = 0.05,
                             text_prop_label = {'fontsize': 6.5})
    scl = inres.ScaleBar.Alternating(divisions = 2, subdivisions = 1,
                                     numbers = 'ends', decimals = 0, unit = 'km',
                                     pad = (0.02, 0.16), height = 0.045)
    halo = [pe.withStroke(linewidth = 1.4, foreground = 'white')]
    scl_ = mf.add_appearance(scl, loc = (0.085, 0.085), size = bar / (0.95 * window),
                             text_prop_label = {'fontsize': 6.5,
                                                'path_effects': halo},
                             text_prop_unit = {'fontsize': 6.5,
                                               'path_effects': halo})

# 12. The rubrics of the sheet
fig.text(pad_l / fig_w, (pad_b + box_h + 0.44) / fig_h,
         'County form: the least compact counties of the prefecture',
         ha = 'left', va = 'bottom', fontsize = 10)
fig.text(pad_l / fig_w, (pad_b + box_h + 0.32) / fig_h,
         'Dashed red: convex hull, dotted blue: minimum bounding circle, '
         'green: minimum width', ha = 'left', va = 'bottom', fontsize = 7.5)

lo_c = min(row['circ'] for row in rows)
hi_c = max(row['circ'] for row in rows)
lo_h = min(row['hull'] for row in rows)
hi_h = max(row['hull'] for row in rows)
lo_w = min(row['width'] for row in rows)
hi_w = max(row['width'] for row in rows)

fig.text(0.5, 0.035, f'Circularity {lo_c:.3f} to {hi_c:.3f}, hull fill {lo_h:.3f} '
         f'to {hi_h:.3f} over {len(rows)} counties; minimum width {lo_w:.1f} to '
         f'{hi_w:.1f} km', ha = 'center', fontsize = 8.5)

# 13. Save
fig.savefig('examples/figures/county_form.png', bbox_inches = 'tight')

# 14. The audit trail: every county, sorted by the share of its hull it fills
print(f'{"county":<10}{"area km²":>10}{"circ":>8}{"hull":>8}{"circle":>8}'
      f'{"width km":>10}')
for row in sorted(rows, key = lambda row: row['hull']):
    print(f'{row["name"]:<10}{row["area"]:>10,.0f}{row["circ"]:>8.3f}'
          f'{row["hull"]:>8.3f}{row["circle"]:>8.3f}{row["width"]:>10.1f}')
