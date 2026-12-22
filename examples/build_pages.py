"""Build the Example section of the site from one table.

Every case is one row: the module it belongs to, what it shows, the script that
draws it. Cases with a script get a full page and a card image; cases still in
preparation keep their card on the gallery index, so the section always shows
the whole coverage instead of only what happens to be finished.

Run: python examples/build_pages.py
Out: docs/Example/README.md
     docs/Example/<slug>.md
     .vuepress/public/example/<slug>.png
"""

import os

import PIL.Image

import _style  # noqa: F401  keeps gma ahead of matplotlib, sets the backend

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, 'docs', 'Example')
PUBLIC = os.path.join(ROOT, '.vuepress', 'public', 'example')
FIGURES = os.path.join(HERE, 'figures')

TODAY = '2026-12-22'
CARD_W = 1200

# module id, heading on the gallery page
MODULES = [
    ('gio', 'gio · reading and checking data'),
    ('etools', 'etools · terrain and raster maths'),
    ('rsvi', 'rsvi · spectral indices'),
    ('crs', 'crs · coordinate systems'),
    ('smc', 'smc · statistics and interpolation'),
    ('climet', 'climet · climate indices'),
    ('math', 'math · series maths'),
    ('driver', 'driver · drivers'),
    ('carto', 'carto · maps and layout'),
]

# module, slug, title, blurb, data, script (None while in preparation)
CASES = [
    ('gio', 'dataset_health', 'Dataset health check',
     'Open a DEM and a reflectance stack, read dtype, CRS, transform and nodata '
     'before any work starts.',
     'ALOS 12.5 m DEM of Henan; MYD09A1 2022 band stack.',
     'dataset_health.py'),
    ('etools', 'luoyang_terrain', 'Luoyang: relief and hypsometry',
     'Hillshade multiplied into elevation bands, and the share of land that '
     'sits in each band.',
     'ALOS 12.5 m DEM of Henan, Luoyang prefecture outline.',
     'luoyang_terrain.py'),
    ('etools', 'county_relief', 'Relief by county',
     'Mean elevation and mean slope per county, written out as a table and a '
     'ranked chart.',
     'ALOS 12.5 m DEM, county boundaries of Henan.',
     None),
    ('rsvi', 'luoyang_ndvi', 'Screening clouds out of an NDVI composite',
     'NDVI from the red and near-infrared bands, the StateQA cloud mask, and '
     'the same composite once the screened pixels are replaced.',
     'MYD09A1 2022 8-day composite over Luoyang, StateQA layer.',
     'luoyang_ndvi.py'),
    ('rsvi', 'pan_sharpening', 'What extra resolution costs',
     'A coarse band and a fine band of the same scene, fused, then compared on '
     'the same frame to show what the fusion buys and what it blurs.',
     'Landsat panchromatic and multispectral bands over Henan.',
     None),
    ('crs', 'luoyang_projections', 'One layer, three projections',
     'The same boundary in geographic, Web Mercator and Albers frames: what the '
     'choice does to area and shape.',
     'Luoyang prefecture outline.',
     'luoyang_projections.py'),
    ('crs', 'distance_cost', 'Distance under the wrong frame',
     'A pair of stations measured in geographic degrees, in Web Mercator and on '
     'the ellipsoid, to show how much a careless frame costs.',
     'Station list of the Henan rainfall network.',
     None),
    ('smc', 'rainfall_interpolation', 'Rain gauges to a surface',
     'One day of gauge rainfall interpolated four ways, with the error of each '
     'surface measured against the gauges left out.',
     'Daily rainfall of the Henan station network.',
     None),
    ('smc', 'zonal_statistics', 'Zonal statistics to a map',
     'Per-county terrain statistics joined back to the polygons and drawn as a '
     'classified map.',
     'ALOS 12.5 m DEM, county boundaries of Henan.',
     None),
    ('climet', 'spi_drought', 'SPI over a station series',
     'Standardised precipitation index at three accumulation windows, read as a '
     'drought signal on one station and on the whole network.',
     'Monthly precipitation of the Henan station network.',
     None),
    ('climet', 'et0_spei', 'Reference ET and water balance',
     'ET0 from the Penman-Monteith route, then precipitation minus ET0 as a '
     'monthly water balance.',
     'Daily temperature, wind, humidity and sunshine of Henan.',
     None),
    ('math', 'trend_diagnosis', 'Trend diagnosis on a series',
     'Mann-Kendall test and Sen slope on a monthly series, with the trend drawn '
     'over the raw values.',
     'Monthly temperature of the Henan station network.',
     None),
    ('driver', 'series_quality_control', 'Quality control on a series',
     'Gap detection, duplicated timestamps and outliers flagged before the '
     'series is allowed into a statistic.',
     'Monthly station series of Henan.',
     None),
    ('driver', 'astronomical_radiation', 'Astronomical radiation',
     'Extraterrestrial radiation and day length from latitude and day of year, '
     'mapped for a whole year.',
     'Latitude grid over Henan.',
     None),
    ('carto', 'sui_tang_layout', 'A poster map of Sui-Tang Luoyang',
     'One finished sheet: frame, graticule, compass, scale bar, legend and the '
     'text block, all placed as a layout rather than left to defaults.',
     'Sui-Tang Luoyang city extent, Luoyang prefecture outline.',
     None),
]

