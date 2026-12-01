import sys
sys.path.insert(0, r'D:\github\gma\.vuepress')
from _crs_doc_common import rebuild, capture, save, crs, gio, plt, os


# ---------------------------------------------------------------- Ellipsoid
ELLIPSOID_BASE = """from gma import crs

ellipsoid = crs.Ellipsoid()

print(ellipsoid.ellipsoid_name)
print(ellipsoid.semi_major, ellipsoid.inv_flattening)"""

ELLIPSOID_PROPS = {
'ellipsoid_name': """from gma import crs

print(crs.Ellipsoid().ellipsoid_name)
print(crs.Ellipsoid('GRS80').ellipsoid_name)""",

'semi_major': """from gma import crs

print(crs.Ellipsoid().semi_major)
print(crs.Ellipsoid('GRS80', 6378137.0).semi_major)""",

'inv_flattening': """from gma import crs

print(crs.Ellipsoid().inv_flattening)
print(crs.Ellipsoid('Custom', 6378137.0, 298.257222101).inv_flattening)""",
}


# ------------------------------------------------------------------- Datum
DATUM_BASE = """from gma import crs

datum = crs.Datum()

print(datum.datum_name)
print(datum.ellipsoid_name)
print(datum.semi_major, datum.inv_flattening)"""

DATUM_PROPS = {
'datum_name': """from gma import crs

print(crs.Datum().datum_name)
print(crs.Datum('GDA94').datum_name)""",

'ellipsoid_name': """from gma import crs

print(crs.Datum().ellipsoid_name)
print(crs.Datum('GDA94', 'GRS_1980').ellipsoid_name)""",

'semi_major': """from gma import crs

print(crs.Datum().semi_major)
print(crs.Datum('GDA94', 'GRS_1980').semi_major)""",

'inv_flattening': """from gma import crs

print(crs.Datum().inv_flattening)
print(crs.Datum('GDA94', 'GRS_1980').inv_flattening)""",
}


# ------------------------------------------- GeographicCoordinateSystem
GCS_BASE = """from gma import crs

gcs = crs.GeographicCoordinateSystem()

print(gcs)
print(gcs.name, '|', gcs.type)
print(gcs.angular_units)
print(gcs.primem)"""

GCS_PROPS = {
'name': """from gma import crs

print(crs.GeographicCoordinateSystem().name)
print(crs.GeographicCoordinateSystem(name='GDA94').name)""",

'type': """from gma import crs

print(crs.GeographicCoordinateSystem().type)""",

'angular_units': """from gma import crs

value, unit = crs.GeographicCoordinateSystem().angular_units

print('value:', value)
print('unit :', unit)
print('arc second:', crs.AngleUnits.ARC_SECOND)""",

'primem': """from gma import crs

value, name = crs.GeographicCoordinateSystem().primem

print('value:', value)
print('name :', name)
print('Luoyang:', crs.Primems.Luoyang)""",

'datum_name': """from gma import crs

print(crs.GeographicCoordinateSystem().datum_name)
print(crs.GeographicCoordinateSystem(ellipsoid='GRS_1980').datum_name)""",

'spheroid_name': """from gma import crs

print(crs.GeographicCoordinateSystem().spheroid_name)
print(crs.GeographicCoordinateSystem(ellipsoid='GRS_1980').spheroid_name)""",

'central_longitude': """from gma import crs

print(crs.GeographicCoordinateSystem().central_longitude)
print(crs.GeographicCoordinateSystem(primem=crs.Primems.Luoyang).central_longitude)""",

'area_of_use': """from gma import crs

print(crs.GeographicCoordinateSystem().area_of_use)""",

'semi_major': """from gma import crs

print(crs.GeographicCoordinateSystem().semi_major)""",

'inv_flattening': """from gma import crs

print(crs.GeographicCoordinateSystem().inv_flattening)""",

'gcs': """from gma import crs

gcs = crs.GeographicCoordinateSystem().gcs

print('type:', type(gcs).__name__)
print('name:', gcs.name)""",
}

