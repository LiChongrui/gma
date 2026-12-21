---
title: Geometry
date: 2026-12-20
---

<p style="font-size: 120%;font-weight: bold;">gma.gio.Geometry</p><span style="background-color:#EFF0FC;display: block;line-height:1.6;border-radius: 0.3rem;"><span style="color: gray;font-size:90%;">[class] </span><span style="color: #616AE5; font-weight: bold;font-size: 150%;">Geometry</span><span style="font-style: italic; color: black;font-size: 130%;">(data = <span style="color:#48566B">None</span>, gtype = <span style="color:#48566B">None</span>, crs = <span style="color:#48566B">None</span>):</span></span>

<p>Geometry of vector data: a point, a line, a polygon or a collection.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>data</b> = <code style="text-indent: 0em;">str, bytes, list, tuple, np.ndarray or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Input of the geometry:</p>
<p style="margin-left: 4em;">- None: an empty geometry of type gtype.</p>
<p style="margin-left: 4em;">- str: WKT, GeoJSON or GML text.</p>
<p style="margin-left: 4em;">- bytes: well-known binary.</p>
<p style="margin-left: 4em;">- list, tuple or np.ndarray: coordinates of the geometry.</p>
<p style="margin-left: 2em;"><b>gtype</b> = <code style="text-indent: 0em;">str or int</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Geometry type, e.g. 'Point', 'LineString' or 'Polygon'. Required</p>
<p style="margin-left: 4em;">when data holds coordinates.</p>
<p style="margin-left: 2em;"><b>crs</b> = <code style="text-indent: 0em;">str, int or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Coordinate system of the geometry. None for no coordinate system.</p>

<p>A geometry is also a sequence of its sub-geometries: <code>gm[i]</code> and iteration visit them in order.</p>

## Example


```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom

print(gm, gm.gtype, gm.dim)
print(gm.crs.name)
print([round(v) for v in gm.bounds])
```

```text
<Geometry: Polygon> Polygon XY
WGS 84 / UTM zone 46N
[584180, 4372740, 585380, 4374540]
```

## Method

### add_geometry<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Add a geometry to this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to add.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('MULTIPOINT (0 0)')
gm.add_geometry(gio.Geometry('POINT (1 2)'))

print(gm.to_str(), len(gm))
```

```text
MULTIPOINT (0 0,1 2) 2
```

### add_point<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(point)</span>
<p>Add a point to this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>point</b>: <code style="text-indent: 0em;">list or tuple</code>. </p>
<p style="margin-left: 4em;">Coordinates of the point, with 2, 3 or 4 values according to the</p>
<p style="margin-left: 4em;">dimension of the geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry([(0, 0), (1, 1)], gtype='LineString')
gm.add_point((2, 2))

print(gm.to_str())
```

```text
LINESTRING (0 0,1 1,2 2)
```

### buffer<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(distance, quadsecs = <span style="color:#48566B">30</span>)</span>
<p>Compute the buffer of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>distance</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">Buffer distance, in the unit of the geometry coordinates.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>quadsecs</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 30</span>. </p>
<p style="margin-left: 4em;">Number of segments used to approximate a quarter circle.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The buffer polygon.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
bou = gm.buffer(100)

print(bou, bou.gtype)
print([round(v) for v in bou.bounds])
```

```text
<Geometry: Polygon> Polygon
[584080, 4372640, 585480, 4374640]
```

### centroid<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Compute the centroid of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The centroid.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
cen = gm.centroid()

print(cen.to_str())
```

```text
POINT (584780 4373640)
```

### close_rings<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Force the rings of the polygon to be closed.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry([(0, 0), (0, 1), (1, 1)], gtype='Polygon')
print('before:', gm.to_str())

