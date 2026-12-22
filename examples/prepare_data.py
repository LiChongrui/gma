"""Collect the small working copies used by the examples.

Every entry keeps the original path it came from, so a reader can point the
same script at their own data by changing one line.

Run: python examples/prepare_data.py
Out: examples/data/
"""

import os

import numpy as np

from gma import gio, crs, etools

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
os.makedirs(DATA, exist_ok=True)

# Source files, all from the author's own projects
SOURCE = {
    'dem': r'D:\ZXX_New\0.2DEM\全国哥白尼DEM_China.tif',
    'boundary': r'D:\BaiduNetdiskDownload\ne\第9章\洛阳市界.shp',
    'counties': r'D:\BaiduNetdiskDownload\2024\县级\T2024年初县级.shp',
    'stations': r'D:\BaiduNetdiskDownload\0.气象站分布\VTD_PT_METStation_China.shp',
    'heritage': r'D:\BaiduNetdiskDownload\8.古代洛阳\5大都城遗址.shp',
    'rivers': r'D:\ZXX_New\0.3其他要素\5级水系.shp',
    'lst': r'D:\BaiduNetdiskDownload\MOD11A2_LST',
    'red_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_b1.tif',
    'nir_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_b2.tif',
    'green_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_b4.tif',
    'swir_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_b6.tif',
    'qa_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_StateQA.tif',
    'red_clean': r'D:\BaiduNetdiskDownload\ne\第6章\1.去云\MYD09A1_2022_8D_b1.tif',
    'nir_clean': r'D:\BaiduNetdiskDownload\ne\第6章\1.去云\MYD09A1_2022_8D_b2.tif',
}

# The MODIS window covers the whole prefecture, 111.0-113.1E, 33.5-35.15N
MODIS_BOUNDS = (111.0, 33.5, 113.1, 35.15)
MODIS_BANDS = [20, 21, 22]        # late June to mid July 2022


def city_boundary():
    """Luoyang prefecture boundary, WGS 84, one polygon."""
    dst = os.path.join(DATA, 'luoyang.gpkg')
    layer = gio.open_vector(SOURCE['boundary'])
    layer.to_file(dst, driver='GPKG', layer_name='luoyang')
    return dst


def county_layer():
    """The counties that make up the prefecture, WGS 84."""
    dst = os.path.join(DATA, 'luoyang_counties.gpkg')
    layer = gio.open_vector(SOURCE['counties'])
    layer = layer.select(where="地级 = '洛阳市'")
    layer.to_file(dst, driver='GPKG', layer_name='counties')
    return dst


def station_layer():
    """The national weather stations that fall inside the prefecture."""
    dst = os.path.join(DATA, 'luoyang_stations.gpkg')
    boundary = gio.open_vector(SOURCE['boundary'])
    layer = gio.open_vector(SOURCE['stations'])
    layer = layer.select_overlay(boundary, method='Within')
    layer.to_file(dst, driver='GPKG', layer_name='stations')
    return dst


def heritage_layer():
    """The five capital-city sites kept for the poster example."""
    dst = os.path.join(DATA, 'luoyang_heritage.gpkg')
    layer = gio.open_vector(SOURCE['heritage'])
    layer.to_file(dst, driver='GPKG', layer_name='heritage')
    return dst


def river_layer():
    """Rivers of the national five-level network inside the prefecture."""
    dst = os.path.join(DATA, 'luoyang_rivers.gpkg')
    boundary = gio.open_vector(SOURCE['boundary'])
    layer = gio.open_vector(SOURCE['rivers'])
    layer = layer.select_overlay(boundary, method='Intersects')
    layer.to_file(dst, driver='GPKG', layer_name='rivers')
    return dst


def clip_dem():
    """Cut the national Copernicus DEM down to the prefecture window.

    The output is stored in the Albers frame the terrain example draws in, so
    that the example can hand the raster straight to the map frame. Two slices
    are taken for that: a generous one from the source grid, then a crop back to
    the prefecture window once it is in Albers, because the rotation between the
    two grids leaves empty corners on the reprojected edge.
    """
    boundary = gio.open_vector(SOURCE['boundary'])
    albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center=112,
                                                      standard_parallel_1=33,
                                                      standard_parallel_2=35)
    proj = crs.ProjectedCoordinateSystem(proj_method=albers)

    # 1. Slice a generous window out of the source grid, 500 pixels of slack
    raster = gio.open_raster(SOURCE['dem'])
    gt = raster.geo_transform
    xs0, ys0, xs1, ys1 = boundary.to_crs(raster.crs).bounds
    margin = abs(gt[1]) * 500
    col_off = int((xs0 - margin - gt[0]) / gt[1])
    row_off = int((gt[3] - (ys1 + margin)) / abs(gt[5]))
    cols = int((xs1 + margin - (gt[0] + col_off * gt[1])) / gt[1])
    rows = int((gt[3] + row_off * gt[5] - (ys0 - margin)) / abs(gt[5]))

    block = raster.to_numpy(row_off=row_off, column_off=col_off,
                            row_size=rows, column_size=cols)
    geo_transform = (gt[0] + col_off * gt[1], gt[1], 0.0,
                     gt[3] + row_off * gt[5], 0.0, gt[5])
    window = gio.Dataset(data=np.asarray(block, dtype='float32'),
                         crs=raster.crs, geo_transform=geo_transform,
                         nodata=raster.nodata)

    # 2. Bring it into the Albers frame the examples draw in
    window = window.to_crs(proj)
    gt = window.geo_transform

    # 3. Crop back to the prefecture window, 3 km of slack on each side
    ax0, ay0, ax1, ay1 = boundary.to_crs(proj).bounds
    margin = 3000
    col_off = int((ax0 - margin - gt[0]) / gt[1])
    row_off = int((gt[3] - (ay1 + margin)) / abs(gt[5]))
    cols = int((ax1 + margin - (gt[0] + col_off * gt[1])) / gt[1])
    rows = int((gt[3] + row_off * gt[5] - (ay0 - margin)) / abs(gt[5]))

    block = window.to_numpy(row_off=row_off, column_off=col_off,
                            row_size=rows, column_size=cols)
    geo_transform = (gt[0] + col_off * gt[1], gt[1], 0.0,
                     gt[3] + row_off * gt[5], 0.0, gt[5])
    dst = os.path.join(DATA, 'luoyang_dem.tif')
    gio.Dataset(data=np.asarray(block, dtype='float32'), crs=window.crs,
                geo_transform=geo_transform,
                nodata=raster.nodata).to_file(dst, nodata=raster.nodata)
    return dst


