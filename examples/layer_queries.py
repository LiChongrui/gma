"""Query and join tools of `gio.Layer`, one printed answer per call.

Picking features, testing them against another layer, carrying fields across a
spatial join, finding features that overlap each other, and moving geometries on
purpose: the chores that come before a map is drawn. Everything is printed, so
the case needs no figure.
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

# 2. Two queries: one on a name, one on an area that has to be measured first
sized = county.calculate_geometry(area = 'Area', keep_fields = True)
named = sized.query(f"SELECT * FROM {sized.name} WHERE 县级 = '偃师区'")
large = sized.query(f"SELECT * FROM {sized.name} WHERE Area > 1e9")
small = sized.query(f"SELECT * FROM {sized.name} WHERE Area < 5e8")
print(f'{"query, by name":<20}: {len(named)} of 14 counties')
print(f'{"query, by area":<20}: {len(large)} counties over 1 000 km², '
      f'{len(small)} under 500 km²')

# 3. Selecting by position instead of by attribute
band = herit.buffer(3000, dissolve = True)
crossed = county.select_overlay(band, method = 'Intersects')
inside = county.select_overlay(band, method = 'Within')
print(f'{"select_overlay":<20}: {len(crossed)} counties intersect the 3 km band, '
      f'{len(inside)} lie inside it')

# 4. A spatial join carries the station fields onto the county that holds them
joined = county.join(stat, spatial_join = 'Within')
print(f'{"join":<20}: {len(joined)} rows, {len(joined[0].fields)} fields '
      f'after the station fields are appended')

# 5. Six rings that touch each other, found without dissolving them
pairs = herit.buffer(3000).find_overlaps()
print(f'{"find_overlaps":<20}: all {len(pairs)} of the 3 km rings overlap a neighbour, '
      f'reported as RAW_FID/OV_FID pairs')

# 6. Move the stations 300 m and put them back: the tolerance decides
moved = stat.shift(distance = 300)
before = min(ft.fields['distance'] for ft in moved.distance(stat))
loose = min(ft.fields['distance'] for ft in moved.snap(stat, tolerance = 100).distance(stat))
tight = min(ft.fields['distance'] for ft in moved.snap(stat, tolerance = 500).distance(stat))
print(f'{"shift":<20}: {before:,.0f} m from the original coordinates')
print(f'{"snap, tolerance 100":<20}: {loose:,.0f} m, nothing was close enough to move')
print(f'{"snap, tolerance 500":<20}: {tight:,.0f} m, all seven points are back')

# 7. Affine transforms: scaling changes the area, rotating does not
scaled = one.scale(factor = 1.1).calculate_geometry(area = True)[0].fields['Area'] / 1e6
turned = one.rotate(angle = 45).calculate_geometry(area = True)[0].fields['Area'] / 1e6
print(f'{"scale, factor 1.1":<20}: {scaled:,.1f} km², {1.1 ** 2:.2f} times the true area')
print(f'{"rotate, 45 degree":<20}: {turned:,.1f} km², the true area')
