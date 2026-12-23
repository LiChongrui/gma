module.exports = {

    '/docs/UserGuide/gio/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'gio',
            collapsable: false,
            children: [
                'Dataset',
                'Feature',
                'FieldType',
                'FieldTypes',
                'GeoDatabase',
                'Geometry',
                'Layer',
                'VirtualRasterDataset',
                'VirtualVectorGeoDatabase',
                'open_file',
                'open_raster',
                'open_vector',
                'read_dataframe',
                'read_xarray'
            ]
        },
    ],
    '/docs/UserGuide/smc/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'extraction',
            collapsable: false,
            children: [
                'extraction/extract_values', 
                'extraction/zonal_statistics'
            ]
        },
        {
            text: 'interp',
            collapsable: false,
            children: [
                "interp/anusplin", 
                "interp/b_spline", 
                "interp/idw", 
                "interp/kriging", 
                "interp/natural_neighbor", 
                "interp/nearest", 
                "interp/rbf", 
                "interp/trend", 
            ]
        },
        {
            text: 'query',
            collapsable: false,
            children: [
                "query/calculate_area", 
                "query/calculate_distance", 
                "query/coord_transform"
            ]
        },
    ],

    '/docs/UserGuide/climet/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'index',
            collapsable: false,
            children: [
                "index/CWDI", 
                "index/EDDI", 
                "index/MCI", 
                "index/PAP", 
                "index/PCI", 
                "index/RDI", 
                "index/RMI", 
                "index/SESR", 
                "index/SPEI", 
                "index/SPI", 
                "index/SPIW", 
                "index/Standardize", 
                "index/SWAP", 
                "index/Palmers", 
                "index/scPDSI", 
            ]
        },
        {
            text: 'astronomy',
            collapsable: false,
            children: [
                "astronomy/day_light_hours", 
                "astronomy/declination", 
                "astronomy/earth_sun_relative_distance", 
                "astronomy/solar_radiation_flux_oa", 
                "astronomy/time_angle", 
            ]
        },
        {
            text: 'diagnosis',
            collapsable: false,
            children: [
                "diagnosis/Buishand", 
                "diagnosis/LinearTrend", 
                "diagnosis/MannKendall", 
                "diagnosis/MannKendallTrend", 
                "diagnosis/MultiChangePoint", 
                "diagnosis/Pettitt", 
                "diagnosis/PValue", 
                "diagnosis/SenSlope", 
                "diagnosis/SNHT", 
            ]
        },
        {
            text: 'et0',
            collapsable: false,
            children: [
                "et0/Hargreaves", 
                "et0/Makkink", 
                "et0/PenmanMonteith", 
                "et0/PriestleyTaylor", 
                "et0/Thornthwaite", 
            ]
        },
    ],

    '/docs/UserGuide/etools/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'etools',
            collapsable: false,
            children: [
                "aspect", 
                "hillshade", 
                "list_dir", 
                "merge", 
                "mosaic", 
                "orthorectification", 
                "pansharpen", 
                "progress_fun", 
                "read", 
                "roughness", 
                "slope", 
                "tpi", 
                "translate", 
                "tri", 
            ]
        },
    ],
    '/docs/UserGuide/math/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'correction',
            collapsable: false,
            children: [
                "correction/gamma", 
                "correction/log", 
                "correction/sigmoid", 
            ]
        },
        {
            text: 'evaluation',
            collapsable: false,
            children: [
                "evaluation/D", 
                "evaluation/MAE", 
                "evaluation/NRMSE", 
                "evaluation/R2", 
                "evaluation/RMSE", 
                "evaluation/corrcoef",
            ]
        },
        {
            text: 'kernel',
            collapsable: false,
            children: [
                "kernel/aggregate",
            ]
        },
        {
            text: 'prepro',
            collapsable: false,
            children: [
                "prepro/fill_nodata", 
                "prepro/to_numeric_array", 
            ]
        },
        {
            text: 'smooth',
            collapsable: false,
            children: [
                "smooth/moving_average", 
                "smooth/savitzky_golay", 
            ]
        },
        {
            text: 'stretch',
            collapsable: false,
            children: [
                "stretch/hist_equalize", 
                "stretch/max_min", 
                "stretch/percentage", 
                "stretch/std", 
            ]
        },
    ],

    '/docs/UserGuide/rsvi/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'rsvi',
            collapsable: false,
            children: [
                "BRI", 
                "CI", 
                "CIGreen", 
                "CIRedEdge", 
                "CMI", 
                "CRI", 
                "EVI", 
                "EVI2", 
                "GI", 
                "MNDWI", 
                "NDBI", 
                "NDMI", 
                "NDVI", 
                "NDWI", 
                "SAVI", 
                "TVDI", 
                "VSWI", 
            ]
        },
    ],
    '/docs/UserGuide/driver/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'driver',
            collapsable: false,
            children: [
                "DriverStatistics", 
                "RasterDriver", 
                "VectorDriver", 
            ]
        },
    ],
    '/docs/UserGuide/crs/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'crs',
            collapsable: false,
            children: [
                "AngleUnits",
                "CoordinateReferenceSystem", 
                "Datum", 
                "Ellips", 
                "Ellipsoid", 
                "GeographicCoordinateSystem", 
                "LinearUnits", 
                "Primems",
                "ProjectedCoordinateSystem",
                "ProjMethods",
            ]
        },
    ],

    '/docs/UserGuide/const/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
    ],

    '/docs/UserGuide/carto/': [
        {
            text: 'Start',
            collapsable: false,
            children: [
                ''
            ]
        },
        {
            text: 'plot',
            collapsable: false,
            children: [
                "MapFrame",
                "LayoutPatterns",
                "GeometryStyles",
                "TextStyles",
            ]
        },
        {
            text: 'inres',
            collapsable: false,
            children: [
                "inres/MarkerPath",
                "inres/MarkerFlower",
                "inres/MarkerGear",
                "inres/MarkerHeart",
                "inres/MarkerInfinity",
                "inres/MarkerPin",
                "inres/MarkerSpiral",
                "inres/MarkerStar",
                "inres/WorldLayer",
                "inres/WorldDataset",
            ]
        },
        {
            text: 'appearance',
            collapsable: false,
            children: [
                "appearance/Appearance",
                "appearance/Composs",
                "appearance/CompassArrow",
                "appearance/CompassBullseye",
                "appearance/CompassChevron",
                "appearance/CompassCross",
                "appearance/CompassDial",
                "appearance/CompassNeedle",
                "appearance/CompassRose",
                "appearance/CompassStar",
                "appearance/ScaleBar",
                "appearance/ScaleBarTicks",
                "appearance/ScaleBarAlternating",
                "appearance/ScaleBarDoubleAlternating",
                "appearance/ScaleBarHollow",
                "appearance/ScaleBarStepped",
                "appearance/ScaleBarDivision",
                "appearance/ScaleBarDoubleDivision",
            ]
        },
    ],
    '/docs/Example/': [
        {
            text: 'Example',
            collapsable: false,
            children: [
                '',
            ]
        },
        {
            text: 'Cases',
            collapsable: false,
            children: [
                'open_any',
                'raster_frame',
                'file_surgery',
                'luoyang_terrain',
                'terrain_derivatives',
                'county_relief',
                'terrain_profile',
                'luoyang_ndvi',
                'spectral_suite',
                'spectral_extra',
                'luoyang_projections',
                'distance_cost',
                'zonal_statistics',
                'surface_interpolation',
                'interp_scored',
                'spatial_query',
                'astronomical_radiation',
                'trend_diagnosis',
                'climet_et0',
                'climet_index',
                'palmer_drought',
                'smooth_series',
                'stretch_compare',
                'gamma_scene',
                'aggregate_grid',
                'fill_gaps',
                'model_skill',
                'station_quality',
                'sui_tang_layout',
                'rivers_over_relief',
                'world_locator',
                'furniture_gallery',
            ]
        },
        {
            text: 'Style lab',
            collapsable: false,
            children: [
                'style_lab',
            ]
        },
    ],
}
