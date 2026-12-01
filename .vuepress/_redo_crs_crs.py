import sys
sys.path.insert(0, r'D:\github\gma\.vuepress')
from _crs_doc_common import rebuild, capture, save, crs, gio, plt, os

PAGE = 'CoordinateReferenceSystem'

BASE = """from gma import crs, gio

# The CRS carried by the sample data
ly = gio.open_vector('Australia.shp')
crs_obj = ly.crs

print(crs_obj)
print(crs_obj.name, '|', crs_obj.type)"""

EXAMPLES = {
'copy': """from gma import crs, gio

ly = gio.open_vector('Australia.shp')
crs_obj = ly.crs

clone = crs_obj.copy()

print('clone :', clone)
print('name  :', clone.name)
print('same object?', clone is crs_obj)""",

'get_proj_parms': """from gma import crs

# A geographic CRS has no projection parameters
print(crs.CoordinateReferenceSystem('EPSG:4326').get_proj_parms())

# A projected CRS does
parms = crs.CoordinateReferenceSystem('EPSG:32654').get_proj_parms()

for key, value in parms.items():
    print(f'{key:32s} = {value["value"]} {value["unit"]}')""",

'plot': """import matplotlib.pyplot as plt
from gma import crs, gio

fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))

# The area of use of a global CRS ...
crs.CoordinateReferenceSystem('EPSG:4326').plot(ax=axs[0])

# ... and of a regional one, with the sample data on top
crs.CoordinateReferenceSystem('EPSG:32654').plot(ax=axs[1])
gio.open_vector('Australia.shp').plot(ax=axs[1], facecolor='none',
                                       edgecolor='#d7301f', linewidth=1.2)

print('axes:', type(axs[0]).__name__)""",

'to_str': """from gma import crs

c = crs.CoordinateReferenceSystem('EPSG:32654')

print('--- Proj4 ---')
print(c.to_str('Proj4'))
print('--- Wkt ---')
print(c.to_str('Wkt'))
print('--- MICoordSys ---')
print(c.to_str('MICoordSys'))""",

'to_list': """from gma import crs

c = crs.CoordinateReferenceSystem('EPSG:32654')

print('PCI :', c.to_list('PCI'))
print('USGS:', c.to_list('USGS'))""",

'to_dict': """import json
from gma import crs

d = crs.CoordinateReferenceSystem('EPSG:32654').to_dict()

print('schema:', d['$schema'])
print('type  :', d['type'])
print('name  :', d['name'])
print('keys  :', list(d.keys()))
print(json.dumps(d['base_crs']['datum'], indent=2))""",
}

PROPERTIES = {
'angular_units': """from gma import crs

value, unit = crs.CoordinateReferenceSystem('EPSG:4326').angular_units

print('value:', value)
print('unit :', unit)""",

'area_of_use': """from gma import crs

west, south, east, north = crs.CoordinateReferenceSystem('EPSG:32654').area_of_use

print('west :', west)
print('south:', south)
print('east :', east)
print('north:', north)""",

'area_of_interest': """from gma import crs

aoi = crs.CoordinateReferenceSystem('EPSG:32654').area_of_interest

print('type  :', type(aoi).__name__)
print('gtype :', aoi.gtype)
print('bounds:', aoi.bounds)""",

'axes_count': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').axes_count)
print(crs.CoordinateReferenceSystem('EPSG:32654').axes_count)""",

'central_longitude': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').central_longitude)
print(crs.CoordinateReferenceSystem('EPSG:32654').central_longitude)""",

'change_longitude': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').change_longitude)""",

'datum_name': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').datum_name)
print(crs.CoordinateReferenceSystem('EPSG:32654').datum_name)""",

'gcs': """from gma import crs

gcs = crs.CoordinateReferenceSystem('EPSG:32654').gcs

print('type:', type(gcs).__name__)
print('name:', gcs.name)""",

'inv_flattening': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').inv_flattening)""",

'linear_units': """from gma import crs

value, unit = crs.CoordinateReferenceSystem('EPSG:32654').linear_units

print('value:', value)
print('unit :', unit)""",

'name': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').name)
print(crs.CoordinateReferenceSystem('EPSG:32654').name)""",

'planet': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').planet)""",

'primem': """from gma import crs

value, name = crs.CoordinateReferenceSystem('EPSG:4326').primem

print('value:', value)
print('name :', name)""",

'proj_method': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').proj_method)
print(crs.CoordinateReferenceSystem('EPSG:32654').proj_method)""",

'radius': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').radius)""",

'semi_major': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').semi_major)""",

'semi_minor': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').semi_minor)""",

'spheroid_name': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').spheroid_name)""",

'type': """from gma import crs

print(crs.CoordinateReferenceSystem('EPSG:4326').type)
print(crs.CoordinateReferenceSystem('EPSG:32654').type)""",

'WKID': """from gma import crs

code, authority = crs.CoordinateReferenceSystem('EPSG:32654').WKID

print('code     :', code)
print('authority:', authority)""",
}

RETURNS = {
'copy': ('CoordinateReferenceSystem', 'A clone of the coordinate reference system.'),
'get_proj_parms': ('dict', 'The projection parameters. Empty for a geographic coordinate system.'),
'plot': ('matplotlib.~.AxesSubplot', 'The axes with the area of use drawn on a world map.'),
'to_str': ('str', 'The coordinate system exported in the requested format.'),
'to_list': ('list', 'The coordinate system exported as a list.'),
'to_dict': ('dict', 'The coordinate system exported as a ProjJSON dictionary.'),
}

IMAGES = {'plot': 'Area of use of a projected coordinate system'}


def img_plot():
    """左：全球 CRS 的 area of use；右：区域 CRS 的 area of use + 真实样例数据。"""
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2), dpi=110)
    crs.CoordinateReferenceSystem('EPSG:4326').plot(ax=axs[0])
    crs.CoordinateReferenceSystem('EPSG:32654').plot(ax=axs[1])
    gio.open_vector('Australia.shp').plot(ax=axs[1], facecolor='none',
                                           edgecolor='#d7301f', linewidth=1.2)
    axs[0].set_title('EPSG:4326 - WGS 84 (global)', fontsize=10)
    axs[1].set_title('EPSG:32654 - UTM zone 54N + sample data', fontsize=10)
    save(fig, PAGE, 'plot')


if __name__ == '__main__':
    import os
    base_out = capture(BASE)
    print('--- base ---\n' + base_out + '\n')
    img_plot()
    rebuild(PAGE, BASE, base_out, EXAMPLES, PROPERTIES, RETURNS, IMAGES)
