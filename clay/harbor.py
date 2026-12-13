"""Red-tiled fishing village, lighthouse, sky sea and the four classes of mail."""
from math import sin, cos, pi, tau
from functools import lru_cache
from random import Random

import bpy

from stage import (size, prop, shape, line, ring, box, turn, mesh_object, label,
                   pigment, luminous, gold, lamp, pearl, aqua, wood, dark, sea, red, milk,
                   copper, teal, cream, bulb, twinkle, place, instance, library)
from tide_set import paper

hulls = [paper(c, .45) for c in ('ffa924', 'f43d24', '15bd9d', '2843ac')]
lining = paper('fff2bc', .68)
rims = [luminous(c, 1.75) for c in ('ffca45', 'ff7148', '47ffe2', '6abfff')]


def crease(name, vertices, mat, parent, width=.018):
    obj = mesh_object(name, vertices, [tuple(range(len(vertices)))], mat, parent, False)
    obj.modifiers.new('Two plies', 'SOLIDIFY').thickness = width
    bevel = obj.modifiers.new('Worn edge', 'BEVEL')
    bevel.width, bevel.segments = width*.38, 2
    return obj


@lru_cache(None)
def skiff(color):
    with library(['Reed', 'Linen', 'Spring', 'Marina’s letter'][color]) as col:
        for side in (-1, 1):
            left, right = (-1, 0, .49), (1, 0, .49)
            bow = [left, (-.65, side*.16, .015), (.65, side*.16, .015), right]
            rail = [left, (0, side*.32, .36), right]
            crease('Chine', bow, hulls[color], None)
            crease('Gunwale', rail, hulls[color], None)
            crease('Inner fold', [left, (0, side*.07, .87), right], lining, None)
            crease('Crease', [left, (-.65, side*.16, .015), (0, side*.322, .36)],
                   hulls[color], None)
            crease('Crease', [right, (.65, side*.16, .015), (0, side*.322, .36)],
                   hulls[color], None)
            crease('Prow', [(-.65, side*.16, .015), (.65, side*.16, .015), rail[1]],
                   hulls[color], None)
            line('Light on the fold', rail, .014, rims[color])
            line('Keel', bow[1:3], .015, rims[color])
        line('White fold', [(-1, 0, .49), (0, -.075, .87), (1, 0, .49)], .014, pearl)
        line('Spine', [(0, -.321, .36), (0, -.074, .87)], .012, gold)
        shape('Seal', (0, -.32, .241), (.108, .043, .108), gold)
        twinkle('Seal star', (0, -.365, .241), .096, pearl)
    return col


def boat(color, at, scale=1, rot=(0, 0, 0), parent=None):
    return instance(skiff(color), at, scale, parent, rot)


def flotilla(sh, count, z, speed, slope=0, amp=.36, small=.25, y=1, span=15, wave=None):
    for i in range(count):
        x0 = (i+.5)*span/count-span*.5
        depth = y+sh.rand.uniform(-.65, .65)
        r = small*sh.rand.uniform(.53, 1.32)
        mail = boat(i%3 if wave is None else wave%3, (0, 0, 0), r)
        for t in sh.frames(2):
            x = (x0+speed*t+span/2)%span-span/2
            phase = x*1.12-2.25*t+.22*i
            if wave is not None:
                # Successive colours crest in the order reed, linen, water.
                phase = x*.83-t*tau/4.65+wave*.39
            h = z+x*slope+amp*sin(phase)
            sh.key(mail, t, location=(x, depth, h),
                   rotation_euler=(.13*sin(i+t), -.24*cos(phase)-slope, .4*sin(t*.9+i)))
        # Crossing the wrap point must never interpolate through the shot.
        for fc in mail.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            if fc.data_path == 'location' and fc.array_index == 0:
                points = fc.keyframe_points
                for a, b in zip(points, list(points)[1:]):
                    if abs(a.co.y-b.co.y) > span/2:
                        a.interpolation = 'CONSTANT'


