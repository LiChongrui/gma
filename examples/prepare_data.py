"""Collect the small working copies used by the examples.

Every entry keeps the original path it came from, so a reader can point the
same script at their own data by changing one line.

Run: python examples/prepare_data.py
Out: examples/data/
"""

import gma
import os

import numpy as np
import geopandas as gpd
from pyproj import Transformer

from gma import gio

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
os.makedirs(DATA, exist_ok=True)

# Source files, all from the author's own projects
SOURCE = {
    'dem': r'D:\BaiduNetdiskDownload\ALOS-12.5米分县\河南省.tif',
    'boundary': r'D:\BaiduNetdiskDownload\ne\第9章\洛阳市界.shp',
    'red_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_b1.tif',
    'nir_raw': r'D:\BaiduNetdiskDownload\ne\第6章\0.原始数据\MYD09A1_2022_8D_b2.tif',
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
    frame = gpd.read_file(SOURCE['boundary'])
    frame = frame[['市', 'geometry']].rename(columns={'市': 'name'})
    frame.to_file(dst, layer='luoyang', driver='GPKG')
    return dst


def clip_dem():
    """Cut the Henan 12.5 m DEM down to the prefecture window."""
    bounds = gpd.read_file(SOURCE['boundary']).total_bounds
    transformer = Transformer.from_crs('EPSG:4326', 'EPSG:32650',
                                       always_xy=True)
    xs, ys = transformer.transform([bounds[0], bounds[2]], [bounds[1], bounds[3]])

    raster = gio.open_raster(SOURCE['dem'])
    gt = raster.geo_transform
    margin = 2000
    col_off = int((min(xs) - margin - gt[0]) / gt[1])
    row_off = int((gt[3] - max(ys) - margin) / abs(gt[5]))
    cols = int((max(xs) + margin - (gt[0] + col_off * gt[1])) / gt[1])
    rows = int((gt[3] + row_off * gt[5] - (min(ys) - margin)) / abs(gt[5]))

    block = raster.to_numpy(row_off=row_off, column_off=col_off,
                            row_size=rows, column_size=cols)
    geo_transform = (gt[0] + col_off * gt[1], gt[1], 0.0,
                     gt[3] + row_off * gt[5], 0.0, gt[5])
    window = gio.Dataset(data=np.asarray(block, dtype='float32'),
                         crs=raster.crs, geo_transform=geo_transform,
                         nodata=raster.nodata)

    # Luoyang sits in UTM zone 49N, so hand the window over in that frame
    dst = os.path.join(DATA, 'luoyang_dem.tif')
    window.to_crs('EPSG:32649').to_file(dst)
    return dst


def modis_window():
    """One summer window over Luoyang.

    Raw and cloud-removed reflectance keep the same grid, so the example can
    compare them pixel by pixel.
    """
    lon0, lat0, lon1, lat1 = MODIS_BOUNDS
    out = {}
    for key in ('red_raw', 'nir_raw', 'qa_raw', 'red_clean', 'nir_clean'):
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
    print('dem      ->', clip_dem())
    for key, path in modis_window().items():
        print(f'{key:10s}->', path)