def slope_layer():
    """Slope in degrees, cut from the prepared DEM."""
    dst = os.path.join(DATA, 'luoyang_slope.tif')
    etools.slope(os.path.join(DATA, 'luoyang_dem.tif'), dst,
                 use_degree=True, compute_edges=True)
    return dst


def lst_stack():
    """Daytime land surface temperature, one band per monthly composite.

    The national MOD11A2 files are opened one at a time and only the prefecture
    window is read, then the digital numbers are turned into degrees Celsius and
    stacked in time order.
    """
    lon0, lat0, lon1, lat1 = gio.open_vector(SOURCE['boundary']).bounds
    names = sorted(fn for fn in os.listdir(SOURCE['lst'])
                   if fn.lower().endswith('.tif'))
    blocks = []
    stamps = []
    for name in names:
        raster = gio.open_raster(os.path.join(SOURCE['lst'], name))
        gt = raster.geo_transform
        # The 2025 batch comes on a coarser grid, keep the 1 km series only
        if abs(gt[1] - 0.008983) > 1e-6:
            continue
        part = name.split('_')
        stamps.append(f'{part[3]}-{part[4][:2]}')
        col_off = int((lon0 - gt[0]) / gt[1]) - 1
        row_off = int((lat1 - gt[3]) / gt[5]) - 1
        cols = int((lon1 - lon0) / gt[1]) + 3
        rows = int((lat1 - lat0) / abs(gt[5])) + 3

        block = raster.to_numpy(row_off=row_off, column_off=col_off,
                                row_size=rows, column_size=cols)
        block = np.asarray(block, dtype='float32')[0] * 0.02 - 273.15
        block[block < -100] = -9999.0
        blocks.append(block)
        if len(blocks) == 1:
            # The window origin and the cell size come from the first band
            crs = raster.crs
            geo_transform = (gt[0] + col_off * gt[1], gt[1], 0.0,
                             gt[3] + row_off * gt[5], 0.0, gt[5])

    dst = os.path.join(DATA, 'luoyang_lst.tif')
    gio.Dataset(data=np.stack(blocks), crs=crs,
                geo_transform=geo_transform,
                nodata=-9999.0).to_file(dst, nodata=-9999.0)

    # Band order is the month order, one stamp per band
    with open(os.path.join(DATA, 'luoyang_lst.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(stamps) + '\n')
    return dst


def modis_window():
    """One summer window over Luoyang.

    Raw and cloud-removed reflectance keep the same grid, so the example can
    compare them pixel by pixel.
    """
    lon0, lat0, lon1, lat1 = MODIS_BOUNDS
    out = {}
    keys = ('red_raw', 'nir_raw', 'green_raw', 'swir_raw', 'qa_raw',
            'red_clean', 'nir_clean')
    for key in keys:
        raster = gio.open_raster(SOURCE[key])
        gt = raster.geo_transform
        col_off = int((lon0 - gt[0]) / gt[1])
        row_off = int((lat1 - gt[3]) / gt[5])
        cols = int((lon1 - lon0) / gt[1])
        rows = int((lat1 - lat0) / abs(gt[5]))

        block = raster.to_numpy(row_off=row_off, column_off=col_off,
                                row_size=rows, column_size=cols,
                                sel_bands=MODIS_BANDS)
        block = np.asarray(block, dtype='float32')

        geo_transform = (gt[0] + col_off * gt[1], gt[1], 0.0,
                         gt[3] + row_off * gt[5], 0.0, gt[5])
        window = gio.Dataset(data=block, crs=raster.crs,
                             geo_transform=geo_transform, nodata=None)

        dst = os.path.join(DATA, f'modis_{key}.tif')
        window.to_file(dst)
        out[key] = dst

    return out


if __name__ == '__main__':
    print('boundary ->', city_boundary())
    print('counties ->', county_layer())
    print('stations ->', station_layer())
    print('heritage ->', heritage_layer())
    print('rivers   ->', river_layer())
    print('dem      ->', clip_dem())
    print('slope    ->', slope_layer())
    print('lst      ->', lst_stack())
    for key, path in modis_window().items():
        print(f'{key:10s}->', path)
