"""Hiking routes around Xiangshan: hillshade, route lines and elevation profile.

Data: ALOS 12.5 m DEM and eight hiking routes digitised in ArcGIS. Both come
from the author's own project; prepare_data.py keeps the original paths.

Run: python examples/hiking_route.py
Out: examples/figures/hiking_route.png
     examples/output/hiking_routes.csv
"""

import os
import _style
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
import geopandas as gpd
from pyproj import Transformer
from shapely.geometry import LineString

from gma import gio, etools
from gma.carto import inres
from gma.carto.plot import MapFrame

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
FIG = os.path.join(HERE, 'figures')
OUT = os.path.join(HERE, 'output')
for path in (FIG, OUT):
    os.makedirs(path, exist_ok=True)

MAIN = 'X1香八拉经典线'
UTM50N = 'EPSG:32650'

# Step 1 - terrain derivatives straight from the DEM file
dem_path = os.path.join(DATA, 'xiangshan_dem.tif')
hill_path = os.path.join(OUT, 'xiangshan_hillshade.tif')
slope_path = os.path.join(OUT, 'xiangshan_slope.tif')
etools.hillshade(dem_path, hill_path, azimuth=315.0, altitude=45.0, z_factor=2.0)
etools.slope(dem_path, slope_path, use_degree=True)

# Step 2 - routes into the grid of the DEM, then one window around them all
dem = gio.open_raster(dem_path)
routes = gio.open_vector(os.path.join(DATA, 'hiking_routes.gpkg'), 'routes').to_crs(UTM50N)
main = gio.open_vector(os.path.join(DATA, 'hiking_routes.gpkg'), 'main').to_crs(UTM50N)

