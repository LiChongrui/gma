import sys
sys.path.insert(0, r'D:\github\gma\.vuepress')
from _crs_doc_common import rebuild, capture, crs

OLD_BLOCK = (r'```python\nfrom gma import crs\ncrs\.[A-Za-z_]+\.[A-Za-z_0-9]+\n```\n\n'
             r'<p>crs\.[\s\S]*?</p>')

PAGES = {
'AngleUnits': """from gma import crs

print(crs.AngleUnits.DEGREE)
print(crs.AngleUnits.ARC_SECOND)
print(crs.AngleUnits.GRAD)

# The angular unit carried by a geographic coordinate system
gcs = crs.GeographicCoordinateSystem()
value, unit = gcs.angular_units

print('angular unit:', value, unit)""",

'LinearUnits': """from gma import crs

print(crs.LinearUnits.METRE)
print(crs.LinearUnits.FOOT)
print(crs.LinearUnits.KILOMETRE)

# The linear unit carried by a projected coordinate system
pcs = crs.ProjectedCoordinateSystem()
value, unit = pcs.linear_units

print('linear unit:', value, unit)""",

'Primems': """from gma import crs

print(crs.Primems.Greenwich)
print(crs.Primems.Luoyang)
print(crs.Primems.Paris)

# A geographic coordinate system on a different prime meridian
gcs = crs.GeographicCoordinateSystem(primem=crs.Primems.Luoyang)

print('prime meridian:', gcs.primem)
print('central longitude:', gcs.central_longitude)""",

'Ellips': """from gma import crs

print(crs.Ellips.WGS_84)
print(crs.Ellips.GRS_1980)
print(crs.Ellips.CGCS2000)

# A geographic coordinate system on a different ellipsoid
gcs = crs.GeographicCoordinateSystem(ellipsoid='GRS_1980')

print('datum   :', gcs.datum_name)
print('spheroid:', gcs.spheroid_name)""",
}

EXTRA = {
'AngleUnits': '<p>Angular units are conversion factors relative to the radian. '
              'They are what a geographic coordinate system uses to measure its coordinates.</p>',
'LinearUnits': '<p>Linear units are conversion factors relative to the metre. '
               'They are what a projected coordinate system uses to measure its coordinates.</p>',
'Primems': '<p>Prime meridians are given in degrees of longitude. '
            'They decide where longitude zero is.</p>',
'Ellips': '<p>The default ellipsoids are built from the PROJ database. '
           'An ellipsoid is described by its semi-major axis and its inverse flattening.</p>',
}

if __name__ == '__main__':
    for page, base in PAGES.items():
        base_out = capture(base)
        print(f'--- {page} ---\n{base_out}\n')
        rebuild(page, base, base_out, {}, {}, {}, {},
                insert_at='before_constants', extra_head=EXTRA[page], strip=[OLD_BLOCK])
