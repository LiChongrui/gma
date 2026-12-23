"""Housekeeping tools of `gio.Layer`, one printed answer per call.

A geometry that survives a chain of edits has to be checked, repaired,
restructured and described before anyone trusts it. This script walks the
fourteen county polygons and the dissolved prefecture through those chores and
prints what each call returns, so the whole check can be read without a figure.
"""

from gma import crs, gio

# 0. An Albers projection fitted to Luoyang: 112E, standard parallels 33N/35N
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. The fourteen counties, and the one prefecture they dissolve into
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
county = county.to_crs(proj)
one = county.dissolve()

# 2. Is the geometry sound? One row per feature, one flag per question
checked = county.geom_self_test()
valid = sum(ft.fields['IsValid'] for ft in checked)
print(f'{"geom_self_test":<20}: {len(checked)} counties, {valid} flagged valid')

# 3. Repair and clean pass clean data through, feature for feature
fixed = county.fix_geometry()
print(f'{"fix_geometry":<20}: {len(county)} features in, {len(fixed)} out, '
      f'still valid')

# 4. Structure: fourteen polygons to one multipolygon and back again
parts = county.multi()
print(f'{"multi":<20}: {parts.gtype}, {len(parts)} features')
print(f'{"explode":<20}: {parts.explode().gtype}, {len(parts.explode())} features')
print(f'{"collect":<20}: {parts.explode().collect().gtype}, '
      f'{len(parts.explode().collect())} feature')

# 5. How long, and how narrow: the two numbers a shape is judged by
edges = one.boundary()
around = edges.calculate_geometry(length = True)[0].fields['Length'] / 1e3
narrow = one.min_width().calculate_geometry(length = True)[0].fields['Length'] / 1e3
print(f'{"boundary":<20}: {edges.gtype}, {around:,.1f} km around')
print(f'{"min_width":<20}: {narrow:,.1f} km at the narrowest cut')

# 6. Rings: the outline of a polygon, and the holes inside it
print(f'{"exterior_ring":<20}: {one.exterior_ring().gtype}, '
      f'{len(one.exterior_ring())} ring')
print(f'{"interior_ring":<20}: {len(one.interior_ring())} holes in the prefecture')

# 7. Sample the outline every 20 km, for labels or for a legend anchor
pegs = edges.line_equidistant_points(20000)
count = pegs.calculate_geometry(num_geometries = True)[0].fields['NumGeometries']
print(f'{"line_equidistant":<20}: {count} points every 20 km along the outline')

# 8. The box that holds everything, in projected metres
print(f'{"bounds":<20}: {[round(v) for v in one.bounds]}')

# 9. The same layer as a table, geometry dropped when it is not wanted
table = county.to_pandas()
print(f'{"to_pandas":<20}: {type(table).__name__}, {table.shape[0]} rows, '
      f'{table.shape[1]} columns')
