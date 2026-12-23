"""Overlay and distance tools of `gio.Layer` around six heritage sites.

Six city sites of Luoyang are wrapped in a 3 km band and a 1 km core, counted in
5 km cells over the whole prefecture, erased from the prefecture itself, and
finally linked to the seven weather stations by their shortest paths. Each panel
and the closing line carry what the tool returns, so the numbers can be checked
against the picture.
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

# 1. The prefecture, its counties, the six sites and the seven stations
bnd = gio.open_vector('examples/data/luoyang.gpkg')
county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
herit = gio.open_vector('examples/data/luoyang_heritage.gpkg').to_crs(proj)
stat = gio.open_vector('examples/data/luoyang_stations.gpkg').to_crs(proj)
one = county.dissolve()
area = one.calculate_geometry(area = True)[0].fields['Area'] / 1e6

# 2. Two bands, a ring, and the land that is left once the band is erased
core = herit.buffer(1000, dissolve = True)
band = herit.buffer(3000, dissolve = True)
ring = band.sym_difference(core)
rest = one.erase(band)
core_area = core.calculate_geometry(area = True)[0].fields['Area'] / 1e6
band_area = band.calculate_geometry(area = True)[0].fields['Area'] / 1e6
ring_area = ring.calculate_geometry(area = True)[0].fields['Area'] / 1e6
rest_area = rest.calculate_geometry(area = True)[0].fields['Area'] / 1e6

# 3. Which counties hold part of the band, and how many cells it touches
share = band.intersection(county)
hits = one.gen_grid(size = 5000).clip(one).intersection(band)
cells = one.gen_grid(size = 5000).clip(one)

# 4. For every station, the nearest site, and the path that connects the two
links = []
for ft in stat:
    name = ft.fields['站名']
    sub = stat.select(where = f"站名 = '{name}'")
    near = min(sub.distance(herit), key = lambda f: f.fields['distance'])
    site = herit.select(where = f"fid = {near.fields['other_fid']}")
    links.append((near.fields['distance'] / 1e3, site.shortest_line(sub),
                  site.closest_point(sub)))
near_km = min(l[0] for l in links)
far_km = max(l[0] for l in links)

# 5. One typographic scale for the whole sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 6.5
plt.rcParams['ytick.labelsize'] = 6.5

# 6. The window, a little wider than the prefecture
xb0, yb0, xb1, yb1 = bnd.bounds
pad_x, pad_y = 0.06 * (xb1 - xb0), 0.06 * (yb1 - yb0)
bounds = (xb0 - pad_x, yb0 - pad_y, xb1 + pad_x, yb1 + pad_y)

# 7. Three panels in a row, boxes that keep the shape of the window
corners = smc.query.coord_transform([(bounds[0], bounds[1]), (bounds[2], bounds[1]),
                                     (bounds[2], bounds[3]), (bounds[0], bounds[3])],
                                    in_crs = 'EPSG:4326', out_crs = proj)
east, north = corners[:, 0], corners[:, 1]
asp = (east.max() - east.min()) / (north.max() - north.min())
fig_w, fig_h = 10.9, 4.5
box_w, gap_x, pad_l, pad_b = 3.05, 0.72, 0.45, 0.60
box_h = box_w / asp

titles = [f'A 3 km band\n{band_area:,.0f} km², {100 * band_area / area:.1f} % of the land',
          f'5 km cells\n{len(cells)} cells, {len(hits)} touch the band',
          f'Nearest site\n{near_km:.1f} to {far_km:.1f} km']

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for i in range(3):

    x0 = pad_l + i * (box_w + gap_x)
    y0 = pad_b
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 8. The frame, the prefecture and its counties as a quiet base
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
    mf.set_border(linewidths = 1.0)
    mf.add_vector(one, facecolors = '#F2EFE8', edgecolors = 'none')
    mf.add_vector(county, facecolors = 'none', edgecolors = '#A9A290',
                  linewidths = 0.4)

    # 9. The two bands on the opening panel
    if i == 0:
        mf.add_vector(band, facecolors = (0.75, 0.42, 0.36, 0.35),
                      edgecolors = '#B03A2E', linewidths = 0.8)
        mf.add_vector(core, facecolors = 'none', edgecolors = '#7B2D26',
                      linewidths = 0.8, linestyles = (0, (4, 2)))

    # 10. The cells that the band runs through, on the second panel
    if i == 1:
        mf.add_vector(cells, facecolors = 'none', edgecolors = '#B3B0A6',
                      linewidths = 0.25)
        mf.add_vector(hits, facecolors = (0.72, 0.38, 0.32, 0.80),
                      edgecolors = '#7B2D26', linewidths = 0.3)
        mf.add_vector(band, facecolors = 'none', edgecolors = '#B03A2E',
                      linewidths = 0.8)

    # 11. The sites, always, and on the third panel the nearest path from
    #     every station to the site closest to it
    mf.add_vector(herit, facecolors = '#7B2D26', edgecolors = '#3F1A15',
                  linewidths = 0.6)
    if i == 2:
        for distance, line, point in links:
            mf.add_vector(line, facecolors = 'none', edgecolors = '#2A6F9E',
                          linewidths = 0.7, linestyles = (0, (4, 2)))
            mf.add_vector(point, facecolors = '#E08A5B', edgecolors = '#8A4B2A',
                          pointmarkers = 'o', pointsizes = 7, linewidths = 0.4)

    mf.add_vector(stat, facecolors = '#1D3557', edgecolors = '#FFFFFF',
                  pointmarkers = 'o', pointsizes = 14, linewidths = 0.5)

    # 12. Graticules, ticks and labels on all four sides
    gtl = mf.add_graticule(lon_range = [111.5, 112.5], lat_range = [34, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    gtl.set_outline(linewidths = 0.5)
    gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    gtl.set_labels(size = 6.5, decimals = 1)

    # 13. Name the panel above it, with the return of the tool underneath
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.13) / fig_h,
             titles[i], ha = 'center', va = 'bottom', fontsize = 8.5,
             linespacing = 1.3)

    # 14. Compass and scale bar, once, on the opening panel
    if i == 0:
        arw = inres.Composs.Arrow()
        arw_ = mf.add_appearance(arw, loc = (0.09, 0.55), size = 0.06,
                                 text_prop_label = {'fontsize': 7})
        scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                         numbers = 'ends', decimals = 0,
                                         unit = 'km', pad = (0.02, 0.13),
                                         height = 0.05)
        halo = [pe.withStroke(linewidth = 1.4, foreground = 'white')]
        scl_ = mf.add_appearance(scl, loc = (0.10, 0.10), size = 0.264,
                                 text_prop_label = {'fontsize': 6.5,
                                                    'path_effects': halo},
                                 text_prop_unit = {'fontsize': 6.5,
                                                   'path_effects': halo})

# 15. The closing line: what the overlays and the paths add up to
note = (f'Erasing the band leaves {rest_area:,.0f} km² of the prefecture, and the ring '
        f'between the 1 km core ({core_area:,.0f} km²) and the band covers '
        f'{ring_area:,.0f} km². {len(share)} of the 14 counties hold part of it.')
fig.text(0.5, 0.03, note, ha = 'center', fontsize = 8.5)

# 16. Save
fig.savefig('examples/figures/heritage_buffers.png', bbox_inches = 'tight')