gm.close_rings()
print('after :', gm.to_str())
```

```text
before: POLYGON ((0 0,0 1,1 1))
after : POLYGON ((0 0,0 1,1 1,0 0))
```

### concave_hull<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ratio = <span style="color:#48566B">0.0</span>, allow_holes = <span style="color:#48566B">True</span>)</span>
<p>Compute the concave hull of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ratio</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0.0</span>. </p>
<p style="margin-left: 4em;">Ratio between the area of the hull and the area of its convex hull.</p>
<p style="margin-left: 2em;"><b>allow_holes</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default True</span>. </p>
<p style="margin-left: 4em;">Whether the hull may contain holes.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The concave hull.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
hul = gm.concave_hull(0.3)

print(hul, hul.gtype)
print([round(v) for v in hul.bounds])
```

```text
<Geometry: Polygon> Polygon
[584180, 4372740, 585380, 4374540]
```

### contains<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Test for containment.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">the other geometry to compare.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if this contains the other geometry, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(ly[0].geom.contains(ly[0].geom.centroid()))
print(ly[0].geom.contains(ly[3].geom))
```

```text
True
False
```

### convex_hull<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Compute the convex hull of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The convex hull.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
hul = gm.convex_hull()

print(hul, hul.gtype)
print([round(v) for v in hul.bounds])
```

```text
<Geometry: Polygon> Polygon
[584180, 4372740, 585380, 4374540]
```

### copy<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Make a copy of this object.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The copy of the geometry with the same spatial reference system</p>
<p style="margin-left: 4em;">as the original.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
cp = gm.copy()
cp.swap()

print([round(v) for v in gm.bounds])
print([round(v) for v in cp.bounds])
```

```text
[584180, 4372740, 585380, 4374540]
[4372740, 584180, 4374540, 585380]
```

### crosses<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Test for crossing.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">the other geometry to compare.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if they are crossing, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('LINESTRING (0 0, 2 2)')
ot = gio.Geometry('LINESTRING (0 2, 2 0)')

print(gm.crosses(ot))
```

```text
True
```

### delaunay_triangulation<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(tolerance = <span style="color:#48566B">0.0</span>, only_edges = <span style="color:#48566B">True</span>)</span>
<p>Return a Delaunay triangulation of the vertices.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>tolerance</b> = <code style="text-indent: 0em;">float</code>. <span style="color:#48566B;"> Default 0</span>. </p>
<p style="margin-left: 4em;">Snapping tolerance used for robustness.</p>
<p style="margin-left: 2em;"><b>only_edges</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default True</span>. </p>
<p style="margin-left: 4em;">True for a multi line string of edges, False for a collection of</p>
<p style="margin-left: 4em;">triangles.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The triangulation.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
tri = gm.delaunay_triangulation()

print(tri.gtype, len(tri))
```

```text
MultiLineString 5
```

### difference<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Perform spatial difference between two Geometries.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to overlay.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POLYGON ((0 0, 2 0, 2 2, 0 2, 0 0))')
ot = gio.Geometry('POLYGON ((1 1, 3 1, 3 3, 1 3, 1 1))')
dif = gm.difference(ot)

print(dif.to_str())
print(round(dif.calculate_area(), 1))
```

```text
POLYGON ((2 0,0 0,0 2,1 2,1 1,2 1,2 0))
3.0
```

### disjoint<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Test for disjointness.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to compare.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if they are disjoint, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(ly[0].geom.disjoint(ly[1].geom))
print(ly[0].geom.disjoint(ly[3].geom))
```

```text
False
False
```

### distance<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Compute the distance between two geometries.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to measure against.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">Distance between the two geometries.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(ly[0].geom.distance(ly[1].geom))
print(round(ly[0].geom.distance(ly[3].geom)))
```

```text
0.0
0
```

### empty<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Remove all points from this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom.copy()
print('before:', len(gm), gm.is_empty())

gm.empty()
print('after :', len(gm), gm.is_empty())
```

```text
before: 1 False
after : 0 True
```

### equals<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Returns True if two geometries are equivalent.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to test against.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if equivalent or False otherwise.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1 2)')

print(gm.equals(gio.Geometry('POINT (1 2)')))
print(gm.equals(gio.Geometry('POINT (2 1)')))
```

```text
True
False
```

### extent<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Bounding rectangle of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The bounding rectangle as a polygon.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
ext = gm.extent()

