import sys
sys.path.insert(0, r'D:\github\gma\.vuepress\_gma341')
from gma import crs
import inspect

print('=== CoordinateReferenceSystem ===')
crs_cls = crs.CoordinateReferenceSystem
print('sig:', inspect.signature(crs_cls))
print('doc:', (inspect.getdoc(crs_cls) or '')[:400].replace('\n', ' '))
for m in ('copy', 'get_proj_parms', 'plot', 'to_str', 'to_list', 'to_dict'):
    a = getattr(crs_cls, m, None)
    if a is None:
        print(m, 'MISSING'); continue
    try:
        print(f'--- {m}{inspect.signature(a)}')
    except Exception as e:
        print(f'--- {m} sig err {e}')
    print('   ', (inspect.getdoc(a) or '')[:280].replace('\n', ' '))

print()
print('=== 属性列表 ===')
props = [n for n in dir(crs_cls) if not n.startswith('_')]
print(props)

print()
print('=== GeographicCoordinateSystem ===')
print('sig:', inspect.signature(crs.GeographicCoordinateSystem))
print('=== ProjectedCoordinateSystem ===')
print('sig:', inspect.signature(crs.ProjectedCoordinateSystem))
print('=== Datum ===')
print('sig:', inspect.signature(crs.Datum))
print('=== Ellipsoid ===')
print('sig:', inspect.signature(crs.Ellipsoid))

print()
print('=== ProjMethods 成员 ===')
pm = crs.ProjMethods
methods = [n for n in dir(pm) if not n.startswith('_')]
print(len(methods), methods)