@lru_cache(None)
def cottage(style):
    rng = Random(744+style)
    with library(f'Quayside {style+1}') as col:
        stucco = pigment(['ab5940', '30697a', 'e6a457', 'd4ad81', '457776', '8c4542'][style])
        trim = [cream, copper, wood][style%3]
        tile = pigment(['a23822', 'ac4528', '254457'][style%3], grain=45)
        # Roof ridge at z=0, windows below it.
        box('House', (0, 0, -2.17), (.71, .74, 1.58), stucco, radius=.047)
        box('Gable', (0, 0, -.79), (.505, .74, .505), stucco,
            rot=(0, pi/4, 0))
        for side in (-1, 1):
            roof = prop('Tiles', (.41*side, 0, -.42), rot=(0, pi/4*side, 0))
            box('Eaves', (0, 0, 0), (.62, .91, .078), tile, roof)
            box('Verge', (0, -.91, -.025), (.64, .052, .057), trim, roof)
            for j in range(-4, 5):
                shape('Half-round tile', (0, j*.196, .07), (.642, .109, .062), tile, roof)
            for j in (-1, 0, 1):
                box('Overlap', (.31*j, 0, .108), (.026, .886, .018), tile, roof, .018)
        shape('Ridge', (0, 0, .018), (.09, .96, .09), trim)
        box('Chimney', (.49, .32, -.12), (.117, .13, .42), wood)
        box('Pot', (.49, .32, .26), (.154, .159, .064), trim)
        shape('Attic', (0, -.749, -.555), (.18, .037, .18), lamp if style%2 else dark)
        ring((0, -.775, -.555), .185, .029, trim, vertical=True)
        for j in range(2):
            for x in (-.324, .324):
                z = -1.24-.87*j
                box('Frame', (x, -.748, z), (.212, .052, .296), dark)
                box('Glass', (x, -.793, z), (.17, .018, .244),
                    lamp if rng.random() < .72 else teal, radius=.012)
                box('Sash', (x, -.818, z+.045), (.18, .016, .018), wood, radius=.01)
                box('Mullion', (x, -.818, z), (.016, .016, .268), wood, radius=.01)
                box('Sill', (x, -.83, z-.28), (.245, .095, .054), trim)
        if style%2:
            for k in (-1, 1):
                shape('Life belt', (k*.49, -.751, -1.72), (.085, .04, .085), red)
    return col


def row(sh, y, top, scale, count=15, shift=0):
    street = prop('Harbour row', (shift, y, top))
    for i in range(count):
        x = (i-(count-1)/2)*1.67*scale
        z = sh.rand.uniform(-.4, .32)*scale
        instance(cottage(sh.rand.randrange(6)), (x, .18*cos(i*5.1), z),
                 scale*sh.rand.uniform(.93, 1.06), street, (0, 0, .22*sin(23*i)+.09))
    return street


def bunting(start, end, sag, count=16):
    def point(u):
        return tuple(a+(b-a)*u for a, b in zip(start[:2], end[:2])) + (
            start[2]*(1-u)+end[2]*u-4*sag*u*(1-u),)
    line('Braided cord', [point(i/64) for i in range(65)], .022, dark)
    for i in range(1, count):
        x, y, z = point(i/count)
        shape('Socket', (x, y, z-.026), (.052, .052, .068), copper)
        shape('Filament', (x, y, z-.106), (.063, .063, .092), lamp if i%4 else pearl)


@lru_cache(None)
def beacon():
    with library('Tide Post • Lantern room') as col:
        for j in range(7):
            z, r = -4.37+.535*j, 1.07-.055*j
            turn('Whitewash' if j%2 else 'Vermilion',
                 [(z, r-.02), (z+.03, r), (z+.52, r-.049), (z+.55, r-.065)],
                 milk if j%2 else red, uneven=.006)
        turn('Gallery', [(-.78, .72), (-.73, .86), (-.56, 1.12), (-.49, 1.16),
                         (-.44, 1.14), (-.43, .89)], teal)
        for z, r, w in [(-.52, 1.15, .042), (-.715, .914, .03), (.03, 1.09, .031)]:
            ring((0, 0, z), r, w, gold)
        for j in range(24):
            a = j*tau/24
            line('Baluster', [(1.09*cos(a), 1.09*sin(a), z) for z in (-.46, .03)], .022, dark)
            shape('Stud', (1.01*cos(a), 1.01*sin(a), -.611), size(.036), gold)
        for j in range(8):
            a = j*tau/8+pi/8
            line('Muntin', [(.73*cos(a), .73*sin(a), z) for z in (-.45, .68)], .038, copper)
        for z in (-.4, .56):
            ring((0, 0, z), .744, .067, dark)
        shape('Beacon', (0, 0, .05), (.42, .42, .53), luminous('ffdb71', 14))
        for j in range(-3, 4):
            ring((0, 0, j*.107+.04), .47-.013*j*j, .023, lamp)
        roof = [(.59, 1.025), (.65, 1.035), (.73, .85), (.88, .63),
                (1.1, .39), (1.36, .2), (1.51, .09)]
        turn('Spun copper', roof, red)
        ring((0, 0, .6), 1.035, .052, dark)
        for j in range(12):
            a = j*tau/12
            line('Rib', [(r*cos(a), r*sin(a), z+.015) for z, r in roof], .017, copper)
        line('Mast', [(0, 0, 1.39), (0, 0, 2.05)], .035, gold)
        shape('Acorn', (0, 0, 2.03), size(.07), gold)
        crease('Pennant', [(0, 0, 1.98), (.44, .1, 2.04), (1, 0, 1.92),
                           (.74, -.1, 1.81), (.97, -.06, 1.68), (.45, .1, 1.74), (0, 0, 1.66)],
               red, None, .03)
        twinkle('Post star', (.31, -.04, 1.86), .128, pearl)
        shape('Badge', (0, -.79, -1.23), (.397, .091, .397), dark)
        for r in (.39, .335):
            ring((0, -.861, -1.23), r, .021, gold, vertical=True)
        label('邮', (0, -.891, -1.23), .47, pearl, thickness=.032)
        for j in range(2):
            z = -2.16-.92*j
            y = -.862-.093*j
            box('Frame', (0, y, z), (.198, .066, .311), dark)
            box('Light', (0, y-.062, z), (.154, .022, .265), lamp)
            box('Crossbar', (0, y-.088, z), (.151, .021, .023), wood)
            box('Pane', (0, y-.088, z), (.021, .021, .265), wood)
    return col


