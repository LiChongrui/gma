"""Publishing bundle: turn four source layers into one file a reader can open

A deliverable is not the working files. The two polygon layers have to become one
layer of a single geometry type, the heritage zones have to travel as a class flag
rather than as a second file, and the area has to survive every step. The case runs
the packing in the order a person would and measures the area after each one.

merge() stacks 20 polygons and 31 fields but counts the heritage area twice,
15,366.5 km² where the prefecture is 15,234.3 km²; union() rebuilds a planar
partition of 29 pieces; identity() splits 7 counties along the 3 km band, keeps
every square metre (15,234.2845 km², no loss) and carries the flag, which then
survives a round trip through the file.
"""

from gma import crs, gio

# 0. The source layers, in the local Albers frame the deliverable is published in
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
heritage = gio.open_vector('examples/data/luoyang_heritage.gpkg').to_crs(proj)
one = county.dissolve()
band = heritage.buffer(distance = 3000, dissolve = True).intersection(one)


def area(layer):

    value = sum(ft.fields['A'] for ft in layer.calculate_geometry(area = 'A'))
    total = value / 1e6

    return total


base = area(one)

# 1. Stacking the two polygon layers: one file, but the heritage area counts twice
stacked = county.merge(heritage)
print(f'merge(): {len(stacked)} features, {len(stacked.ftypes)} fields, '
      f'{area(stacked):,.3f} km² against {base:,.3f} km² for the prefecture')

# 2. One geometry type and two dimensions: what a map server insists on
uniform = stacked.to_gtype(gtype = 'MultiPolygon')
flat = uniform.to_dim(dim = 'XY')
print(f'to_gtype(): {len(stacked)} Polygon into {len(uniform)} {uniform.gtype}; '
      f'to_dim(): {len(flat)} {flat.gtype}, already two dimensional')

# 3. A partition instead of a stack: union() cuts the heritage out of the counties
partition = county.union(heritage)
print(f'union(): {len(partition)} polygons, {area(partition):,.3f} km², '
      f'{len(partition) - len(county)} more than the 14 counties because the zones '
      f'cut across borders and each other')

# 4. The class flag: identity() keeps the counties whole and splits only at the band
split = county.identity(band, o_prefix = '')
covered = sum(1 for ft in split if ft['L1_GID_1'] not in (None, ''))
print(f'identity(): {len(split)} pieces, {area(split):,.4f} km², the prefecture area '
      f'unchanged, {covered} of them inside the band')
print('  the band travels as its own attributes: a piece in the band keeps the '
      'province fields, a piece outside has them blank')

# 5. The flag has to survive the file: write, reopen as writable, fill the field
path = 'examples/output/publish_split.gpkg'
split.to_file(path, driver = 'GPKG')
release = gio.open_vector(path)
release.add_field(name = 'band', dtype = 'int', width = 1)
for row_num in range(len(release)):
    # a feature writes only through item assignment; ft.fields['band'] = 1 drops it
    ft = release.get_feature(row_num)
    ft['band'] = 1 if ft['L1_GID_1'] not in (None, '') else 0
    release.set_feature(ft)

flags = release.to_pandas()['band'].tolist()
print(f'add_field() then set_feature(): {len(flags)} features written, '
      f'{flags.count(1)} flagged inside the band and {flags.count(0)} outside')
print(f'verdict: {len(stacked)} source polygons pack into {len(split)} published '
      f'pieces of {release.gtype} with the prefecture area intact, and the band '
      f'field is ready for add_vector(field = "band")')