GCS_METHODS = {
'to_str': """from gma import crs

gcs = crs.GeographicCoordinateSystem(name='GDA94', ellipsoid='GRS_1980')

print(gcs.to_str('Wkt'))
print(gcs.to_str('Proj4'))""",

'to_dict': """from gma import crs

d = crs.GeographicCoordinateSystem(name='GDA94', ellipsoid='GRS_1980').to_dict()

print('type:', d['type'])
print('name:', d['name'])
print('datum:', d['datum']['name'])""",

'get_proj_parms': """from gma import crs

print(crs.GeographicCoordinateSystem().get_proj_parms())""",
}


# ------------------------------------------- ProjectedCoordinateSystem
PCS_BASE = """from gma import crs, gio

# A projected coordinate system defined with gma.crs
pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

print(pcs)
print(pcs.name, '|', pcs.type)
print(pcs.proj_method)
print(pcs.linear_units)

# The sample data can be transformed into it
ly = gio.open_vector('Australia.shp')
print(ly.to_crs(pcs).bounds)"""

PCS_PROPS = {
'name': """from gma import crs

print(crs.ProjectedCoordinateSystem().name)
print(crs.ProjectedCoordinateSystem(name='Aus_Albers').name)""",

'type': """from gma import crs

print(crs.ProjectedCoordinateSystem().type)""",

'proj_method': """from gma import crs

print(crs.ProjectedCoordinateSystem().proj_method)
print(crs.ProjectedCoordinateSystem(proj_method='Mercator').proj_method)""",

'linear_units': """from gma import crs

value, unit = crs.ProjectedCoordinateSystem().linear_units

print('value:', value)
print('unit :', unit)
print('foot :', crs.ProjectedCoordinateSystem(linear_unit=crs.LinearUnits.FOOT).linear_units)""",

'central_longitude': """from gma import crs

print(crs.ProjectedCoordinateSystem().central_longitude)
print(crs.ProjectedCoordinateSystem(proj_method=crs.ProjMethods.Mercator(central_meridian=135)).central_longitude)""",

'gcs': """from gma import crs

gcs = crs.ProjectedCoordinateSystem().gcs

print('type:', type(gcs).__name__)
print('name:', gcs.name)""",

'area_of_use': """from gma import crs

print(crs.ProjectedCoordinateSystem().area_of_use)
print(crs.CoordinateReferenceSystem('EPSG:32654').area_of_use)""",
}

PCS_METHODS = {
'get_proj_parms': """from gma import crs

pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

for key, value in pcs.get_proj_parms().items():
    print(f'{key:32s} = {value["value"]} {value["unit"]}')""",

'to_str': """import re
from gma import crs

pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

wkt = pcs.to_str('Wkt')

print(re.search(r'PROJECTION\\[[^\\]]*\\]', wkt).group(0))
print(pcs.to_str('Proj4'))""",

'copy': """from gma import crs

pcs = crs.ProjectedCoordinateSystem(name='Aus_Albers', proj_method='AlbersConicEqualArea')

clone = pcs.copy()

print('clone:', clone)
print('name :', clone.name)
print('same object?', clone is pcs)""",
}


def _prop(name, desc, typ):
    return (f'### {name}\n\n<p style="margin-left: 2em;">{desc} --> '
            f'<code style="text-indent: 0em;">{typ}</code></p>')


def _meth(name, sig, desc, extra=''):
    return (f'### {name}<span style="font-weight: normal;font-style: italic;'
            f'color:#8a90a8;font-size: 88%;">{sig}</span>\n\n<p>{desc}</p>' + extra)


OPT_CTYPE = ('\n<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>\n'
             '<p style="margin-left: 2em;"><b>ctype</b> = <code style="text-indent: 0em;">str</code>. '
             '<span style="color:#48566B;"> Default \'Wkt\'</span>. </p>\n'
             '<p style="margin-left: 4em;">Export format. Can be \'MICoordSys\', \'PrettyWkt\', '
             '\'Proj4\', \'Wkt\', \'XML\'.</p>')

DATUM_SECTIONS = {'Property': {
    'datum_name': _prop('datum_name', 'Datum name.', 'str'),
    'ellipsoid_name': _prop('ellipsoid_name', 'Name of the ellipsoid.', 'str'),
    'semi_major': _prop('semi_major', 'Semi-major axis.', 'float'),
    'inv_flattening': _prop('inv_flattening', 'Inverse flattening.', 'float'),
}}