@lru_cache(None)
def shaft():
    mat = bpy.data.materials.new('Amber gel')
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    mix = nodes.new('ShaderNodeMixShader')
    links.new(nodes.new('ShaderNodeBsdfTransparent').outputs[0], mix.inputs[1])
    emission = nodes.new('ShaderNodeEmission')
    emission.inputs[0].default_value = (1, .53, .16, 1)
    links.new(emission.outputs[0], mix.inputs[2])
    split = nodes.new('ShaderNodeSeparateXYZ')
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Generated'], split.inputs[0])
    ramp = nodes.new('ShaderNodeMapRange')
    ramp.inputs['To Min'].default_value = .38
    ramp.inputs['To Max'].default_value = 0
    links.new(split.outputs['X'], ramp.inputs[0])
    links.new(ramp.outputs[0], mix.inputs[0])
    links.new(mix.outputs[0], nodes['Material Output'].inputs['Surface'])
    return mat


def tower(sh, at, scale=1, beat=3, offset=0):
    base = prop('Night watch', at, scale)
    instance(beacon(), parent=base)
    bulb((0, 0, .1), 65*scale**2, .65*scale, parent=base)
    fan = prop('Rotating lens', (0, 0, .05), parent=base)
    beam = mesh_object('Shaft', [(.42, 0, -.18), (10, 0, -1.18), (10, 0, 1.18), (.42, 0, .18)],
                       [(0, 1, 2, 3)], shaft(), fan, False)
    beam.visible_shadow = False
    data = bpy.data.lights.new('Fresnel', 'SPOT')
    data.energy, data.color = 1900*scale**2, (1, .62, .24)
    data.spot_size, data.spot_blend = .62, .55
    place('Sweep', data, fan, (1.16, 0, -.25), (0, -1.19, 0))
    for t in sh.frames(2):
        phase = (t-offset)*tau/beat
        sh.key(fan, t, rotation_euler=(0, .17+.12*sin(phase), phase-.27*sin(phase)))
    return base


def ocean(sh, height, fish=True):
    rng = sh.rand
    for j in range(4):
        y = 2.2+j*1.28
        root = prop('Inverted sea', (0, y, 0))
        col = [teal, sea, luminous('288d9a', .47), luminous('34b5bb', .75)][j]
        edge = [(x, 0, .16*sin(1.76*x+j)+.067*sin(3.6*x+2*j)-.32*j)
                for x in [i*.1-14 for i in range(281)]]
        crease('Swell', edge+[(14, 0, 5), (-14, 0, 5)], col, root, .2)
        line('Foam', edge, .045, aqua if j%2 else cream, root)
        for t in sh.frames(4):
            z = height(t) if callable(height) else height
            sh.key(root, t, location=(sin(t*.7+j)*.64, y, z-.12*y+.06*cos(2*t+j)))
    if not fish:
        return
    for i in range(20):
        x = rng.uniform(-6.5, 8)
        z = height+rng.uniform(.08, .68)
        y = rng.uniform(.2, 2)
        fin = prop('Minnow', (x, y, z), rng.uniform(.14, .32))
        mat = (gold, copper, pearl, sea)[i%4]
        shape('Body', (0, 0, 0), (1, .29, .38), mat, fin)
        shape('Bead', (-.52, -.245, .059), size(.088), dark, fin)
        crease('Fork', [(.65, 0, 0), (1.48, 0, .43), (1.29, 0, 0), (1.48, 0, -.43)],
               mat, fin, .085)
        for t in sh.frames(2):
            sh.key(fin, t, location=(x-.67*t, y, z+.097*sin(2*t+i)-.12*y),
                   rotation_euler=(0, .14*cos(i+3*t), .37*sin(i+5*t)))