print(ext.gtype, [round(v) for v in ext.bounds])
```

```text
Polygon [584180, 4372740, 585380, 4374540]
```

### flatten<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Convert the geometry to strictly 2D.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT Z (1 2 3)')
print('before:', gm.dim, gm.to_str())

gm.flatten()
print('after :', gm.dim, gm.to_str())
```

```text
before: XYZ POINT (1 2 3)
after : XY POINT (1 2)
```

### calculate_area<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(geodesic = <span style="color:#48566B">False</span>)</span>
<p>Compute the area of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>geodesic</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to measure on the ellipsoid of the coordinate system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">The area, negative for unsupported geometry types.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom

print(round(gm.calculate_area()))
print(round(gm.calculate_area(geodesic=True)))
```

```text
2160000
2161346
```

### calculate_length<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(geodesic = <span style="color:#48566B">False</span>)</span>
<p>Compute the length of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>geodesic</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Whether to measure on the ellipsoid of the coordinate system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">The length, negative for unsupported geometry types.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom

print(round(gm.calculate_length()))
print(round(gm.calculate_length(geodesic=True)))
```

```text
6000
6002
```

### intersection<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Perform spatial intersection between two Geometries.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to overlay.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
res = ly[0].geom.intersection(ly[1].geom)

print(res.gtype, [round(v) for v in res.bounds])
```

```text
LineString [585380, 4372740, 585380, 4374540]
```

### intersects<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Determines whether two geometries intersect.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to test against.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if the geometries intersect, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(ly[0].geom.intersects(ly[1].geom))
print(ly[0].geom.intersects(ly[3].geom))
```

```text
True
True
```

### is_empty<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Test if the geometry is empty.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if the geometry has no point, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
em = gio.Geometry()

print(gm.is_empty(), em.is_empty())
```

```text
False True
```

### is_measured<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Test if the geometry is measured.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if the geometry has M values, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

print(gio.Geometry('POINT (1 2)').is_measured())
print(gio.Geometry('POINT M (1 2 3)').is_measured())
```

```text
False
True
```

### is_ring<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Test if the geometry is a ring.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if the geometry is a closed ring, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
rip = [(0, 0), (0, 1), (1, 1), (0, 0)]
rop = [(0, 0), (0, 1), (1, 1)]
ri = gio.Geometry(rip, gtype='LineString')
op = gio.Geometry(rop, gtype='LineString')

print(gm.is_ring(), ri.is_ring(), op.is_ring())
```

```text
False True False
```

### is_simple<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Test if the geometry is simple.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if the geometry is simple, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

print(gio.Geometry('LINESTRING (0 0, 2 2)').is_simple())
print(gio.Geometry('LINESTRING (0 0, 2 2, 2 0, 0 2)').is_simple())
```

```text
True
False
```

### is_valid<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Test if the geometry is valid.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if the geometry is valid, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

bad = gio.Geometry('POLYGON ((0 0, 1 1, 1 0, 0 1, 0 0))')
good = gio.Geometry('POLYGON ((0 0, 0 1, 1 1, 1 0, 0 0))')

print(bad.is_valid(), good.is_valid())
```

```text
False True
```

### make_valid<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(options = <span style="color:#48566B">[]</span>)</span>
<p>Make an invalid geometry valid without losing vertices.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>options</b> = <code style="text-indent: 0em;">list of str</code>. <span style="color:#48566B;"> Default []</span>. </p>
<p style="margin-left: 4em;">Options of the operation, e.g. ['METHOD=STRUCTURE'].</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new valid geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POLYGON ((0 0, 1 1, 1 0, 0 1, 0 0))')
va = gm.make_valid()

print(va.gtype, va.is_valid())
```

```text
MultiPolygon True
```

### normalize<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Put the geometry into canonical form.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new normalized geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POLYGON ((0 0, 0 1, 1 1, 1 0, 0 0))')
no = gm.normalize()

