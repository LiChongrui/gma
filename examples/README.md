# Example scripts

Every card of the site gallery (`docs/Example/`) is produced by one script here.

- `python examples/<name>.py` — redraw one figure into `examples/figures/`.
- `python examples/prepare_data.py` — cut the working copies in `examples/data/`
  out of the author project folder, so the cases stay small in the repository.
- `python examples/build_pages.py` — write the case pages, the gallery index and
  the card images into `docs/Example/` and `.vuepress/public/example/`.

The case scripts import nothing but `gma`, `matplotlib` and `numpy`: reprojection,
windowing and layout all go through the library itself, so the file on the page is
the file that draws the figure. Keep them runnable one by one, no shared state.

| Script | Page |
| --- | --- |
| `raster_frame.py` | `docs/Example/raster_frame.md` |
| `luoyang_terrain.py` | `docs/Example/luoyang_terrain.md` |
| `county_relief.py` | `docs/Example/county_relief.md` |
| `terrain_profile.py` | `docs/Example/terrain_profile.md` |
| `luoyang_ndvi.py` | `docs/Example/luoyang_ndvi.md` |
| `luoyang_projections.py` | `docs/Example/luoyang_projections.md` |
| `distance_cost.py` | `docs/Example/distance_cost.md` |
| `surface_interpolation.py` | `docs/Example/surface_interpolation.md` |
| `zonal_statistics.py` | `docs/Example/zonal_statistics.md` |
| `astronomical_radiation.py` | `docs/Example/astronomical_radiation.md` |
| `trend_diagnosis.py` | `docs/Example/trend_diagnosis.md` |
| `smooth_series.py` | `docs/Example/smooth_series.md` |
| `station_quality.py` | `docs/Example/station_quality.md` |
| `sui_tang_layout.py` | `docs/Example/sui_tang_layout.md` |
| `rivers_over_relief.py` | `docs/Example/rivers_over_relief.md` |
