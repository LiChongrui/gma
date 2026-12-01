import sys, os, tempfile, shutil
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import crs, gio
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = r'D:\github\gma\.vuepress\_imgwork'

# plot doc 全文
print('=== plot doc ===')
print(crs.CoordinateReferenceSystem.plot.__doc__)
print()

# area_of_interest 类型
c = crs.CoordinateReferenceSystem('EPSG:32654')
aoi = c.area_of_interest
print('area_of_interest:', type(aoi).__name__, '| gtype:', aoi.gtype, '| bounds:', aoi.bounds)
print('area_of_use:', c.area_of_use)
print()

# 用真实矢量数据做 area_of_use 对比图
w = tempfile.mkdtemp()
for f in os.listdir(r'D:\BaiduNetdiskDownload\ne\第3章'):
    shutil.copy(os.path.join(r'D:\BaiduNetdiskDownload\ne\第3章', f), w)
os.chdir(w)
ly = gio.open_vector('Australia.shp')
print('layer.crs:', ly.crs, '| wkt head:', ly.crs.to_str()[:90])
print()

# 试画两个 CRS 的 area of use 叠加
fig, ax = plt.subplots(figsize=(7, 4), dpi=110)
c1 = crs.CoordinateReferenceSystem('EPSG:4326')
c2 = crs.CoordinateReferenceSystem('EPSG:32654')
c1.plot(ax=ax)
c2.plot(ax=ax)
fig.savefig(os.path.join(OUT, 'crs_aou_overlay.png'), dpi=110); plt.close('all')
print('saved crs_aou_overlay.png')

# kwargs 试参
for kw in ({'fc': 'red'}, {'facecolor': 'red'}, {'alpha': 0.5}, {'ec': 'red'}):
    try:
        fig, ax = plt.subplots(figsize=(4, 3), dpi=90)
        crs.CoordinateReferenceSystem('EPSG:32654').plot(ax=ax, **kw)
        fig.savefig(os.path.join(OUT, 'crs_kw_test.png'), dpi=90); plt.close('all')
        print('kwargs OK:', kw)
    except Exception as e:
        print('kwargs FAIL:', kw, type(e).__name__, str(e)[:100])
