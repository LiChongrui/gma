"""Build the Example section of the site from one table.

Every case is one row: the module, the submodule it demonstrates, the script
that draws it. Each row gets a full page and a card image, so the gallery and
the pages never drift apart from the scripts. Two cases open files and print
what they found instead of drawing, and carry their terminal output in place of
a figure.

Run: python examples/build_pages.py
Out: docs/Example/README.md
     docs/Example/<slug>.md
     .vuepress/public/example/<slug>.png
"""

import os

import PIL.Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, 'docs', 'Example')
PUBLIC = os.path.join(ROOT, '.vuepress', 'public', 'example')
FIGURES = os.path.join(HERE, 'figures')

TODAY = '2026-12-23'
CARD_W = 1200

# module id, heading, submodules of that module
MODULES = [
    ('gio', 'gio · reading and checking data', []),
    ('etools', 'etools · terrain and raster maths', []),
    ('rsvi', 'rsvi · spectral indices', []),
    ('crs', 'crs · coordinate systems', []),
    ('smc', 'smc · statistics and interpolation',
     [('extraction', 'extraction · values out of a grid'),
      ('interp', 'interp · gauges to a surface'),
      ('query', 'query · area, distance, reference frames')]),
    ('climet', 'climet · climate indices',
     [('astronomy', 'astronomy'), ('diagnosis', 'diagnosis'),
      ('et0', 'et0 · reference evapotranspiration'),
      ('index', 'index · drought indices')]),
    ('math', 'math · numeric maths',
     [('smooth', 'smooth'), ('stretch', 'stretch'), ('correction', 'correction'),
      ('kernel', 'kernel'), ('prepro', 'prepro'), ('evaluation', 'evaluation')]),
    ('driver', 'driver · drivers', []),
    ('carto', 'carto · maps and layout',
     [('plot', 'plot · map frames'),
      ('inres', 'inres · built-in layers'),
      ('appearance', 'appearance · compass and scale bar')]),
]

