"""Shared modeling tools for the Star Tide set and puppets."""
from math import cos, sin, tau
import bpy
from mathutils import Vector

from film import s, sparks, key, paint, root


def pose(obj, t, **props):
    key(obj, 1 + round(s.render.fps*t), **props)


def place(name, data, parent, xyz=(0, 0, 0), rot=(0, 0, 0)):
    obj = bpy.data.objects.new(name, data)
    s.collection.objects.link(obj)
    obj.parent, obj.location, obj.rotation_euler = parent, xyz, rot
    return obj


def noise(mat, scale, detail, vector=None):
    node = mat.node_tree.nodes.new('ShaderNodeTexNoise')
    node.inputs['Scale'].default_value = scale
    node.inputs['Detail'].default_value = detail
    if vector is not None:
        mat.node_tree.links.new(vector, node.inputs['Vector'])
    return node.outputs['Fac']


def relief(mat, height, distance, strength, normal=None):
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Distance'].default_value = distance
    bump.inputs['Strength'].default_value = strength
    links.new(height, bump.inputs['Height'])
    if normal is not None:
        links.new(normal, bump.inputs['Normal'])
    return bump.outputs[0]


def thumbprints(mat, scale, normal):
    """Press short, uneven arcs into the wax. Keep them fixed to the puppet."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links

    def scalar(op, a, b=0):
        n = nodes.new('ShaderNodeMath')
        n.operation = op
        links.new(a, n.inputs[0])
        if isinstance(b, (float, int)):
            n.inputs[1].default_value = b
        else:
            links.new(b, n.inputs[1])
        return n.outputs[0]

    # The distance to each seed supplies the curved ridges of a different finger.
    coords = nodes.new('ShaderNodeTexCoord').outputs['Generated']
    stretch = nodes.new('ShaderNodeVectorMath')
    stretch.operation = 'MULTIPLY'
    stretch.inputs[1].default_value = (1, .83, .71)
    links.new(coords, stretch.inputs[0])
    cells = nodes.new('ShaderNodeTexVoronoi')
    cells.inputs['Scale'].default_value = scale
    links.new(stretch.outputs[0], cells.inputs['Vector'])
    warp = scalar('MULTIPLY', noise(mat, scale*2, 2), .17)
    radius = scalar('ADD', cells.outputs['Distance'], warp)
    ridges = scalar('SINE', scalar('MULTIPLY', radius, 123))
    mask = scalar('SUBTRACT', noise(mat, scale*1.55, 2), .50)
    amount = scalar('MAXIMUM', scalar('MULTIPLY', mask, 4), 0)
    return relief(mat, scalar('MULTIPLY', ridges, amount), .00134, .63, normal)


def clay(mat, grain=85, depth=.008, variation=.16, prints=0):
    """Kneaded pigment, tool marks and a waxy surface with varying polish."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes['Principled BSDF']
    color = bsdf.inputs['Base Color'].default_value[:3]
    tint = nodes.new('ShaderNodeValToRGB')
    for stop, offset in zip(tint.color_ramp.elements, (-1, 1)):
        stop.position = .5 + .28*offset
        stop.color = tuple(c*(1 + variation*offset) for c in color) + (1,)
    swirl = noise(mat, grain/8, 2.5)
    links.new(swirl, tint.inputs[0])
    links.new(tint.outputs[0], bsdf.inputs['Base Color'])
    polish = nodes.new('ShaderNodeMapRange')
    polish.inputs['To Min'].default_value = .26
    polish.inputs['To Max'].default_value = .62
    links.new(swirl, polish.inputs['Value'])
    links.new(polish.outputs[0], bsdf.inputs['Roughness'])
    normal = relief(mat, swirl, depth*2.3, .62)
    normal = relief(mat, noise(mat, grain, 2), depth*.39, .54, normal)
    if prints:
        normal = thumbprints(mat, prints, normal)
    links.new(normal, bsdf.inputs['Normal'])
    return mat


def pigment(code, **texture):
    return clay(paint(code), **texture)