print(no.to_str())
```

```text
POLYGON ((0 0,0 1,1 1,1 0,0 0))
```

### overlaps<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Test for overlap.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">the other geometry to compare.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if they are overlapping, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POLYGON ((0 0, 2 0, 2 2, 0 2, 0 0))')
ot = gio.Geometry('POLYGON ((1 1, 3 1, 3 3, 1 3, 1 1))')

print(gm.overlaps(ot))
```

```text
True
```

### plot<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ax = <span style="color:#48566B">None</span>, **kwargs)</span>
<p>Plot this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ax</b> = <code style="text-indent: 0em;">matplotlib.axes.Axes or None</code>. <span style="color:#48566B;"> Default None</span>. </p>
<p style="margin-left: 4em;">Axes to draw on. None for a new one.</p>
<p style="margin-left: 2em;"><b>**kwargs</b></p>
<p style="margin-left: 4em;">Other plotting parameters, passed to matplotlib.collections.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">matplotlib.axes.Axes</code>. </p>
<p style="margin-left: 4em;">The axes with the geometry drawn on it.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
ax = gm.plot(facecolors='#EFF0FC', edgecolors='#FF7F7F',
             linewidth=1.5)

print(type(ax).__name__, len(ax.collections))
```

```text
GeoAxes 1
```

### point_on_surface<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Compute a point that is guaranteed to lie inside this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The point on the surface.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
po = ly[0].geom.point_on_surface()

print(po.to_str())
print(po.within(ly[0].geom))
```

```text
POINT (584780 4373640)
True
```

### remove_geometry<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(i)</span>
<p>Remove one sub-geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>i</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">Id of the sub-geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('MULTIPOINT (0 0, 1 1)')
print('before:', len(gm), gm.to_str())

gm.remove_geometry(0)
print('after :', len(gm), gm.to_str())
```

```text
before: 2 MULTIPOINT (0 0,1 1)
after : 1 MULTIPOINT (1 1)
```

### remove_lower_dimension_sub_geoms<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Remove sub-geometries of lower dimension.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('GEOMETRYCOLLECTION (POINT (0 0), '
                  'LINESTRING (0 0, 1 1))')
print('before:', gm.gtype, len(gm))

gm.remove_lower_dimension_sub_geoms()
print('after :', gm.gtype, len(gm))
```

```text
before: GeometryCollection 2
after : GeometryCollection 2
```

### segmentize<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(max_length)</span>
<p>Cut segments so that none is longer than max_length.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>max_length</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">The maximum length of a segment after segmentization.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('LINESTRING (0 0, 0 3)')
print('before:', gm.to_points())

gm.segmentize(1)
print('after :', gm.to_points())
```

```text
before: [[(0.0, 0.0), (0.0, 3.0)]]
after : [[(0.0, 0.0), (0.0, 1.0), (0.0, 2.0), (0.0, 3.0)]]
```

### set_crs<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(crs)</span>
<p>Set the coordinate system of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>crs</b>: <code style="text-indent: 0em;">str, int or CoordinateReferenceSystem</code>. </p>
<p style="margin-left: 4em;">The coordinate system to assign.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1 2)')
print('before:', repr(gm.crs.name))

gm.set_crs('EPSG:4326')
print('after :', gm.crs.name)
```

```text
before: ''
after : WGS 84
```

### set_dim<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(dim = <span style="color:#48566B">'XY'</span>)</span>
<p>Set the space dimension of the geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>dim</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'XY'</span>. </p>
<p style="margin-left: 4em;">Space dimension: 'XY', 'XYZ', 'XYM' or 'XYZM'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1 2)')
print('before:', gm.dim, gm.to_str())

gm.set_dim('XYZ')
print('after :', gm.dim, gm.to_str())
```

```text
before: XY POINT (1 2)
after : XYZ POINT (1 2 0)
```

### simplify<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(tolerance, preserve_topology = <span style="color:#48566B">False</span>)</span>
<p>Compute a simplified geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>tolerance</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">The distance tolerance of the simplification.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>preserve_topology</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">Simplify the geometry while preserving topology.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The simplified geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('LINESTRING (0 0, 1 0.1, 2 0, 3 0)')
si = gm.simplify(0.5)

print(len(gm.to_points()[0]), len(si.to_points()[0]))
print(si.to_str())
```