frames = gpd.read_file(os.path.join(DATA, 'hiking_routes.gpkg'), layer='routes')
xmin, ymin, xmax, ymax = frames.to_crs(UTM50N).total_bounds
pad = 1500
gt = dem.geo_transform
res = gt[1]
col_off = int((xmin - pad - gt[0]) // res)
row_off = int((gt[3] - (ymax + pad)) // res)
cols = int((xmax - xmin + 2 * pad) // res)
rows = int((ymax - ymin + 2 * pad) // res)

def read_window(raster):
    """Cut the same window out of a raster file and keep it as a Dataset."""
    block = np.asarray(raster.to_numpy(row_off=row_off, column_off=col_off,
                                       row_size=rows, column_size=cols))
    block = block.astype('float32')
    if raster.nodata is not None:
        block[block == raster.nodata] = np.nan
    geo = (gt[0] + col_off * res, res, 0.0, gt[3] - row_off * res, 0.0, -res)
    return gio.Dataset(data=block, crs=raster.crs, geo_transform=geo)

def fill_gaps(raster):
    """Nearest-neighbour fill, so the edge of the DEM does not show as a hole."""
    from scipy import ndimage
    block = np.asarray(raster.to_numpy())[0]
    holes = ~np.isfinite(block)
    if holes.any():
        index = ndimage.distance_transform_edt(holes, return_distances=False,
                                               return_indices=True)
        block = block[tuple(index)]
        raster = gio.Dataset(data=block[None], crs=raster.crs,
                             geo_transform=raster.geo_transform)
    return raster

hill = fill_gaps(read_window(gio.open_raster(hill_path)))
slope = fill_gaps(read_window(gio.open_raster(slope_path)))
relief = read_window(dem)

# Step 3 - some tracks arrive split into hundreds of short pieces; keep only
# the ones that are continuous enough to walk along
def as_line(geometry, tolerance=200.0):
    """Return the track as one line, or None if its pieces do not join up."""
    parts = ([np.asarray(part.coords) for part in geometry.geoms]
             if hasattr(geometry, 'geoms') else [np.asarray(geometry.coords)])
    parts = [part for part in parts if len(part) >= 2]
    path = np.vstack(parts)
    gaps = np.linalg.norm(np.diff(path, axis=0), axis=1)
    if gaps.max() > tolerance:
        return None
    return LineString(path)

def sample(line, spacing=60.0):
    """Points every `spacing` metres along a line, with their elevation."""
    distance = np.arange(0.0, line.length, spacing)
    points = np.array([[line.interpolate(d).x, line.interpolate(d).y]
                       for d in distance], dtype='float64')
    z = np.asarray(relief.extract_values(points), dtype='float64').ravel()
    good = np.isfinite(z)
    z = np.interp(distance, distance[good], z[good])
    return distance, z

# Step 4 - every route measured on the DEM. Ascent is summed inside each
# piece of track, so leftover gaps between pieces do not add fake climbing.
def pieces(geometry):
    return ([np.asarray(part.coords) for part in geometry.geoms]
            if hasattr(geometry, 'geoms') else [np.asarray(geometry.coords)])

def climb(geometry, spacing=25.0):
    gain, top = 0.0, -np.inf
    for coords in pieces(geometry):
        coords = coords[np.isfinite(coords).all(axis=1)]
        if len(coords) < 2:
            continue
        line = LineString(coords)
        distance = np.arange(0.0, line.length, spacing)
        points = np.array([[line.interpolate(d).x, line.interpolate(d).y]
                           for d in distance])
        z = np.asarray(relief.extract_values(points), dtype='float64').ravel()
        z = z[np.isfinite(z)]
        if z.size < 2:
            continue
        dz = np.diff(z)
        gain += np.nansum(dz[dz > 0])
        top = max(top, np.nanmax(z))
    return gain, top

records = []
for row in frames.to_crs(UTM50N).itertuples():
    gain, top = climb(row.geometry)
    records.append(dict(route=row.route,
                        length_km=round(row.geometry.length / 1000, 1),
                        ascent_m=int(gain), highest_m=int(top)))

table = gpd.pd.DataFrame(records).sort_values('length_km')
table.to_csv(os.path.join(OUT, 'hiking_routes.csv'), index=False, encoding='utf-8-sig')
print(table.to_string(index=False, na_rep='-'))

main_geom = gpd.read_file(os.path.join(DATA, 'hiking_routes.gpkg'),
                          layer='main').to_crs(UTM50N).geometry.iloc[0]
main_line = as_line(main_geom)
distance, z = sample(main_line, spacing=40.0)

# Step 5 - the frame follows the valid part of the window, in lon/lat
valid = np.isfinite(np.asarray(relief.to_numpy())[0])
rows_ok = np.where(valid.any(axis=1))[0]
cols_ok = np.where(valid.any(axis=0))[0]
left = gt[0] + (col_off + cols_ok[0]) * res
right = gt[0] + (col_off + cols_ok[-1] + 1) * res
top = gt[3] - (row_off + rows_ok[0]) * res
bottom = gt[3] - (row_off + rows_ok[-1] + 1) * res

to_lonlat = Transformer.from_crs(UTM50N, 'EPSG:4326', always_xy=True)
lon0, lat0 = to_lonlat.transform(left, bottom)
lon1, lat1 = to_lonlat.transform(right, top)

fig = plt.figure(figsize=(13.2, 6.8), facecolor='white')
ax_map = fig.add_axes([0.03, 0.04, 0.60, 0.70])
ax_prof = fig.add_axes([0.695, 0.10, 0.29, 0.62])

compass = inres.Composs.Arrow(size=10)
bar = inres.ScaleBar.Alternating(length=0.20, divisions=2, decimals=0, unit='km', size=8)

mf = MapFrame(ax=ax_map, crs=dem.crs, bounds=(lon0, lat0, lon1, lat1))
mf.add_raster(hill, cmap='Greys_r')
mf.add_raster(slope, cmap='YlOrBr', alpha=0.42)
mf.add_vector(routes, edgecolors='#8B7D6B', linewidths=1.2)
mf.add_vector(main, edgecolors='#B03A2E', linewidths=2.4)
mf.add_appearance(compass, loc=(0.885, 0.74), size=0.062)
mf.add_appearance(bar, loc=(0.05, 0.07))

# keep the frame box matching the data box, so the map fills its axes
x0, y0, x1, y1 = mf.bounds
ratio = (x1 - x0) / (y1 - y0)
fig_width, fig_height = 13.2, 6.8
map_width = 0.60
map_height = map_width * fig_width / ratio / fig_height
ax_map.set_position([0.03, 0.05, map_width, map_height])

start = main_line.coords[0]
end = main_line.coords[-1]
mf.ax.plot([start[0]], [start[1]], marker='o', ms=9, mfc='#1B7F3B', mec='white', mew=1.5, zorder=6)
mf.ax.plot([end[0]], [end[1]], marker='s', ms=8, mfc='#1F4E79', mec='white', mew=1.5, zorder=6)

handles = [Line2D([], [], color='#B03A2E', linewidth=2.4, label='X2 ridge line'),
           Line2D([], [], color='#8B7D6B', linewidth=1.2, label='other tracks'),
           Line2D([], [], marker='o', linestyle='none', mfc='#1B7F3B', mec='white',
                  label='start'),
           Line2D([], [], marker='s', linestyle='none', mfc='#1F4E79', mec='white',
                  label='end')]
mf.ax.legend(handles=handles, loc='lower right', fontsize=8, frameon=True,
             framealpha=0.92, edgecolor='#DCE2EA', borderpad=0.6)

title_y = 0.05 + map_height + 0.075
fig.text(0.03, title_y, 'Xiangshan hiking routes', fontsize=18, fontweight='bold',
         ha='left', va='bottom')
fig.text(0.03, title_y - 0.045, 'ALOS 12.5 m relief, UTM zone 50N   ·   '
         'eight digitised tracks, one profiled', fontsize=10, color='#5F6B7A',
         ha='left', va='bottom')

# Step 6 - elevation profile of the main route
ax_prof.fill_between(distance / 1000, z, z.min() - 30, color='#EBCBA6', linewidth=0)
ax_prof.plot(distance / 1000, z, color='#A0522D', linewidth=1.7)
ax_prof.set_xlim(0, distance[-1] / 1000)
ax_prof.set_ylim(z.min() - 30, z.max() + 40)
ax_prof.set_xlabel('Distance (km)', fontsize=10)
ax_prof.set_ylabel('Elevation (m)', fontsize=10)
ax_prof.set_title('X2 ridge line', fontsize=12, loc='left', color='#2F3742')
ax_prof.grid(axis='y', color='#DCE2EA', linewidth=0.8, linestyle=(0, (4, 3)))
ax_prof.tick_params(labelsize=9)
for side in ('top', 'right'):
    ax_prof.spines[side].set_visible(False)

peak = int(np.nanargmax(z))
ax_prof.annotate(f'{z[peak]:.0f} m', xy=(distance[peak] / 1000, z[peak]),
                 xytext=(5, 5), textcoords='offset points', fontsize=9, color='#7B3F1D')

dz = np.diff(z)
stats_text = (f'{main_line.length / 1000:.1f} km   ascent {np.nansum(dz[dz > 0]):.0f} m\n'
              f'start {z[0]:.0f} m   peak {z[peak]:.0f} m   end {z[-1]:.0f} m')
ax_prof.text(0.03, 0.04, stats_text, transform=ax_prof.transAxes, fontsize=9,
             color='#3C4450', va='bottom', ha='left',
             bbox=dict(boxstyle='round,pad=0.4', fc='white', ec='#DCE2EA'))

fig.savefig(os.path.join(FIG, 'hiking_route.png'), dpi=150, bbox_inches='tight',
            pad_inches=0.08)
print('saved', os.path.join(FIG, 'hiking_route.png'))