# module, submodule ('' when the module is flat), slug, title, blurb, data, script
CASES = [
    ('gio', '', 'open_any', 'One call for any file',
     'The same call opens the vector file, the raster and the table, and the '
     'driver it reports back says which one was read. Then the raster leaves as '
     'xarray and returns with its corners still in place to 1e-12 m. Printed, '
     'not drawn.',
     'Luoyang prefecture outline, MYD09A1 2022 8-day reflectance stack, MERRA-2 '
     'monthly temperature.',
     'open_any.py'),

    ('gio', '', 'raster_frame', 'A raster in a frame',
     'Open one band of a reflectance stack and draw it: border, graticule with '
     'ticks and labels, a legend outside the frame, a compass and a scale bar of '
     'the same weight. The shortest script of the set, and the shape the others '
     'copy.',
     'MYD09A1 2022 8-day reflectance stack over Luoyang, band 1.',
     'raster_frame.py'),

    ('etools', '', 'file_surgery', 'Two layers rebuilt',
     'The reflectance stack warped onto the local Albers grid at 250 m cells, '
     'the fourteen counties appended under the prefecture outline, and both '
     'results measured on the spot: 15 features out of 1 + 14, square cells to '
     'the last digit. Nothing is written to disk.',
     'MYD09A1 2022 8-day reflectance stack, Luoyang prefecture and county '
     'outlines.',
     'file_surgery.py'),
    ('etools', '', 'luoyang_terrain', 'Luoyang relief',
     'The prefecture DEM tinted by elevation in a projection built for Luoyang, '
     'with the boundary on top, a five-step graticule, and the compass, scale bar '
     'and ramp set at one visual weight.',
     'Copernicus 30 m DEM, Luoyang prefecture outline.',
     'luoyang_terrain.py'),
    ('etools', '', 'terrain_derivatives', 'Terrain toolbox',
     'Slope, aspect, hillshade, roughness and the topographic position index out '
     'of one DEM, each written to the GDAL memory workspace and drawn in the same '
     'frame: what five calls of `etools` make of the same elevation grid.',
     'Copernicus 30 m DEM, Luoyang prefecture outline.',
     'terrain_derivatives.py'),
    ('etools', '', 'county_relief', 'Relief by county',
     'Zonal statistics pull mean elevation and mean slope out of the DEM for all '
     'fourteen counties, then a ranked bar chart puts the mountain county and the '
     'city side by side.',
     'Copernicus 30 m DEM, county boundaries of Henan.',
     'county_relief.py'),
    ('etools', '', 'terrain_profile', 'A relief profile',
     'One row of the DEM turned into a west-east profile under the map it was cut '
     'from, so the transect line and the curve stay on the same sheet.',
     'Copernicus 30 m DEM of the prefecture.',
     'terrain_profile.py'),

    ('rsvi', '', 'luoyang_ndvi', 'Cloud screening on NDVI',
     'NDVI from the red and near-infrared bands, the StateQA cloud mask, and the '
     'same composite once the screened pixels are replaced: three panels that share '
     'one scale.',
     'MYD09A1 2022 8-day composite over Luoyang, StateQA layer.',
     'luoyang_ndvi.py'),
    ('rsvi', '', 'spectral_suite', 'Four spectral indices',
     'NDVI, SAVI, EVI2 and NDWI from the same three bands: one call each, one row '
     'of panels, one shared colour scheme for the three vegetation indices.',
     'MYD09A1 2022 8-day composite over Luoyang, three bands.',
     'spectral_suite.py'),
    ('rsvi', '', 'spectral_extra', 'GI, BRI and CIGreen',
     'Three band ratios that need no short wave infrared: greenness, the brightness '
     'ratio and the chlorophyll index, each one keyword away from the next on the '
     'same three bands.',
     'MYD09A1 2022 8-day composite over Luoyang, three bands.',
     'spectral_extra.py'),


    ('crs', '', 'luoyang_projections', 'Three projections',
     'The same boundary in a geographic, a Web Mercator and a Tissot-corrected '
     'Albers frame: what the choice does to area and shape, measured rather than '
     'asserted.',
     'Luoyang prefecture outline.',
     'luoyang_projections.py'),
    ('crs', '', 'distance_cost', 'Distance in a wrong frame',
     'The same station pairs measured in degrees, in Web Mercator and on the '
     'ellipsoid, with the Mercator error drawn against latitude: roughly a fifth '
     'too long, and worse the further north.',
     'Station list of the Henan meteorological network.',
     'distance_cost.py'),

    ('smc', 'extraction', 'zonal_statistics', 'Zonal statistics',
     'Per-county mean land surface temperature joined back to the polygons and '
     'drawn as a five-class map, so the urban core and the cool western county read '
     'at a glance.',
     'MODIS MYD11A2 monthly LST composite, county boundaries of Henan.',
     'zonal_statistics.py'),
    ('smc', 'interp', 'surface_interpolation', 'Gauges to a surface',
     'July land surface temperature sampled at seven stations, interpolated with '
     'IDW, then compared band by band with the satellite field: the error is '
     'reported, not hidden.',
     'MODIS MYD11A2 monthly LST composite, station list of Luoyang.',
     'surface_interpolation.py'),
    ('smc', 'interp', 'interp_scored', 'Seven interpolators scored',
     'Two hundred elevations lifted out of the DEM and put back by ANUSPLIN, IDW, '
     'kriging, RBF, natural neighbour, nearest and a global trend, then scored '
     'against the grid they came from.',
     'Copernicus 30 m DEM, Luoyang prefecture outline.',
     'interp_scored.py'),

    ('smc', 'query', 'spatial_query', 'Area and distance',
     'The ellipsoidal area of every county, the distance matrix of the seven '
     'stations, and the same stations carried into the local Albers frame in '
     'metres: three questions that never need a raster.',
     'County polygons and station list of Luoyang.',
     'spatial_query.py'),

    ('climet', 'astronomy', 'astronomical_radiation', 'Astronomical radiation',
     'Extraterrestrial radiation and day length for a whole year at three '
     'latitudes through the prefecture, the curve every radiation model starts '
     'from.',
     'Coordinates only: latitude and day of year.',
     'astronomical_radiation.py'),
    ('climet', 'diagnosis', 'trend_diagnosis', 'Trend diagnosis',
     'A monthly anomaly series through Mann-Kendall and Sen slope: the slope with '
     'its confidence band on one panel, the sequential UF and UB statistics on the '
     'other.',
     'MYD11A2 monthly LST composite, 53 dates from 2000 to 2020.',
     'trend_diagnosis.py'),

    ('climet', 'et0', 'climet_et0', 'ET0, two ways',
     'Thornthwaite on the monthly mean temperature against Hargreaves on the '
     'daily extremes: the seasonal cycle of the demand and the annual total '
     'of thirty years, so the gap between a temperature-only and a daily '
     'formula is visible.',
     'MERRA-2 monthly temperature 1981-2022, daily extremes 1993-2022.',
     'climet_et0.py'),
    ('climet', 'index', 'climet_index', 'SPI and SPEI',
     'Forty-two years of monthly rain through SPI at three and twelve months, '
     'then SPEI, which subtracts the Thornthwaite demand first: the short '
     'memory of soil moisture on one panel, the long memory of the reservoir '
     'on the other.',
     'MERRA-2 monthly precipitation and temperature, 1981-2022.',
     'climet_index.py'),
    ('climet', 'index', 'palmer_drought', 'Palmer indices and SPEI',
     'One Palmer water balance gives PDSI, PHDI and the monthly anomaly that drives '
     'them; twelve-month SPEI standardises the same rain against the same demand, '
     'and the two read at 0.71 on the same forty-two years.',
     'MERRA-2 monthly precipitation and temperature, 1981-2022.',
     'palmer_drought.py'),


    ('math', 'smooth', 'smooth_series', 'Fill, then smooth',
     'Five months withheld from the temperature record come back by interpolation, '
     'the twelve calendar-month means take the seasonal cycle out, and a '
     'thirteen-month mean leaves the drift: 0.30 ℃ largest fill error, -0.5 ℃ in '
     'the 1980s against +0.5 ℃ in the 2010s.',
     'Monthly precipitation and temperature of Luoyang, 1981-2022.',
     'smooth_series.py'),
    ('math', 'stretch', 'stretch_compare', 'Four stretches',
     'Percentage clip, two standard deviations, histogram equalisation and the raw '
     'counts, all of the same red band: the four panels differ only in the call '
     'that made them.',
     'MYD09A1 2022 8-day composite over Luoyang, band 1.',
     'stretch_compare.py'),
    ('math', 'correction', 'gamma_scene', 'Tone correction',
     'Gamma below and above one, a logarithmic and a sigmoid correction on the same '
     'normalised band, each one keyword away from the next.',
     'MYD09A1 2022 8-day composite over Luoyang, band 1.',
     'gamma_scene.py'),
    ('math', 'kernel', 'aggregate_grid', 'Aggregating a DEM',
     'The same 30 m DEM reduced by the mean, the maximum and the minimum of 10 by '
     '10 windows, each drawn in the coarse grid it now occupies.',
     'Copernicus 30 m DEM of Luoyang.',
     'aggregate_grid.py'),
    ('math', 'prepro', 'fill_gaps', 'Filling gaps',
     'Fifty-three composites spread over twenty years put on a continuous monthly '
     'axis, once by interpolation and once by the nearest sample.',
     'MYD11A2 monthly LST composite, 53 dates from 2000 to 2020.',
     'fill_gaps.py'),
    ('math', 'evaluation', 'model_skill', 'Scoring two smoothers',
     'Two smoothings of the same record measured with RMSE, MAE, R2 and the '
     'correlation coefficient: what each filter costs against the observation.',
     'MYD11A2 monthly LST composite, 53 dates from 2000 to 2020.',
     'model_skill.py'),

    ('driver', '', 'station_quality', 'Station quality control',
     'Repeated numbers, repeated coordinates and elevation outliers tested before '
     'the table is allowed into a map, with the verdict written on the sheet.',
     'Station list of the Henan meteorological network, seven rows inside Luoyang.',
     'station_quality.py'),

    ('carto', 'plot', 'sui_tang_layout', 'The five capitals',
     'Five walled cities on the relief, framed on the city rather than the '
     'prefecture: a title band, a city-scale graticule, labels on the polygons, '
     'and the compass and scale bar sized to the sheet.',
     'Heritage polygons of the five capitals, Copernicus 30 m DEM.',
     'sui_tang_layout.py'),
    ('carto', 'plot', 'rivers_over_relief', 'Rivers over the relief',
     'The five river orders drawn on the hillshaded DEM with the boundary on top: '
     'a two-tone sheet where the drainage does the drawing.',
     'Five-order river network, Copernicus 30 m DEM, prefecture outline.',
     'rivers_over_relief.py'),
    ('carto', 'inres', 'world_locator', 'Built-in layers',
     'Ocean, land, countries, lakes and rivers straight out of `carto.inres`, with '
     'a locator box carried into the Robinson frame and the prefecture enlarged '
     'beside it.',
     'Built-in natural earth layers of gma; county boundaries of Luoyang.',
     'world_locator.py'),
    ('carto', 'appearance', 'furniture_gallery', 'Compass and scale bar',
     'One county map repeated as a gallery: the eight compasses and the seven '
     'scale bars that `add_appearance` accepts, each in its own panel.',
     'County boundaries of Luoyang.',
     'furniture_gallery.py'),
]