def enamel(code, glow=0):
    mat = paint(code, glow, .31)
    mat.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .36
    return mat


def brass():
    mat = paint('ffbc50', 0, .23)
    mat.name = 'Spun brass'
    p = mat.node_tree.nodes['Principled BSDF']
    p.inputs['Metallic'].default_value = .91
    p.inputs['Coat Weight'].default_value = .18
    return mat


# Instances keep the hundreds of tiny set decorations cheap to render.
balls = {}


def shape(name, xyz, size, material, parent=None, rot=(0, 0, 0)):
    if material not in balls:
        mesh = sparks[0].data.copy()
        mesh.materials[0] = material
        balls[material] = mesh
    obj = place(name, balls[material], parent, xyz, rot)
    obj.scale = size
    return obj


def mesh_object(name, vertices, faces, material, parent=None, smooth=True):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.materials.append(material)
    if smooth:
        data.polygons.foreach_set('use_smooth', [True]*len(faces))
    return place(name, data, parent)


def loft(name, rings, material, parent):
    """Join cross sections ordered counterclockwise along the sweep."""
    count = len(rings[0])
    verts = [v for ring in rings for v in ring]
    faces = []
    for base in range(0, len(verts)-count, count):
        for j in range(count):
            a, b = base+j, base+(j+1)%count
            faces.append((a, b, b+count, a+count))
    faces += [tuple(reversed(range(count))), tuple(range(len(verts)-count, len(verts)))]
    return mesh_object(name, verts, faces, material, parent)


def line(name, points, thickness, material, parent=None, closed=False):
    data = bpy.data.curves.new(name, 'CURVE')
    data.dimensions = '3D'
    data.bevel_depth, data.bevel_resolution = thickness, 2
    data.use_fill_caps = True
    path = data.splines.new('POLY')
    path.points.add(len(points)-1)
    for pt, xyz in zip(path.points, points):
        pt.co = (*xyz, 1)
    path.use_cyclic_u = closed
    data.materials.append(material)
    return place(name, data, parent)


def oval(name, center, u, v, radius, mat, parent=None):
    c, u, v = map(Vector, (center, u, v))
    return line(name, [c+u*cos(i*tau/56)+v*sin(i*tau/56) for i in range(56)],
                radius, mat, parent, True)


def twinkle(name, xyz, size, mat, parent=None):
    # A tiny faceted four-ray star with a convex center.
    points = [(0, -.17, 0)]
    for i in range(8):
        r = 1 if i%2 == 0 else .26
        points.append((.72*r*cos(i*tau/8), 0, r*sin(i*tau/8)))
    obj = mesh_object(name, points, [(0, 1+i, 1+(i+1)%8) for i in range(8)], mat, parent)
    obj.location, obj.scale = xyz, (size,)*3
    obj.visible_shadow = False
    return obj


def glow():
    """A small optical halo, restricted to the brightest lights."""
    tree = bpy.data.node_groups.new('Lantern light', 'CompositorNodeTree')
    s.compositing_node_group = tree
    tree.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    layers = tree.nodes.new('CompositorNodeRLayers')
    glare = tree.nodes.new('CompositorNodeGlare')
    glare.inputs['Type'].default_value = 'Fog Glow'
    glare.inputs['Threshold'].default_value = 1.28
    glare.inputs['Strength'].default_value = .72
    glare.inputs['Size'].default_value = .67
    output = tree.nodes.new('NodeGroupOutput')
    layers.location.x, output.location.x = -320, 1070
    tree.links.new(layers.outputs['Image'], glare.inputs['Image'])
    # Gentle lens falloff. Compute it in frame coordinates at any render size.
    uv = tree.nodes.new('CompositorNodeImageCoordinates')
    tree.links.new(glare.outputs['Image'], uv.inputs[0])
    distance = tree.nodes.new('ShaderNodeVectorMath')
    distance.operation = 'DISTANCE'
    distance.inputs[1].default_value = (.5, .5, 0)
    tree.links.new(uv.outputs['Normalized'], distance.inputs[0])
    falloff = tree.nodes.new('ShaderNodeMath')
    falloff.operation = 'MULTIPLY'
    for socket in list(falloff.inputs)[:2]:
        tree.links.new(distance.outputs['Value'], socket)
    darken = tree.nodes.new('ShaderNodeMix')
    darken.data_type = 'RGBA'
    darken.blend_type = 'MULTIPLY'
    darken.inputs[7].default_value = (.18, .20, .28, 1)
    tree.links.new(falloff.outputs[0], darken.inputs[0])
    tree.links.new(glare.outputs['Image'], darken.inputs[6])
    tree.links.new(darken.outputs[2], output.inputs['Image'])
    for i, node in enumerate([uv, distance, falloff, darken]):
        node.location = (240+202*i, 260)