```text
4 2
LINESTRING (0 0,3 0)
```

### swap<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Swap x and y coordinates.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1 2)')
gm.swap()

print(gm.to_str())
```

```text
POINT (2 1)
```

### sym_difference<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Perform spatial symmetric difference between two Geometries.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to overlay.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POLYGON ((0 0, 2 0, 2 2, 0 2, 0 0))')
ot = gio.Geometry('POLYGON ((1 1, 3 1, 3 3, 1 3, 1 1))')
sd = gm.sym_difference(ot)

print(sd.gtype, round(sd.calculate_area(), 1))
```

```text
MultiPolygon 6.0
```

### to_bytearray<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(stype = <span style="color:#48566B">'wkb'</span>)</span>
<p>Convert the geometry into well-known binary.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>stype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'wkb'</span>. </p>
<p style="margin-left: 4em;">Binary form: 'wkb' or 'iso_wkb'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bytes</code>. </p>
<p style="margin-left: 4em;">The binary form of the geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1 2)')

print(len(gm.to_bytearray()))
print(len(gm.to_bytearray('iso_wkb')))
```

```text
21
21
```

### to_crs<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(crs, copy = <span style="color:#48566B">True</span>)</span>
<p>Reproject this geometry to another coordinate system.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>crs</b>: <code style="text-indent: 0em;">str, int or CoordinateReferenceSystem</code>. </p>
<p style="margin-left: 4em;">The target coordinate system.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>copy</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default True</span>. </p>
<p style="margin-left: 4em;">Whether to return a copy, otherwise change this geometry in place.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry or None</code>. </p>
<p style="margin-left: 4em;">The reprojected geometry when copy is True.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
gm4326 = gm.to_crs('EPSG:4326')

print(gm.crs.name)
print(gm4326.crs.name)
print([round(v, 4) for v in gm4326.bounds])
```

```text
WGS 84 / UTM zone 46N
WGS 84
[93.9791, 39.5, 93.9933, 39.5164]
```

### to_geom_base<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Split complex geometry into basic geometries.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">dict of list of Geometry</code>. </p>
<p style="margin-left: 4em;">A dictionary of basic geometries grouped by type:</p>
<p style="margin-left: 4em;">'Polygon', 'LineString', and 'Point'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('GEOMETRYCOLLECTION (POINT (0 0), '
                  'LINESTRING (0 0, 1 1))')
bas = gm.to_geom_base()

print({k: len(v) for k, v in bas.items()})
```

```text
{'LineString': 1, 'Point': 1}
```

### to_points<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(ndim = <span style="color:#48566B">2</span>, node = <span style="color:#48566B">False</span>)</span>
<p>Get all points of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>ndim</b> = <code style="text-indent: 0em;">int</code>. <span style="color:#48566B;"> Default 2</span>. </p>
<p style="margin-left: 4em;">Number of dimensions of each point: 2, 3 or 4.</p>
<p style="margin-left: 2em;"><b>node</b> = <code style="text-indent: 0em;">bool</code>. <span style="color:#48566B;"> Default False</span>. </p>
<p style="margin-left: 4em;">True for matplotlib vertices and codes, False for plain points.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">list or dict</code>. </p>
<p style="margin-left: 4em;">The points, or the vertices and codes of each geometry type.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom
pts = gm.to_points()

print(len(pts))
print(pts[0][0])
print(list(gm.to_points(node=True)))
```

```text
1
(584180.0, 4372740.0)
['polygon']
```

### to_precision<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(precision)</span>
<p>Set the precision of the geometry coordinates.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>precision</b>: <code style="text-indent: 0em;">float</code>. </p>
<p style="margin-left: 4em;">Coordinate precision, e.g. 0.001.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new geometry with the given precision.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1.234567 2.345678)')
pr = gm.to_precision(0.01)

