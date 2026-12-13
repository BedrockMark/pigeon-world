"""Miniature stage. Coordinates in the focus plane span ten units across."""
from contextlib import contextmanager
from math import cos, sin, pi, tau
from functools import lru_cache
from random import Random
import os

import bpy
from mathutils import Vector

from film import s, cam, group, key, paint, rgb
from tide_art import (place, mesh_object, loft, shape, line, oval, twinkle,
                      brass, pigment, enamel, glow, noise)

FPS = 12
CUTS = [0, 8, 17, 25, 33, 40, 46, 54, 63, 71, 78, 85, 94, 102, 110, 116,
        122, 130, 139, 147, 154, 161, 167, 173, 180]
s.render.fps = FPS
s.frame_end = CUTS[-1]*FPS
s.render.resolution_x, s.render.resolution_y = 1920, 1080
s.render.image_settings.color_mode = 'RGB'
s.render.image_settings.compression = 18
s.render.filepath = '//frames/post/'
s.render.use_sequencer = False
s.cycles.samples = 14
s.cycles.use_adaptive_sampling = False
s.cycles.max_bounces = 3
s.cycles.diffuse_bounces = 2
s.cycles.sample_clamp_indirect = 3
s.render.compositor_device = 'GPU' if s.cycles.device == 'GPU' else 'CPU'
s.world.color = (.105, .135, .23)
cam.animation_data_clear()
cam.data.animation_data_clear()
cam.data.type = 'PERSP'
cam.data.dof.use_dof = True
cam.data.dof.aperture_blades = 8
cam.data.lens = 60
glow()

gold = brass()
cream = pigment('ffdf9d', depth=.005)
dark = pigment('192b41', depth=.006)
wood = pigment('813f2d', depth=.016, grain=49, variation=.26)
copper = enamel('bf5b31')
red = pigment('cf3828', depth=.011, prints=4)
milk = pigment('ffe3be', grain=42, depth=.009)
sea = pigment('248684', depth=.012)
teal = pigment('174558', depth=.012, prints=5)
ink = paint('152235')


@lru_cache(None)
def luminous(hexcode, power=1):
    mat = paint(hexcode, power, .37)
    mat.cycles.emission_sampling = 'NONE'
    return mat


lamp = luminous('ffc461', 5)
pearl = luminous('ffe4a2', 2.3)
aqua = luminous('91ffef', 1.6)


def ease(t, a=0, b=1):
    x = min(1, max(0, (t-a)/(b-a)))
    return x*x*(3-2*x)


def pulse(t, at, width):
    return ease(abs(t-at), width, 0)


def size(r):
    return (r,)*3


def prop(name, at, scale=1, parent=None, rot=(0, 0, 0)):
    obj = group(name, at, parent)
    obj.scale, obj.rotation_euler = size(scale), rot
    return obj


def box(name, at, half, mat, parent=None, radius=.03, rot=(0, 0, 0)):
    x, y, z = half
    vertices = [(a*x, b*y, c*z) for c in (-1, 1) for b in (-1, 1) for a in (-1, 1)]
    faces = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5),
             (3, 2, 6, 7), (2, 0, 4, 6)]
    obj = mesh_object(name, vertices, faces, mat, parent, False)
    obj.location, obj.rotation_euler = at, rot
    if radius:
        mod = obj.modifiers.new('Soft corners', 'BEVEL')
        mod.width, mod.segments = radius, 3
        mod.harden_normals = True
    return obj


def turn(name, profile, mat, parent=None, at=(0, 0, 0), count=48, uneven=0):
    rings = [[(r*cos(a)*(1+uneven*sin(5*a+2*z)), r*sin(a)*(1+uneven*sin(7*a-z)), z)
              for a in [tau*i/count for i in range(count)]] for z, r in profile]
    obj = loft(name, rings, mat, parent)
    obj.location = at
    return obj


def ring(at, r, width, mat, parent=None, vertical=False):
    return oval('Rim', at, (r, 0, 0), (0, 0, r) if vertical else (0, r, 0),
                width, mat, parent)


