import sys, os, tempfile, shutil
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import crs
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = r'D:\github\gma\.vuepress\_imgwork'

# 1. plot: area of use
c = crs.CoordinateReferenceSystem('EPSG:3857')
fig, ax = plt.subplots(figsize=(6, 3.6), dpi=110)
r = c.plot(ax=ax)
print('plot ->', type(r).__name__)
fig.savefig(os.path.join(OUT, 'crs_plot_3857.png'), dpi=110); plt.close('all')

c2 = crs.CoordinateReferenceSystem('EPSG:4326')
fig, ax = plt.subplots(figsize=(6, 3.6), dpi=110)
c2.plot(ax=ax)
fig.savefig(os.path.join(OUT, 'crs_plot_4326.png'), dpi=110); plt.close('all')
print('saved plot images')

# 2. to_str formats
print('=== to_str formats ===')
for ct in ('Wkt', 'PrettyWkt', 'Proj4', 'XML', 'MICoordSys'):
    try:
        s = c.to_str(ct)
        print(f'--- {ct} ({len(s)} chars): {s[:150]}')
    except Exception as e:
        print(f'--- {ct} FAIL {type(e).__name__}: {str(e)[:100]}')

# 3. 34 methods pars
print()
print('=== 34 ProjMethods pars ===')
for name in [n for n in dir(crs.ProjMethods) if not n.startswith('_')]:
    o = getattr(crs.ProjMethods, name)()
    print(f'{name:30s} {o.pars}')

# 4. 参数越界
print()
print('=== 参数越界 ===')
try:
    crs.ProjMethods.Mercator(central_meridian=200)
except Exception as e:
    print('central_meridian=200 ->', type(e).__name__, str(e)[:150])
try:
    crs.ProjMethods.AzimuthalEquidistant(latitude_of_center=100)
except Exception as e:
    print('latitude_of_center=100 ->', type(e).__name__, str(e)[:150])
