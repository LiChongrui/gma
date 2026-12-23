"""Table and feature editing tools of `gio.Layer`, one printed answer per call.

Fields are added, summarised, sorted and dropped; features are copied, split,
merged and filtered; geometries are cast, stringified and packed into bytes.
The vector side of the library, printed so the numbers can be checked without a
figure.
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
sized = county.calculate_geometry(area = 'Area', keep_fields = True)

# 2. A new field joins the table, empty but typed
sized.add_field('Density', 'Real', width = 12, precision = 3)
fields = sized.ftypes
print(f'{"add_field":<20}: {len(sized[0].fields)} fields, newest is '
      f'{fields[len(sized[0].fields) - 1]}')

# 3. Summary statistics in one call, one row back
row = sized.calculate_statistics({'min': ['Area'], 'max': ['Area'], 'avg': ['Area']})
stats = row[0].fields
print(f'{"calculate_statistics":<20}: {stats["Area_min"] / 1e6:,.1f} to '
      f'{stats["Area_max"] / 1e6:,.1f} km², mean {stats["Area_avg"] / 1e6:,.1f} km²')

# 4. Sorting puts the smallest county first and the largest last
ranked = sized.order_by('Area')
print(f'{"order_by":<20}: {ranked[0].fields["Area"] / 1e6:,.1f} km² first, '
      f'{ranked[len(ranked) - 1].fields["Area"] / 1e6:,.1f} km² last')

# 5. Dropping a field and dropping features both edit the layer in place
thin = sized.copy()
thin.drop(fields = ['Area', 'Density'])
print(f'{"drop, fields":<20}: {len(thin[0].fields)} fields, {len(thin)} features')
short = sized.copy()
short.drop(rows = [0, 1])
print(f'{"drop, rows":<20}: {len(short)} of the 14 features left')

# 6. Two halves of the prefecture, merged back into one layer
east = county.copy()
east.drop(rows = list(range(7)))
west = county.copy()
west.drop(rows = list(range(7, 14)))
both = east.merge(west)
print(f'{"merge":<20}: {len(east)} + {len(west)} become {len(both)} features, '
      f'{both.gtype}')

# 7. A copy stands on its own: editing it leaves the source untouched
loose = county.copy()
loose.drop(rows = list(range(9)))
print(f'{"copy":<20}: {len(loose)} features in the copy, {len(county)} in the source')

# 8. Feature level: an empty layer, two declared fields, one station added
layer = gio.Layer(gtype = 'Point')
layer.add_field('站名', 'String', width = 16)
layer.add_feature(stat.get_feature(0))
layer.set_feature(stat.get_feature(3), fid = layer[0].fid)
print(f'{"add_feature":<20}: {len(layer)} point, fid {layer[0].fid}, '
      f'rewritten by set_feature')

# 9. Casting the geometry, then reading it as text and as bytes
print(f'{"to_dim":<20}: {county.gtype} becomes {county.to_dim("XYZ").gtype}')
print(f'{"to_gtype":<20}: {county.gtype} becomes {county.to_gtype("MultiPolygon").gtype}')
wkt = county.geom_to_str(wkt = True)
print(f'{"geom_to_str":<20}: {len(wkt[0].fields["WKT"])} characters of '
      f'{wkt[0].fields["WKT"][:7]} per county')
print(f'{"to_bytearray":<20}: {len(county.to_bytearray(keep_geom = False))} bytes, '
      f'the table without geometry')

# 10. A spatial filter keeps only the counties under the heritage band
band = herit.buffer(3000, dissolve = True).get_feature(0).geom
near = county.copy()
near.set_spatial_filter(band)
print(f'{"set_spatial_filter":<20}: {len(near)} of the 14 counties meet the '
      f'{band.gtype} band')