print(pr.to_str())
```

```text
POINT (1.23 2.35)
```

### to_str<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(stype = <span style="color:#48566B">'wkt'</span>)</span>
<p>Convert the geometry into text.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Optional:</p>
<p style="margin-left: 2em;"><b>stype</b> = <code style="text-indent: 0em;">str</code>. <span style="color:#48566B;"> Default 'wkt'</span>. </p>
<p style="margin-left: 4em;">Text form: 'wkt', 'iso_wkt', 'json', 'kml' or 'gml'.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">str</code>. </p>
<p style="margin-left: 4em;">The text form of the geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POINT (1 2)')

print(gm.to_str())
print(gm.to_str('json'))
print(gm.to_str('iso_wkt'))
```

```text
POINT (1 2)
{ "type": "Point", "coordinates": [ 1.0, 2.0 ] }
POINT (1 2)
```

### touches<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Test for touching.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">the other geometry to compare.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if they are touching, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))

print(ly[0].geom.touches(ly[1].geom))
print(ly[0].geom.touches(ly[3].geom))
```

```text
True
True
```

### unary_union<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Union all sub-geometries into one geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The union.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

wkt = ('MULTIPOLYGON (((0 0, 1 0, 1 1, 0 1, 0 0)), '
       '((1 0, 2 0, 2 1, 1 1, 1 0)))')
gm = gio.Geometry(wkt)

print(gm.gtype, len(gm))
print(gm.unary_union().gtype)
```

```text
MultiPolygon 2
Polygon
```

### union<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Perform spatial union between two Geometries.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">The other geometry to overlay.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">A new geometry.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio

gm = gio.Geometry('POLYGON ((0 0, 2 0, 2 2, 0 2, 0 0))')
ot = gio.Geometry('POLYGON ((1 1, 3 1, 3 3, 1 3, 1 1))')
un = gm.union(ot)

print(un.gtype, round(un.calculate_area(), 1))
```

```text
Polygon 7.0
```

### within<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">(other)</span>
<p>Test for containment.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Parameters:</p>
<p style="margin-left: 2em;"><b>other</b>: <code style="text-indent: 0em;">Geometry</code>. </p>
<p style="margin-left: 4em;">the other geometry to compare.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">bool</code>. </p>
<p style="margin-left: 4em;">True if this is within other, otherwise False.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

ly = gio.open_vector(sample_data.path('counties'))
ce = ly[0].geom.centroid()

print(ce.within(ly[0].geom))
print(ly[3].geom.within(ly[0].geom))
```

```text
True
False
```

### wkb_size<span style="font-weight: normal;font-style: italic;color:#8a90a8;font-size: 88%;">()</span>
<p>Size of the well-known binary form of this geometry.</p>
<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Returns:</p>
<p style="margin-left: 2em;"><b>Type</b>: <code style="text-indent: 0em;">int</code>. </p>
<p style="margin-left: 4em;">Number of bytes.</p>

<p style="font-size: 120%;color:#9298ED; font-weight: bold;">Example:</p>

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom

print(gm.wkb_size(), len(gm.to_bytearray()))
```

```text
93 93
```

## Property

|Property|Type|Description|
| --- | --- | --- |
| `bounds` | list | Bounding box as minx, miny, maxx, maxy |
| `boundary` | Geometry | Boundary of the geometry |
| `crs` | CoordinateReferenceSystem | Coordinate system of the geometry |
| `dim` | str | Coordinate dimension, e.g. 'XY' or 'XYZ' |
| `gtype` | FieldType | Geometry type of the geometry |

```python
from gma import gio, sample_data

gm = gio.open_vector(sample_data.path('counties'))[0].geom

print('gtype   :', gm.gtype)
print('dim     :', gm.dim)
print('crs     :', gm.crs.name)
print('bounds  :', [round(v) for v in gm.bounds])
print('boundary:', gm.boundary)
```

```text
gtype   : Polygon
dim     : XY
crs     : WGS 84 / UTM zone 46N
bounds  : [584180, 4372740, 585380, 4374540]
boundary: <Geometry: LineString>
```