GCS_SECTIONS = {
    'Method': {
        'to_str': _meth('to_str', '(ctype = "Wkt")', 'Export projection to string.', OPT_CTYPE),
        'to_dict': _meth('to_dict', '()', 'Export projection to dict(json).'),
        'get_proj_parms': _meth('get_proj_parms', '()', 'Get projection parameters.'),
    },
    'Property': {
        'name': _prop('name', 'Name of the coordinate system.', 'str'),
        'type': _prop('type', 'Space Reference Type.', 'str'),
        'angular_units': _prop('angular_units', 'Angular units.', 'tuple(float, str)'),
        'primem': _prop('primem', 'The prime meridian and name.', 'tuple(float, str)'),
        'datum_name': _prop('datum_name', 'Datum name.', 'str'),
        'spheroid_name': _prop('spheroid_name', 'Spheroid name.', 'str'),
        'central_longitude': _prop('central_longitude', 'Get the longitude of the central meridian.', 'float'),
        'area_of_use': _prop('area_of_use', 'Get the area where the coordinate system is used.',
                             'tuple(West, South, East, North in degree).'),
        'semi_major': _prop('semi_major', 'Semi-major axis.', 'float'),
        'inv_flattening': _prop('inv_flattening', 'Inverse flattening.', 'float'),
        'gcs': _prop('gcs', 'The geographic coordinate system.', 'CoordinateReferenceSystem'),
    },
}

PCS_SECTIONS = {
    'Method': {
        'get_proj_parms': _meth('get_proj_parms', '()', 'Get projection parameters.'),
        'to_str': _meth('to_str', '(ctype = "Wkt")', 'Export projection to string.', OPT_CTYPE),
        'copy': _meth('copy', '()', 'Clone crs. --> <code style="text-indent: 0em;">CoordinateReferenceSystem</code>'),
    },
    'Property': {
        'name': _prop('name', 'Name of the coordinate system.', 'str'),
        'type': _prop('type', 'Space Reference Type.', 'str'),
        'proj_method': _prop('proj_method', 'The project method name.', 'str'),
        'linear_units': _prop('linear_units', 'Linear units and name.', 'tuple(float, str).'),
        'central_longitude': _prop('central_longitude', 'Get the longitude of the central meridian.', 'float'),
        'gcs': _prop('gcs', 'The geographic coordinate system.', 'CoordinateReferenceSystem'),
        'area_of_use': _prop('area_of_use', 'Get the area where the coordinate system is used.',
                             'tuple(West, South, East, North in degree).'),
    },
}


def img_pcs():
    """同一份样例数据在三种投影下的形态对比。"""
    ly = gio.open_vector('Australia.shp')
    albers = crs.ProjectedCoordinateSystem(name='Aus_Albers',
                                           proj_method='AlbersConicEqualArea')
    panels = [
        ('EPSG:4326 - geographic (degrees)', ly),
        ('Albers Conic Equal Area', ly.to_crs(albers)),
        ('EPSG:3857 - Pseudo-Mercator', ly.to_crs('EPSG:3857')),
    ]
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.4), dpi=110)
    for ax, (title, layer) in zip(axs, panels):
        layer.plot(ax=ax, facecolor='#f4a582', edgecolor='#b2182b', linewidth=0.6)
        ax.set_title(title, fontsize=9)
        if ax is not axs[0]:
            ax.set_xticks([])
            ax.set_yticks([])
    fig.tight_layout()
    save(fig, 'ProjectedCoordinateSystem', 'proj_method')


if __name__ == '__main__':
    for page, base, methods, props, insert, secs in (
        ('Ellipsoid', ELLIPSOID_BASE, {}, ELLIPSOID_PROPS, 'property', {}),
        ('Datum', DATUM_BASE, {}, DATUM_PROPS, 'end', DATUM_SECTIONS),
        ('GeographicCoordinateSystem', GCS_BASE, GCS_METHODS, GCS_PROPS, 'before_inherit', GCS_SECTIONS),
        ('ProjectedCoordinateSystem', PCS_BASE, PCS_METHODS, PCS_PROPS, 'before_inherit', PCS_SECTIONS),
    ):
        base_out = capture(base)
        print(f'--- {page} base ---\n{base_out}\n')
        rebuild(page, base, base_out, methods, props, {}, {}, insert_at=insert, sections=secs)
    img_pcs()
