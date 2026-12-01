import sys
sys.path.insert(0, r'D:\github\gma\.vuepress')
from _crs_doc_common import rebuild, capture, save, crs, gio, plt

PAGE = 'ProjMethods'

# 各方法用于澳大利亚区域的参数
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

BASE = """from gma import crs

# All projection methods shipped with gma
methods = [n for n in dir(crs.ProjMethods) if not n.startswith('_')]

print(len(methods))
print(methods[:8])

# A projection method object holds its name and its parameters
method = crs.ProjMethods.Mercator(central_meridian=135)

print(method.name)
print(method.pars)"""

OLD_BLOCK = (r'```python\nfrom gma import crs\n\nmethod = crs\.ProjMethods\.Mercator[^`]*```\n\n'
             r'<p>crs\.ProjMethods\.Mercator\(\) -->[\s\S]*?</p>')

EXTRA = ('<p>Every method below is demonstrated with parameters chosen for Australia '
         '(central meridian 135&deg;E, standard parallels 18&deg;S / 36&deg;S), so that the '
         'returned parameters can be read as a real projection setup.</p>')

TYPICAL = ['AlbersConicEqualArea', 'Mercator', 'TransverseMercator',
           'Mollweide', 'Robinson', 'Sinusoidal']


def build_examples():
    out = {}
    for name, kw in ARGS.items():
        args = ', '.join(f'{k}={v}' for k, v in kw.items())
        out[name] = (
            'from gma import crs\n\n'
            f'method = crs.ProjMethods.{name}({args})\n\n'
            'print(method.name)\n'
            'print(method.pars)\n\n'
            '# The method can be used to build a projected coordinate system\n'
            f'pcs = crs.ProjectedCoordinateSystem(name=\'Aus_{name}\', proj_method=method)\n\n'
            'print(pcs.proj_method)')
    return out


def img_proj_methods():
    """同一份样例数据在 6 种典型投影方法下的形态对比。"""
    ly = gio.open_vector('Australia.shp')
    fig, axs = plt.subplots(2, 3, figsize=(13, 7.6), dpi=110)
    for ax, name in zip(axs.ravel(), TYPICAL):
        pcs = crs.ProjectedCoordinateSystem(
            name=name, proj_method=getattr(crs.ProjMethods, name)(**ARGS[name]))
        ly.to_crs(pcs).plot(ax=ax, facecolor='#f4a582', edgecolor='#b2182b', linewidth=0.5)
        ax.set_title(name, fontsize=9)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.tight_layout()
    save(fig, PAGE, 'methods')


if __name__ == '__main__':
    base_out = capture(BASE)
    print('--- base ---\n' + base_out + '\n')
    img_proj_methods()
    rebuild(PAGE, BASE, base_out, build_examples(), {}, {}, {},
            insert_at='method', extra_head=EXTRA, strip=[OLD_BLOCK],
            implicit_kind='Method',
            base_images=[('The sample data in six different projection methods',
                          'projmethods_methods.png')])