def arrange_shader(mat):
    """Lay out the texture chains upstream from the surface shader for editing."""
    tree = mat.node_tree
    if not tree or len(tree.nodes) < 3:
        return
    columns = {}

    def visit(node, depth):
        if columns.get(node, -1) >= depth:
            return
        columns[node] = depth
        for socket in node.inputs:
            for link in socket.links:
                visit(link.from_node, depth+1)

    visit(tree.nodes['Material Output'], 0)
    heights = {}
    for node, depth in columns.items():
        y = heights.get(depth, 320)
        node.location = (360-330*depth, y)
        heights[depth] = y-(490 if node.type in {'TEX_NOISE', 'TEX_VORONOI'} else 330)


def prepare_project():
    """Keep the puppets and sets independently selectable in the saved project."""
    for mat in bpy.data.materials:
        if mat.use_nodes:
            arrange_shader(mat)
    collections = {}
    for index, name in enumerate(['Pip', 'Marina', 'Dipper', 'Fountain', 'Rooftop',
                                  'Town', 'Clouds', 'Night sky', 'Camera and lighting']):
        collection = bpy.data.collections.new(name)
        collection.color_tag = f'COLOR_{1+index%8:02}'
        s.collection.children.link(collection)
        collections[name] = collection
    sets = {'Drift': 'Clouds', 'Lucky star': 'Fountain', 'Fairy dust': 'Dipper',
            'Eye aim': 'Pip'}
    for name in ('Window garden', 'Moss', 'Brickwork', 'Parapet'):
        sets[name] = 'Rooftop'
    for name in ('Sky', 'Dust', 'Twilight', 'Starlight', 'Pin', 'Constellation',
                 'Moon', 'Crater', 'Lunar halo'):
        sets[name] = 'Night sky'
    for obj in list(s.collection.objects):
        if obj.hide_render:
            bpy.data.objects.remove(obj, do_unlink=True)
            continue
        parent = obj
        while parent.parent and parent.name != 'Star spring':
            parent = parent.parent
        name = parent.name.split('.')[0]
        if name == 'Star spring':
            target = 'Fountain'
        elif name in collections:
            target = name
        elif parent.type in {'LIGHT', 'CAMERA'}:
            target = 'Camera and lighting'
        else:
            target = sets.get(name, 'Town')
        collections[target].objects.link(obj)
        s.collection.objects.unlink(obj)

    for t, label in [(0, 'Rooftop'), (4.8, 'Takeoff'), (15, 'Above the clouds'),
                     (20, 'Marina'), (30, 'Hello'), (36, 'The wish'),
                     (39, 'Star spring'), (45, 'Farewell'), (55.83, 'Home'), (59.5, 'Wink')]:
        s.timeline_markers.new(label, frame=1+round(t*s.render.fps))
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                view = area.spaces.active
                view.region_3d.view_perspective = 'CAMERA'
                view.shading.color_type = 'MATERIAL'
                view.overlay.show_overlays = False
    s.sync_mode = 'AUDIO_SYNC'
    s.render.use_sequencer = False
    wav = root/'tide.wav'
    if wav.exists():
        editor = s.sequence_editor_create()
        strip = editor.strips.new_sound('Star Tide • Light Symphony and foley', str(wav), 1, 1)
        bpy.ops.file.pack_all()
        strip.sound.filepath = '//tide.wav'