CARD_STYLE = ('display:block;align-self:start;border:1px solid #E3E6EC;'
              'border-radius:10px;overflow:hidden;text-decoration:none;')
CARD_TEXT = 'display:block;padding:10px 12px;font-size:14px;color:inherit;'
CHIP_STYLE = ('display:inline-block;padding:1px 7px;border-radius:9px;'
              'background:#EEF2F7;color:#4A5568;font-size:11px;'
              'letter-spacing:.02em;')
TERM_STYLE = ('display:block;min-height:170px;box-sizing:border-box;'
              'padding:14px 14px 12px;background:#F6F8FA;'
              'font-family:ui-monospace,SFMono-Regular,Menlo,monospace;'
              'font-size:11px;line-height:1.7;color:#3B4252;white-space:pre;'
              'overflow:hidden;border-bottom:1px solid #E3E6EC;')
GRID_STYLE = ('display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));'
              'gap:18px;margin:14px 0 26px;')

# slug of a case that prints instead of drawing: what one run puts on screen
OUTPUTS = {
    'open_any': (
        "luoyang.gpkg          GPKG - Vector     layers 1  datasets []\n"
        "modis_red_raw.tif     GTiff - Raster    layers 0  datasets ['modis_red_raw']\n"
        "luoyang_climate.csv   CSV - Vector      layers 1  datasets []\n"
        "boundary   1 feature, 5 fields, WGS 84\n"
        "red stack  (3, 197, 251), Float32, cell 0.0084 deg\n"
        "round trip same values True, corner drift 1.3e-12 m"),
    'file_surgery': (
        "warped     (3, 732, 779), cell 250 m, sheet 195 x 183 km, "
        "Albers_Conic_Equal_Area\n"
        "merged     15 features, 34 fields, WGS 84\n"
        "features   1 + 14 = 15, same as the parts True\n"
        "square     250.0 x 250.0 m, difference 0.0e+00 m"),
}


