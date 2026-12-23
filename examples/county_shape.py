"""Eight shape tools of `gio.Layer` on one prefecture outline.

The fourteen county polygons of Luoyang are dissolved into a single prefecture,
which is then wrapped in its envelope, its smallest rotated rectangle, its
bounding circle, its convex and its concave hull, walked into its vertices, and
simplified at two tolerances. Every panel carries what the tool costs, so the
sheet reads as a comparison rather than as a gallery.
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

# 1. The fourteen counties, merged into one prefecture of 15 234 km2
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
county = county.to_crs(proj)
one = county.dissolve()
outline = one.boundary()
area = one.calculate_geometry(area = True)[0].fields['Area'] / 1e6
ellipsoid = one.calculate_geometry(ellipsoid_area = True)[0].fields['EllipsoidArea'] / 1e6

# 2. The tools: five wrappings, the vertices, and two simplifications
convex = one.convex_hull()

panels = [('Envelope', one.envelope(), '#8E959E', (0, (5, 4)), 1.0, False),
          ('Rotated rectangle', one.min_rotated_rectangle(), '#2A6F9E',
           (0, (5, 4)), 1.0, False),
          ('Bounding circle', one.min_bounding_circle(), '#B03A2E', '-', 1.0, False),
          ('Convex hull', convex, '#7A5230', '-', 1.0, True),
          ('Concave hull', one.concave_hull(), '#3E7C59', (0, (4, 3)), 1.6, False),
          ('Vertices', one.vertices_to_points(), '#8C6D46', '-', 0.8, False),
          ('Simplified, 300 m', one.simplify(tolerance = 300), '#C68A2E', '-', 1.2, True),
          ('Simplified, 4 km', one.simplify(tolerance = 4000), '#8E5A2B', '-', 1.2, True)]

# 3. The two answers to "where is the middle" that a shape can be reduced to
centre = one.centroid()
inside = one.point_on_surface()
offset = centre.distance(inside)[0].fields['distance'] / 1e3

# 4. The number under each name: what the wrapping costs, what it keeps
labels = []
for name, layer, color, style, width, filled in panels:

    if layer.gtype == 'MultiPoint':
        count = layer.calculate_geometry(num_geometries = True)[0].fields['NumGeometries']
        line = f'{count:,} points'
    elif name.startswith('Simplified'):
        count = layer.calculate_geometry(num_points = True)[0].fields['NumPoints']
        keep = layer.calculate_geometry(area = True)[0].fields['Area'] / 1e6
        line = f'{count} nodes, area {100 * (keep - area) / area:+.2f} %'
    else:
        wrap = layer.calculate_geometry(area = True)[0].fields['Area'] / 1e6
        line = f'{wrap:,.0f} km², {100 * area / wrap:.0f} % filled'

    labels.append(f'{name}\n{line}')

# 5. One typographic scale for the whole sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 6.5
plt.rcParams['ytick.labelsize'] = 6.5

# 6. The window, opened a little wider than the prefecture so that every
#    wrapping, which always reaches past the outline, stays inside the frame
extent = gio.open_vector('examples/data/luoyang.gpkg').bounds
xb0, yb0, xb1, yb1 = extent
pad_x, pad_y = 0.15 * (xb1 - xb0), 0.15 * (yb1 - yb0)
bounds = (xb0 - pad_x, yb0 - pad_y, xb1 + pad_x, yb1 + pad_y)

# 7. Four columns, two rows, boxes that keep the shape of the window
corners = smc.query.coord_transform([(bounds[0], bounds[1]), (bounds[2], bounds[1]),
                                     (bounds[2], bounds[3]), (bounds[0], bounds[3])],
                                    in_crs = 'EPSG:4326', out_crs = proj)
east, north = corners[:, 0], corners[:, 1]
asp = (east.max() - east.min()) / (north.max() - north.min())
fig_w, fig_h = 13.0, 7.0
box_w, gap_x, gap_y, pad_l, pad_b = 2.55, 0.60, 0.66, 0.42, 0.66
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for i, (name, layer, color, style, width, filled) in enumerate(panels):

    # 8. Place the panel in the grid
    row, col = divmod(i, 4)
    x0 = pad_l + col * (box_w + gap_x)
    y0 = pad_b + (1 - row) * (box_h + gap_y)
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 9. The frame, and the prefecture that every tool starts from
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = bounds)
    mf.set_border(linewidths = 0.9)
    mf.add_vector(one, facecolors = '#F2EFE8', edgecolors = 'none')

    # 10. What this panel is about: a wrapping, a point cloud, or a simplification
    if layer.gtype in ('Point', 'MultiPoint'):
        mf.add_vector(layer, facecolors = color, edgecolors = 'none',
                      pointmarkers = '.', pointsizes = 1.2)
    elif filled:
        mf.add_vector(layer, facecolors = '#E7EDF2', edgecolors = color,
                      linewidths = width)
    else:
        mf.add_vector(layer, facecolors = 'none', edgecolors = color,
                      linewidths = width, linestyles = style)

    # 11. The outline stays on top, so every wrapping is read against it; the
    #     simplified panels draw only their own boundary, over the true fill
    if not name.startswith('Simplified'):
        mf.add_vector(outline, facecolors = 'none', edgecolors = '#2F3742',
                      linewidths = 0.9)

    # 12. The concave hull is read against the convex one that it tightens
    if name == 'Concave hull':
        mf.add_vector(convex, facecolors = 'none', edgecolors = '#C6AE93',
                      linewidths = 0.8, linestyles = (0, (3, 3)))

    # 13. Two answers to "where is the middle": centroid and a point inside
    if name == 'Vertices':
        mf.add_vector(centre, facecolors = '#B03A2E', edgecolors = '#B03A2E',
                      pointmarkers = 'x', pointsizes = 26, linewidths = 1.1)
        mf.add_vector(inside, facecolors = '#1D3557', edgecolors = '#1D3557',
                      pointmarkers = 'o', pointsizes = 26)

    # 14. Graticules, ticks and labels on all four sides
    gtl = mf.add_graticule(lon_range = [111, 112], lat_range = [34, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    gtl.set_outline(linewidths = 0.5)
    gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    gtl.set_labels(size = 6.5, decimals = 1)

    # 15. Name the panel above it, with the cost of the tool underneath
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.13) / fig_h,
             labels[i], ha = 'center', va = 'bottom', fontsize = 8.5,
             linespacing = 1.3)

    # 16. Compass and scale bar, once, on the opening panel
    if i == 0:
        arw = inres.Composs.Arrow()
        arw_ = mf.add_appearance(arw, loc = (0.09, 0.55), size = 0.05,
                                 text_prop_label = {'fontsize': 7})
        scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                         numbers = 'ends', decimals = 0,
                                         unit = 'km', pad = (0.02, 0.13),
                                         height = 0.05)
        halo = [pe.withStroke(linewidth = 1.4, foreground = 'white')]
        scl_ = mf.add_appearance(scl, loc = (0.10, 0.10), size = 0.229,
                                 text_prop_label = {'fontsize': 6.5,
                                                    'path_effects': halo},
                                 text_prop_unit = {'fontsize': 6.5,
                                                   'path_effects': halo})

# 17. One line of numbers: what each wrapper keeps, and what the plane misses
note = (f'The prefecture covers {area:,.0f} km²; measured on the ellipsoid instead of the '
        f'plane, the same outline gains {1e6 * (ellipsoid - area):,.0f} m². Its centroid sits '
        f'{offset:.1f} km from a point that is certain to lie inside.')
fig.text(0.5, 0.03, note, ha = 'center', fontsize = 8.5)

# 18. Save
fig.savefig('examples/figures/county_shape.png', bbox_inches = 'tight')
