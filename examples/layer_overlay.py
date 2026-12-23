"""Overlay and triangulation tools of `gio.Layer`, one printed answer per call.

Union and identity answer two different questions about the same pair of layers:
what the two cover together, and what the first keeps of itself. Delaunay turns
a handful of stations into a mesh, and sanitize passes clean shapes through.
"""

from gma import crs, gio

# 0. An Albers projection fitted to Luoyang: 112E, standard parallels 33N/35N
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. The fourteen counties, the seven stations and the six heritage sites
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
county = county.to_crs(proj)
stat = gio.open_vector('examples/data/luoyang_stations.gpkg').to_crs(proj)
herit = gio.open_vector('examples/data/luoyang_heritage.gpkg').to_crs(proj)
one = county.dissolve()


# 2. Area of a layer, summed over its features, in square kilometres
def area_of(layer):
    sized = layer.calculate_geometry(area = True)
    total = sum(ft.fields['Area'] for ft in sized) / 1e6
    return total


# 3. A 15 km ring round every heritage site, wide enough to spill outside
ring = herit.buffer(15000, dissolve = True)
inside = ring.intersection(one)
print(f'{"band, 15 km":<24}: {area_of(ring):,.1f} km², of which '
      f'{area_of(inside):,.1f} km² lies inside the prefecture')

# 4. Union keeps everything the two layers cover, including the spill
together = one.union(ring)
print(f'{"union":<24}: {len(together)} features, {area_of(together):,.1f} km², '
      f'{area_of(together) - area_of(one):,.1f} km² added outside')

# 5. Identity keeps the prefecture and cuts away what leaves it
cut = one.identity(ring)
print(f'{"identity":<24}: {len(cut)} features, {area_of(cut):,.1f} km², '
      f'the prefecture untouched')

# 6. Shared paths: where the two outlines run on top of each other
shared = one.shared_paths(ring)
print(f'{"shared_paths":<24}: {len(shared)} shared line, {shared.gtype}, '
      f'no attributes carried')

# 7. A mesh over the stations, and how much of the ground it covers
mesh = stat.delaunay_triangulation()
print(f'{"delaunay_triangulation":<24}: {len(mesh)} triangles from 7 stations, '
      f'{area_of(mesh):,.1f} km², {area_of(mesh) / area_of(one) * 100:,.1f}% of the prefecture')

# 8. Sanitize passes the clean counties through unchanged
clean = county.sanitize()
print(f'{"sanitize":<24}: {len(clean)} clean features, '
      f'{clean.gtype}, {len(clean[0].fields)} fields kept')
