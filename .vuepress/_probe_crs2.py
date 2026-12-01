import sys, os, tempfile, shutil
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import crs, gio

w = tempfile.mkdtemp()
for f in os.listdir(r'D:\BaiduNetdiskDownload\ne\第3章'):
    shutil.copy(os.path.join(r'D:\BaiduNetdiskDownload\ne\第3章', f), w)
os.chdir(w)

ly = gio.open_vector('Australia.shp')
raw_crs = ly.crs
print('layer.crs type:', type(raw_crs).__name__, '| repr:', repr(raw_crs)[:120])
print('layer.crs.to_str() head:', str(raw_crs.to_str())[:200])
print()

c = crs.CoordinateReferenceSystem('WGS84')
print('=== 属性取值 ===')
for p in ['WKID','angular_units','area_of_interest','area_of_use','axes_count','central_longitude',
          'change_longitude','datum_name','gcs','inv_flattening','linear_units','name','planet',
          'primem','proj_method','radius','semi_major','semi_minor','spheroid_name','type']:
    try:
        v = getattr(c, p)
        print(f'{p:20s} = {repr(v)[:110]}')
    except Exception as e:
        print(f'{p:20s} FAIL {type(e).__name__}: {str(e)[:90]}')
print()
print('=== 方法输出 ===')
print('get_proj_parms:', repr(c.get_proj_parms())[:400])
print('to_list():', repr(c.to_list())[:300])
print('to_list(USGS):', repr(c.to_list('USGS'))[:200])
print('to_dict():', repr(c.to_dict())[:300])
cp = c.copy()
print('copy ->', type(cp).__name__, '| same?', cp is c, '| name:', cp.name)