@lru_cache(None)
def lettering(words, font, thickness):
    # Bake the type to meshes so that opening the scene needs no system fonts.
    path = os.path.join(os.environ.get('POST_FONTS', 'C:/Windows/Fonts'), font)
    face = bpy.data.curves.new(words, 'FONT')
    face.font = bpy.data.fonts.load(path, check_existing=True)
    face.body = words
    face.align_x = face.align_y = 'CENTER'
    face.extrude, face.bevel_depth, face.bevel_resolution = thickness, thickness*.27, 2
    face.resolution_u = 6
    obj = place(words, face, None)
    dg = bpy.context.evaluated_depsgraph_get()
    data = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.curves.remove(face)
    if not data.vertices:
        raise ValueError(f'Missing lettering for {words}')
    data.materials.append(cream)
    return data


def label(words, at, width, mat, parent=None, thickness=.012, font='STKAITI.TTF'):
    data = lettering(words, font, thickness)
    obj = place(words, data, parent, at, (pi/2, 0, 0))
    obj.material_slots[0].link = 'OBJECT'
    obj.material_slots[0].material = mat
    xs = [v.co.x for v in data.vertices]
    obj.scale = size(width/(max(xs)-min(xs)))
    return obj


@contextmanager
def library(name):
    """Capture the newly built model as a reusable Blender collection."""
    before = set(s.collection.objects)
    col = bpy.data.collections.new(name)
    yield col
    for obj in list(s.collection.objects):
        if obj not in before:
            col.objects.link(obj)
            s.collection.objects.unlink(obj)


def instance(col, at=(0, 0, 0), scale=1, parent=None, rot=(0, 0, 0)):
    obj = prop(col.name, at, scale, parent, rot)
    obj.instance_type, obj.instance_collection = 'COLLECTION', col
    return obj


class Shot:
    def __init__(self, number, title):
        self.start, end = CUTS[number-1:number+1]
        self.duration = end-self.start
        self.first, self.last = 1+self.start*FPS, end*FPS
        self.name = f'{number:02}  {title}'
        self.rand = Random(4300+number)
        s.timeline_markers.new(self.name, frame=self.first)

    def frames(self, step=1):
        last = self.last-self.first
        for i in range(0, last, step):
            yield i/FPS
        yield last/FPS

    def key(self, obj, t, **props):
        key(obj, self.first+round(t*FPS), **props)

    def camera(self, start, end, pitch=.12, focus=0, aperture=.65):
        # Dolly in real space. A fixed focal length preserves parallax.
        for t in self.frames(4):
            u = ease(t, -.25, self.duration+.25)
            x, z, width = [a+(b-a)*u for a, b in zip(start, end)]
            d = width*cam.data.lens/cam.data.sensor_width
            tilt = pitch(t) if callable(pitch) else pitch
            depth = focus(t) if callable(focus) else focus
            self.key(cam, t, location=(x, -d*cos(tilt), z+d*sin(tilt)),
                     rotation_euler=(pi/2-tilt, 0, 0))
            self.key(cam.data.dof, t, focus_distance=d+depth, aperture_fstop=aperture)

    def lights(self, mode='night'):
        warm, rim, fill, energy = {
            'day': ('ffe0af', 'fff0b7', '8acfff', 1.25),
            'dusk': ('ffce96', 'ff964b', '8fcaff', 1.04),
            'night': ('ffdda6', '58dfff', '7ea5ff', .78),
            'cabin': ('ffd594', '7fe4ff', 'ffab7e', 1.02),
            'memory': ('ffce80', 'ffb151', 'ff7e45', 1.08),
        }[mode]
        for name, at, color, power, radius in [
                ('Silk key', (-5, -6, 7), warm, 1370*energy, 4.2),
                ('Edge', (4, 3, 4.8), rim, 1590*energy, 3.4),
                ('Bounce', (4, -5, .9), fill, 310*energy, 5.5)]:
            data = bpy.data.lights.new(name, 'AREA')
            data.energy, data.color, data.size = power, rgb(color)[:3], radius
            place(name, data, None, at, (-Vector(at)).to_track_quat('-Z', 'Y').to_euler())


