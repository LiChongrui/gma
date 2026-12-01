import sys, os, tempfile, shutil
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import crs, gio
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

w = tempfile.mkdtemp()
for f in os.listdir(r'D:\BaiduNetdiskDownload\ne\第3章'):
    shutil.copy(os.path.join(r'D:\BaiduNetdiskDownload\ne\第3章', f), w)
os.chdir(w)

ly = gio.open_vector('Australia.shp')

# 各方法用于澳大利亚的参数
ARGS = {
 'Aitoff': dict(central_meridian=135),
 'AlbersConicEqualArea': dict(longitude_of_center=135, latitude_of_center=-25,
                              standard_parallel_1=-18, standard_parallel_2=-36),
 'AzimuthalEquidistant': dict(longitude_of_center=135, latitude_of_center=-25),
 'Bonne': dict(central_meridian=135, standard_parallel_1=-25),
 'CassiniSoldner': dict(central_meridian=135, latitude_of_origin=-25),
 'CompactMiller': dict(central_meridian=135),
 'CylindricalEqualArea': dict(central_meridian=135, standard_parallel_1=-25),
 'EckertI': dict(central_meridian=135),
 'EckertII': dict(central_meridian=135),
 'EckertIII': dict(central_meridian=135),
 'EckertIV': dict(central_meridian=135),
 'EckertV': dict(central_meridian=135),
 'EckertVI': dict(central_meridian=135),
 'EquidistantConic': dict(longitude_of_center=135, latitude_of_center=-25,
                          standard_parallel_1=-18, standard_parallel_2=-36),
 'Equirectangular': dict(central_meridian=135, standard_parallel_1=0),
 'GallStereographic': dict(central_meridian=135),
 'GoodeHomolosine': dict(central_meridian=135),
 'LambertAzimuthalEqualArea': dict(longitude_of_center=135, latitude_of_center=-25),
 'LambertConformalConic2SP': dict(central_meridian=135, latitude_of_origin=-25,
                                  standard_parallel_1=-18, standard_parallel_2=-36),
 'Loximuthal': dict(central_meridian=135, latitude_of_origin=-25),
 'Mercator': dict(central_meridian=135),
 'Mercator2SP': dict(central_meridian=135, standard_parallel_1=-25),
 'Mollweide': dict(longitude_of_center=135),
 'NaturalEarth': dict(central_meridian=135),
 'NaturalEarthII': dict(central_meridian=135),
 'Polyconic': dict(central_meridian=135, latitude_of_origin=-25),
 'Robinson': dict(longitude_of_center=135),
 'Sinusoidal': dict(longitude_of_center=135),
 'Times': dict(central_meridian=135),
 'TransverseMercator': dict(central_meridian=135, latitude_of_origin=0, scale_factor=0.9996),
 'VanDerGrinten': dict(central_meridian=135),
 'WinkelI': dict(central_meridian=135, standard_parallel_1=-25),
 'WinkelII': dict(central_meridian=135, standard_parallel_1=-25),
 'WinkelTripel': dict(central_meridian=135, standard_parallel_1=-25),
}

print('=== 34 methods pars ===')
for name, kw in ARGS.items():
    try:
        m = getattr(crs.ProjMethods, name)(**kw)
        print(f'{name:30s} OK  {m.pars}')
    except Exception as e:
        print(f'{name:30s} FAIL {type(e).__name__}: {str(e)[:90]}')

print()
print('=== to_crs 可用性（6 个典型） ===')
TYPICAL = ['AlbersConicEqualArea', 'Mercator', 'TransverseMercator', 'Mollweide', 'Robinson', 'Sinusoidal']
for name in TYPICAL:
    try:
        kw = ARGS[name]
        pcs = crs.ProjectedCoordinateSystem(name=name, proj_method=getattr(crs.ProjMethods, name)(**kw))
        r = ly.to_crs(pcs)
        print(f'{name:28s} OK  bounds={tuple(round(v) for v in r.bounds)}')
    except Exception as e:
        print(f'{name:28s} FAIL {type(e).__name__}: {str(e)[:110]}')
