"""Vector audit: is this data ready to publish?

Before a layer leaves the workshop it has to pass a few checks: every geometry
valid, every layer of one type, no stray holes, the attribute table readable, and
the table and the geometry telling the same story. The audit runs those checks on
the four Luoyang layers and ends with a verdict rather than a picture.

All four layers come out valid, the geometry types are uniform after one call to
multi(), and the station table rebuilds its own points to within a centimetre.
"""

from gma import gio

# 0. The layers that make up the published dataset
layers = [('luoyang_counties', gio.open_vector('examples/data/luoyang_counties.gpkg')),
          ('luoyang_heritage',
           gio.open_vector('examples/data/luoyang_heritage.gpkg')),
          ('luoyang_stations',
           gio.open_vector('examples/data/luoyang_stations.gpkg')),
          ('luoyang_rivers', gio.open_vector('examples/data/luoyang_rivers.gpkg'))]

# 1. Rings per feature, counted from the WKT of each geometry: a polygon with one
#    ring is solid, every further ring at the same depth is a hole
def rings(wkt):

    depth, outer, inner = 0, 0, 0
    for ch in wkt[wkt.index('('):]:
        if ch == '(':
            depth += 1
            if depth == 2:
                outer += 1
            elif depth == 3:
                inner += 1
        elif ch == ')':
            depth -= 1

    if wkt.startswith('POLYGON'):
        return outer - 1

    return inner - outer


def holes(geom):

    text = geom.to_str()
    if geom.gtype != 'Polygon' and geom.gtype != 'MultiPolygon':
        return 0

    return rings(text)

# 2. The audit itself, one block per layer
report = []
for name, layer in layers:

    test = layer.geom_self_test()
    empty = sum(1 for ft in test if ft.fields['IsEmpty'])
    simple = sum(1 for ft in test if not ft.fields['IsSimple'])
    valid = sum(1 for ft in test if not ft.fields['IsValid'])
    reasons = {ft.fields['IsValidReason'] for ft in test
               if not ft.fields['IsValid']}

    fixed = layer.fix_geometry()
    again = sum(1 for ft in fixed.geom_self_test() if not ft.fields['IsValid'])

    kinds = {}
    for ft in layer:
        kind = str(ft.geom.gtype)
        kinds[kind] = kinds.get(kind, 0) + 1
    uniform = fixed.multi()

    table = layer.to_pandas()
    long_names = [str(f.name).strip('"') for f in layer.ftypes
                  if len(str(f.name).strip('"')) > 10]

    report.append({'name': name, 'features': len(layer), 'fields': len(layer.ftypes),
                   'kinds': kinds, 'empty': empty, 'simple': simple, 'valid': valid,
                   'reasons': reasons, 'after': again, 'uniform': uniform[0].geom.gtype,
                   'explode': len(uniform.explode()),
                   'holes': sum(holes(ft.geom) for ft in layer),
                   'rows': table.shape[0], 'columns': table.shape[1],
                   'long': long_names,
                   'bytes': len(layer.to_bytearray(keep_geom = True))})

# 3. Do the station coordinates in the table rebuild the station points?
stat = gio.open_vector('examples/data/luoyang_stations.gpkg')
rebuilt = stat.xy_table_to_point('经度_度', '纬度_度')
offset = rebuilt.distance(stat).calculate_statistics({'min': ['distance']},
                                                    case = 'self_fid')
drift = max(ft.fields['distance_min'] for ft in offset)

# 4. The audit trail: what was checked, what came back, and the verdict
print(f'{"layer":<18}{"features":>9}{"fields":>7}{"empty":>6}{"simple":>7}'
      f'{"valid":>6}{"after":>6}{"holes":>6}{"table":>9}{"kB":>7}')
for row in report:
    print(f'{row["name"]:<18}{row["features"]:>9}{row["fields"]:>7}{row["empty"]:>6}'
          f'{row["simple"]:>7}{row["valid"]:>6}{row["after"]:>6}{row["holes"]:>6}'
          f'{str(row["rows"]) + "x" + str(row["columns"]):>9}'
          f'{row["bytes"] / 1e3:>7.1f}')

print()
for row in report:
    kinds = ', '.join(f'{k} {v}' for k, v in row['kinds'].items())
    print(f'{row["name"]}: {kinds}; multi() gives {row["uniform"]}, '
          f'{row["explode"]} parts after explode()')
    if row['reasons']:
        print(f'  reasons: {sorted(row["reasons"])}')
    if row['long']:
        print(f'  field names over 10 characters: {", ".join(row["long"])}')

print()
print(f'station table rebuilt as points: worst offset {drift:.4f} m over '
      f'{len(rebuilt)} stations')

features = sum(row['features'] for row in report)
invalid = sum(row['valid'] for row in report)
after = sum(row['after'] for row in report)
holes_all = sum(row['holes'] for row in report)
print(f'verdict: {invalid} invalid geometries in {features} features, {after} after '
      f'fix_geometry(); {holes_all} interior ring(s) to explain before publishing, '
      f'and the tables rebuild their points to {drift:.2f} m')