def bulb(at, power, radius, color='ffac47', parent=None):
    data = bpy.data.lights.new('Practical', 'POINT')
    data.energy, data.color, data.shadow_soft_size = power, rgb(color)[:3], radius
    return place('Practical', data, parent, at)


@lru_cache(None)
def backdrop(mode):
    stops = {
        'day': ['f8ac6a', 'ffdda2', '68bcbf', '235d83'],
        'dusk': ['ff9059', 'ffaa6c', '833b68', '172447'],
        'night': ['444583', '256889', '113059', '081634'],
        'cabin': ['e48655', 'ffbd76', '428392', '213858'],
        'memory': ['f87833', 'ffb451', 'c4513f', '5f2444'],
    }[mode]
    mat = luminous(stops[0]).copy()
    tree = mat.node_tree
    split = tree.nodes.new('ShaderNodeSeparateXYZ')
    tree.links.new(tree.nodes.new('ShaderNodeTexCoord').outputs['Generated'], split.inputs[0])
    ramp = tree.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements.remove(ramp.color_ramp.elements[1])
    for i, (z, color) in enumerate(zip([.24, .40, .52, .69], stops)):
        stop = ramp.color_ramp.elements.new(z) if i else ramp.color_ramp.elements[0]
        stop.position, stop.color = z, rgb(color)
    tree.links.new(split.outputs['Z'], ramp.inputs[0])
    grain = noise(mat, 242, 2)
    mix = tree.nodes.new('ShaderNodeMixRGB')
    mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = .17
    tree.links.new(ramp.outputs[0], mix.inputs[1])
    tree.links.new(grain, mix.inputs[2])
    bsdf = tree.nodes['Principled BSDF']
    tree.links.new(mix.outputs[0], bsdf.inputs['Emission Color'])
    bsdf.inputs['Base Color'].default_value = (0, 0, 0, 1)
    return mat


def sky(shot, mode='night', moon=None, clouds=True, pitch=.12):
    shot.lights(mode)
    rng = shot.rand
    box('Painted sky', (0, 16, -16*pitch), (35, .04, 12), backdrop(mode), radius=0)
    if moon:
        x, z, r = moon
        disk = prop('Wax moon', (x*1.55, 9, z*1.55-9*pitch), r*1.55)
        shape('Moon', (0, 0, 0), (1, .18, 1), luminous('ffe395', 2.5), disk)
        ring((0, 0, 0), 1.02, .036, gold, disk, True)
        ring((0, 0, 0), 1.12, .009, pearl, disk, True)
        for a in (.65, 2.45):
            line('Thread', [(cos(a), 0, sin(a)), (cos(a), 0, 16)], .006, gold, disk)
        for x, z, r in [(-.5, .36, .16), (-.26, .15, .073), (.31, -.53, .12), (.51, -.41, .06)]:
            shape('Crater', (x, -.14, z), (r, .035, r), luminous('ffb355', 1.6), disk)
    if clouds:
        for j in range(9):
            y = rng.uniform(4.5, 8.8)
            x, z = rng.uniform(-9, 9), rng.uniform(-3.5, -1.6) if j < 6 else rng.uniform(1, 3)
            cloud = prop('Wadding', (x, y, z-pitch*y), rng.uniform(.54, 1.22))
            for k in range(-2, 3):
                h = rng.uniform(.39, .62)*(1-.31*abs(k))
                shape('Tuft', (.48*k, .09*sin(k), h*.4), (.68, .41, h),
                      luminous('387993' if mode == 'night' else 'ffd4a6', .35), cloud)
            for t in shot.frames(12):
                shot.key(cloud, t, location=(x-.16*t, y, z-pitch*y+.05*sin(t+j)))
    for i in range(120):
        y = rng.uniform(2, 11)
        p = (rng.uniform(-8, 8), y, rng.uniform(-4, 4)-pitch*y)
        if i % 10 == 0:
            twinkle('Star', p, rng.uniform(.045, .125), pearl)
        else:
            shape('Pin light', p, size(rng.uniform(.009, .027)), lamp if i%3 else aqua)
