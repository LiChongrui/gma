"""From polygons to a surface, and from a table to points, one printed answer per call.

`interpolation` takes a numeric field on a point layer and spreads it over a
grid; the heritage footprints are turned into points first, carrying the area
they measure. `xy_table_to_point` does the reverse of a table dump: it rebuilds
the geometry from two numeric columns.
"""

from gma import crs, gio

# 0. An Albers projection fitted to Luoyang: 112E, standard parallels 33N/35N
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. The fourteen counties, the prefecture they dissolve into, six heritage sites
county = gio.open_vector('examples/data/luoyang_counties.gpkg').to_crs(proj)
one = county.dissolve()
herit = gio.open_vector('examples/data/luoyang_heritage.gpkg').to_crs(proj)
stat = gio.open_vector('examples/data/luoyang_stations.gpkg')

# 2. Area per footprint, carried on the centroid of that footprint
sized = herit.calculate_geometry(area = 'Area', keep_fields = True)
pts = sized.centroid()
areas = [ft.fields['Area'] / 1e6 for ft in pts]
print(f'{"centroid":<24}: {len(pts)} points, area kept, '
      f'{min(areas):,.1f} to {max(areas):,.1f} km²')

# 3. One surface per method, over the prefecture, at 1 km
for method in ['idw', 'nearest', 'kriging']:
    surf = pts.interpolation('Area', bounds = one.bounds, resolution = 1000,
                            method = method)[0]
    stats = surf.statistics['Band1']
    height, width = surf.shape[1], surf.shape[2]
    print(f'{method:<24}: {height} x {width} cells, {stats["min"] / 1e6:,.1f} to '
          f'{stats["max"] / 1e6:,.1f} km², mean {stats["mean"] / 1e6:,.1f} km²')

# 4. The station table already holds the coordinates as numbers: build points again
back = stat.xy_table_to_point(x_field = '经度_度', y_field = '纬度_度')
gap = min(ft.fields['distance'] for ft in back.to_crs(proj).distance(stat.to_crs(proj)))
print(f'{"xy_table_to_point":<24}: {len(back)} points rebuilt from the two degree '
      f'columns, {gap:,.2f} m from the stored geometry')