CARD_STYLE = ('display:block;border:1px solid #E3E6EC;border-radius:10px;'
              'overflow:hidden;text-decoration:none;')
CARD_TEXT = 'display:block;padding:10px 12px;font-size:14px;color:inherit;'
CHIP_STYLE = ('display:inline-block;padding:1px 7px;border-radius:9px;'
              'background:#EEF2F7;color:#4A5568;font-size:11px;'
              'letter-spacing:.02em;')
PENDING_STYLE = ('display:flex;flex-direction:column;justify-content:center;'
                 'align-items:center;gap:6px;min-height:175px;'
                 'border:1px dashed #D5DAE2;border-radius:10px;'
                 'padding:18px 14px;text-align:center;color:#8A94A6;'
                 'font-size:12.5px;')


def thumb(slug, figure):
    """Copy one figure into the public folder as a 1200 px card image."""
    source = os.path.join(FIGURES, figure)
    if not os.path.exists(source):
        return False
    image = PIL.Image.open(source).convert('RGB')
    height = round(image.height * CARD_W / image.width)
    image.resize((CARD_W, height), PIL.Image.LANCZOS).save(
        os.path.join(PUBLIC, f'{slug}.png'), optimize=True)
    return True


def card(slug, title, blurb, module, ready):
    """One gallery card: link and image when ready, a dashed box when not."""
    chip = f'<span style="{CHIP_STYLE}">{module}</span>'
    if not ready:
        return (f'<div style="{PENDING_STYLE}">{chip}'
                f'<div style="font-weight:600;margin-bottom:2px;">{title}</div>'
                f'<div>In preparation</div></div>')
    return (f'<a href="/docs/Example/{slug}.html" style="{CARD_STYLE}">'
            f'<img src="/example/{slug}.png" alt="{title}" '
            f'style="display:block;width:100%;">'
            f'<span style="{CARD_TEXT}">{chip}&nbsp;&nbsp;{title}</span></a>')


def write_index(entries):
    """The gallery page: every case, grouped by module."""
    lines = [
        '---',
        'title: Example',
        f'date: {TODAY}',
        '---',
        '',
        'Each case is a complete script together with the figure it draws: run '
        'the file once and the same image comes back. Everything is drawn from '
        'Luoyang and Henan data in the author project folder, never from the '
        'bundled sample data.',
        '',
        'The compass, scale bar and marker shapes are not cases of their own: '
        'tune them in the [Style lab](/docs/Example/style_lab.html) and copy the '
        'constructor line into a script.',
        '',
    ]
    for module, heading in MODULES:
        group = [c for c in entries if c['module'] == module]
        if not group:
            continue
        lines.append(f'## {heading}')
        lines.append('')
        lines.append('<div style="display:grid;grid-template-columns:'
                     'repeat(auto-fill,minmax(300px,1fr));gap:18px;'
                     'margin:14px 0 26px;">')
        for case in group:
            lines.append(card(case['slug'], case['title'], case['blurb'],
                              case['module'], case['ready']))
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
    lines = [
        '---',
        f'title: "{case["title"]}"',
        f'date: {TODAY}',
        '---',
        '',
        case['blurb'],
        '',
        f'<img src="/example/{case["slug"]}.png" alt="{case["title"]}"',
        '     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">',
        '',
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
        f'[`{case["module"]}` guide](/docs/UserGuide/{case["module"]}/) · '
        '[Style lab](/docs/Example/style_lab.html)',
        '',
    ]
    slug = case['slug']
    with open(os.path.join(DOCS, f'{slug}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f'wrote docs/Example/{slug}.md')


def main():
    """Render every case, then the gallery page that links them."""
    os.makedirs(PUBLIC, exist_ok=True)
    entries = []
    for module, slug, title, blurb, data, script in CASES:
        case = dict(module=module, slug=slug, title=title, blurb=blurb,
                    data=data, script=script)
        case['ready'] = bool(script) and thumb(slug, f'{slug}.png')
        if case['ready']:
            write_page(case)
        entries.append(case)
    write_index(entries)
    ready = sum(1 for c in entries if c['ready'])
    print(f'{ready} of {len(entries)} cases have a script')


if __name__ == '__main__':
    main()
