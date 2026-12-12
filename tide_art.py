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


def clay(mat, grain=85, depth=.008, variation=.16):
    """Dapple the pigment and press a finer grain into the same surface."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes['Principled BSDF']
    color = bsdf.inputs['Base Color'].default_value[:3]
    tint = nodes.new('ShaderNodeValToRGB')
    for stop, offset in zip(tint.color_ramp.elements, (-1, 1)):
        stop.position = .5 + .28*offset
        stop.color = tuple(c*(1 + variation*offset) for c in color) + (1,)
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Distance'].default_value = depth
    bump.inputs['Strength'].default_value = .32
    for scale, dest in [(grain/9, tint.inputs[0]), (grain, bump.inputs['Height'])]:
        noise = nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = scale
        noise.inputs['Detail'].default_value = 2
        links.new(noise.outputs['Fac'], dest)
    links.new(tint.outputs[0], bsdf.inputs['Base Color'])
    links.new(bump.outputs[0], bsdf.inputs['Normal'])
    return mat


def pigment(code, **texture):
    return clay(paint(code), **texture)


def enamel(code, glow=0):
    mat = paint(code, glow, .31)
    mat.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .36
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
    glare.inputs['Strength'].default_value = .54
    glare.inputs['Size'].default_value = .67
    output = tree.nodes.new('NodeGroupOutput')
    layers.location.x, output.location.x = -320, 300
    tree.links.new(layers.outputs['Image'], glare.inputs['Image'])
    tree.links.new(glare.outputs['Image'], output.inputs['Image'])


def prepare_project():
    """Keep the puppets and sets independently selectable in the saved project."""
    collections = {}
    for index, name in enumerate(['Pip', 'Marina', 'Dipper', 'Fountain', 'Rooftop',
                                  'Town', 'Clouds', 'Night sky', 'Camera and lighting']):
        collection = bpy.data.collections.new(name)
        collection.color_tag = f'COLOR_{1+index%8:02}'
        s.collection.children.link(collection)
        collections[name] = collection
    sets = {'Drift': 'Clouds', 'Lucky star': 'Fountain', 'Fairy dust': 'Dipper'}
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
        strip = editor.strips.new_sound('Star Tide • waltz and foley', str(wav), 1, 1)
        bpy.ops.file.pack_all()
        strip.sound.filepath = '//tide.wav'