def thumb(slug):
    """Copy one figure into the public folder as a 1200 px card image."""
    if slug in OUTPUTS:
        return
    source = os.path.join(FIGURES, f'{slug}.png')
    if not os.path.exists(source):
        raise SystemExit(f'missing figure: {source}')
    image = PIL.Image.open(source).convert('RGB')
    height = round(image.height * CARD_W / image.width)
    image.resize((CARD_W, height), PIL.Image.LANCZOS).save(
        os.path.join(PUBLIC, f'{slug}.png'), optimize=True)


def card(slug, title, chip):
    """One gallery card: the figure or the terminal output, the chip, the title."""
    tag = f'<span style="{CHIP_STYLE}">{chip}</span>'
    if slug in OUTPUTS:
        head = f'<span style="{TERM_STYLE}">{OUTPUTS[slug]}</span>'
    else:
        head = (f'<img src="/example/{slug}.png" alt="{title}" '
                'style="display:block;width:100%;">')
    return (f'<a href="/docs/Example/{slug}.html" style="{CARD_STYLE}">'
            f'{head}'
            f'<span style="{CARD_TEXT}">{tag}&nbsp;&nbsp;{title}</span></a>')


def write_index(entries):
    """The gallery page: every case, grouped by module and submodule."""
    lines = [
        '---',
        'title: Example',
        f'date: {TODAY}',
        '---',
        '',
        'Each case is a complete script together with what one run puts out: the '
        'figure it draws, or for the two cases that only read and write, the '
        'numbers it prints. Run the file once and the same result comes back. '
        'Everything is drawn from ' 
        'Luoyang and Henan data in the author project folder, never from the '
        'bundled sample data.',
        '',
        'The cases follow the structure of the package: one group per module, and '
        'inside a module one group per submodule, so every submodule of the '
        'library carries a case of its own.',
        '',
        'The compass, scale bar and marker shapes are not cases of their own: '
        'tune them in the [Style lab](/docs/Example/style_lab.html) and copy the '
        'constructor line into a script.',
        '',
    ]
    for module, heading, submodules in MODULES:
        group = [c for c in entries if c['module'] == module]
        if not group:
            continue
        lines.append(f'## {heading}')
        lines.append('')
        blocks = submodules or [('', '')]
        for sub, sub_heading in blocks:
            if submodules:
                chunk = [c for c in group if c['submodule'] == sub]
            else:
                chunk = group
            if not chunk:
                continue
            if submodules:
                lines.append(f'<p style="margin:20px 0 4px;font-size:13px;'
                             f'letter-spacing:.04em;color:#6B7280;">{sub_heading}</p>')
                lines.append('')
            lines.append(f'<div style="{GRID_STYLE}">')
            for case in chunk:
                chip = case['submodule'] or case['module']
                lines.append(card(case['slug'], case['title'], chip))
            lines.append('</div>')
            lines.append('')
    lines += [
        '---',
        '',
        'Scripts live in `examples/`, figures in `examples/figures/`. Rebuild '
        'this page and the card images with `python examples/build_pages.py`.',
        '',
    ]
    with open(os.path.join(DOCS, 'README.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print('wrote docs/Example/README.md')


def write_page(case):
    """One case page: the blurb, the figure, then the script in full."""
    script = case['script']
    with open(os.path.join(HERE, script), encoding='utf-8') as f:
        code = f.read().rstrip()
    guide = f'/docs/UserGuide/{case["module"]}/'
    if case['submodule']:
        guide = f'{guide}{case["submodule"]}/'
    if case['slug'] in OUTPUTS:
        head = ['## Output', '', '```text', OUTPUTS[case['slug']], '```', '']
    else:
        head = [f'<img src="/example/{case["slug"]}.png" alt="{case["title"]}"',
                '     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">',
                '']
    lines = [
        '---',
        f'title: "{case["title"]}"',
        f'date: {TODAY}',
        '---',
        '',
        case['blurb'],
        '',
        *head,
        '## Data',
        '',
        case['data'] + ' Prepared by `examples/prepare_data.py`; the script reads '
        'the prepared files, not the original sources.',
        '',
        '## Script',
        '',
        '```python',
        code,
        '```',
        '',
        '## Run it',
        '',
        '```bash',
        f'python examples/{script}',
        '```',
        '',
        '## Related',
        '',
        f'[`{case["module"]}` guide]({guide}) · '
        '[Style lab](/docs/Example/style_lab.html)',
        '',
    ]
    with open(os.path.join(DOCS, f'{case["slug"]}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f'wrote docs/Example/{case["slug"]}.md')


def main():
    """Render every case, then the gallery page that links them."""
    os.makedirs(PUBLIC, exist_ok=True)
    entries = []
    for module, submodule, slug, title, blurb, data, script in CASES:
        case = dict(module=module, submodule=submodule, slug=slug, title=title,
                    blurb=blurb, data=data, script=script)
        thumb(slug)
        write_page(case)
        entries.append(case)
    write_index(entries)
    print(f'{len(entries)} cases written')


if __name__ == '__main__':
    main()
