"""The miniature roof garden, lantern-lit city, moon and ocean of clouds."""
from math import sin, cos, pi, tau
from random import Random
import bpy
from mathutils import Vector

from film import s, ramp, rgb, group, light, stone, paint
from tide_art import (shape, clay, pigment, pose, line,
                      loft, mesh_object, oval, twinkle)


def sky():
    back = bpy.data.objects['Sky']
    back.scale.x, back.scale.z = 13, 13
    back.location.z = 10.1
    mat = back.data.materials[0]
    # The distant set is self-lit. Light the actors independently.
    tree = mat.node_tree
    mat.cycles.emission_sampling = 'NONE'
    stops = ramp.color_ramp.elements
    for el in list(stops):
        el.position *= 5.3/26
    for h, code in [(4, '201b56'), (8, '25205b'), (11, '10214f'), (16, '092d57'), (22, '081134')]:
        stops.new((h+2.9)/26).color = rgb(code)
    nodes, links = tree.nodes, tree.links

    def math_node(op, a, b):
        node = nodes.new('ShaderNodeMath')
        node.operation = op
        for i, value in enumerate([a, b]):
            if isinstance(value, (float, int)):
                node.inputs[i].default_value = value
            else:
                links.new(value, node.inputs[i])
        return node.outputs[0]

    # Sinuous layers of color run behind the clouds, with finer vertical folds.
    separate = next(n for n in nodes if n.type == 'SEPXYZ')
    x, _, z = separate.outputs
    drift = nodes.new('ShaderNodeValue').outputs[0]
    for t, amount in [(0, 0), (30, 1.9), (60, 3.4)]:
        pose(drift, t, default_value=amount)
    xphase = math_node('ADD', math_node('MULTIPLY', x, 16), drift)
    swell = math_node('SINE', xphase, 0)
    folds = math_node('SINE', math_node('MULTIPLY', xphase, 2.46), 0)
    wave = math_node('ADD', math_node('MULTIPLY', swell, .065), math_node('MULTIPLY', folds, .013))
    height = math_node('ADD', z, wave)
    curtains = nodes.new('ShaderNodeValToRGB')
    colors = curtains.color_ramp.elements
    colors[0].color = colors[1].color = (0, 0, 0, 1)
    for at, color in [(.25, '000000'), (.37, '241944'), (.408, '40346c'), (.412, '3d316a'),
                      (.49, '000000'), (.524, '000000'), (.56, '14566f'), (.595, '126e83'),
                      (.598, '0a485f'), (.62, '175d71'), (.76, '000000')]:
        colors.new(at).color = rgb(color)
    links.new(height, curtains.inputs[0])
    noise = nodes.new('ShaderNodeTexNoise')
    scale = nodes.new('ShaderNodeVectorMath')
    scale.operation = 'MULTIPLY'
    scale.inputs[1].default_value = (87, 1, 4)
    links.new(separate.inputs[0].links[0].from_socket, scale.inputs[0])
    links.new(scale.outputs[0], noise.inputs[0])
    noise.inputs['Scale'].default_value = 1
    noise.inputs['Detail'].default_value = 2
    combine = nodes.new('ShaderNodeMixRGB')
    combine.blend_type = 'ADD'
    links.new(noise.outputs['Fac'], combine.inputs[0])
    links.new(ramp.outputs[0], combine.inputs[1])
    links.new(curtains.outputs[0], combine.inputs[2])
    links.new(combine.outputs[0], nodes['Principled BSDF'].inputs['Emission Color'])


def lighting():
    s.world.color = (.28, .35, .61)
    for obj in list(s.objects):
        if obj.type == 'LIGHT' and obj.data.type == 'AREA':
            other = obj.copy()
            other.data = obj.data.copy()
            s.collection.objects.link(other)
            other.location.z += 10
            if obj.location.y > 0:
                other.data.color = rgb('ffc7b3')[:3]
                other.location.y = 2.4
    for at, target, power, color, size in [
            ((-4, 2, 3.6), (-.5, 0, 1.4), 230, 'b3e4ff', 2.6),
            ((-1, -5, 3.1), (0, 0, 1.5), 115, 'ffdee5', 4),
            ((3, -5, 9), (2, 0, 10), 170, '85c7ff', 5),
            ((-3, 2, 13), (-1, 0, 10), 430, '8aeaff', 4),
            ((0, -3, 7), (0, 0, 6), 98, 'ffd5bc', 4)]:
        obj = light('AREA', at, power, color, size)
        obj.rotation_euler = (Vector(target)-obj.location).to_track_quat('-Z', 'Y').to_euler()


def heavens(rng):
    moon = bpy.data.objects['Moon']
    moon.location = (-2.34, 10, .73)
    moon.scale = (.516, .085, .516)
    moon.data.materials[0] = paint('ffdd99', 2.65)
    crater, rim = paint('ffbc79', 1.74), paint('ffd196', 1.52)
    for dx, dz, r in [(-.24, .18, .112), (-.086, .3, .042), (-.24, -.19, .049),
                      (.27, -.13, .112), (.12, -.23, .062), (.26, .19, .046)]:
        shape('Crater', (-2.34+dx, 9.923, .73+dz), (r, .016, r), crater)
    oval('Lunar halo', (-2.34, 10, .73), (.568, 0, 0), (0, 0, .568), .0045, rim)
    starlight = [paint(code, 2.3) for code in ['ffd997','c1dbff','94abed']]
    for j in range(548):
        x, z = rng.uniform(-10.4, 10.4), rng.uniform(1.84, 18.3)
        r = .007+.022*rng.random()**3
        shape('Dust', (x, rng.uniform(7, 9), z), (r,)*3, rng.choice(starlight))
    for j in range(69):
        p = (rng.uniform(-9, 9), 8, rng.uniform(.4, 17.4))
        r = rng.uniform(.035, .105)
        ray = twinkle('Twilight', p, r, rng.choice(starlight))
        for i in range(19):
            t = i*3.5
            pose(ray, t, scale=(r*(.73+.48*sin(i*1.93+4.54*j)),)*3)
    cord = paint('9189ce', .55)
    for points in [[(-5.9, 11.8), (-4.8, 12.2), (-4.42, 11.84), (-3.56, 12.9), (-3.06, 12.49)],
                   [(1.8, 5.4), (2.5, 5.94), (3.4, 5.71), (3.01, 4.97), (1.8, 5.4), (1.55, 4.8)],
                   [(4.39, 13.17), (5.01, 14.16), (6.4, 13.51), (6.96, 14.24), (7.94, 14.4)]]:
        points = [(x, 8, z) for x, z in points]
        line('Constellation', points, .008, cord)
        for p in points:
            twinkle('Pin', p, .096, starlight[1])


def clouds(rng):
    pearl, lilac, plum = [pigment(code, grain=42, depth=.009) for code in
                           ('ddc5ef', 'a79cdb', '786bbc')]
    curl, glow = paint('ffddcd', .34), paint('ffc577', 2)
    for i, (x, z, size) in enumerate([
            (-4.3, 3.55, 1.06), (4.2, 4.6, 1.25), (-2.5, 6.3, .54),
            (-7.4, 9.1, 1.39), (6.49, 10.8, .94), (-3.75, 12.66, .76),
            (1.6, 16.9, 1.28), (-7, 14.85, 1.1), (1.04, 5.76, .81),
            (6.2, 7.25, 1.41), (-.82, 3.04, .29), (5.16, 2.92, .42)]):
        cloud = group('Drift', (x, 6, z))
        cloud.scale = (size,)*3
        shape('Indigo base', (0, .15, -.142), (1.76, .48, .253), plum, cloud)
        shape('Billow', (-.13, -.086, -.039), (1.91, .51, .268), lilac, cloud)
        for j in range(-3, 4):
            r = rng.uniform(.71, .93)-.17*abs(j)
            shape('Puff', (.472*j, 0, r*.44), (.588, .48, r*.8), pearl, cloud)
        for j in range(-2, 3):
            r = rng.uniform(.34, .55)
            shape('Roll', (.574*j+.11, -.35, .045), (r*1.23, .382, r*.65), lilac, cloud)
        for dx, width in ([(-1.12, .14), (.22, .216), (1.36, .122)] if i in (0, 1, 3, 7) else []):
            spiral = []
            for k in range(51):
                a, r = k*.16, width*(.12+k*.021)
                spiral.append((dx+r*cos(a), -.797, .037+r*sin(a)))
            line('Filigree', spiral, .016, curl, cloud)
        for j in (-1, 1):
            shape('Wisp', (j*1.88, 0, -.29), (.39, .214, .128), lilac, cloud)
        if i in (0, 1, 3, 5, 7):
            for j in (-1, 0, 1):
                d = .72 if j else 1.11
                line('Mobile', [(.72*j, 0, -.23), (.72*j, 0, -d)], .008, curl, cloud)
                twinkle('Raindrop', (.72*j, 0, -d), .133, glow, cloud)
        for t in range(0, 61, 4):
            pose(cloud, t, location=(x+1.19*sin(.14*t+i), 6, z+.22*sin(.33*t+i)))


def roofline(rng):
    # Fit gables to the close row of towers built for Little Dipper.
    tiles = [paint(code, .32) for code in ['442d60', '593774', '36346b']]
    wall, edging = paint('754669', .33), paint('b06f87', .44)
    pane, lit = paint('ffa452', 1.42), paint('ffb55b', 3.25)
    iron = paint('423257', .23)
    for obj in list(s.objects):
        if obj.name.startswith('Vent') and obj.location.y < 5:
            obj.hide_render = True
        if not obj.name.startswith('Tower') or obj.location.y > 5:
            continue
        x, y, z = obj.location
        z += 2
        h = rng.uniform(.176, .48)
        tile = rng.choice(tiles)
        a, b, c = (x-.35, y-.37, z), (x+.35, y-.37, z), (x, y-.37, z+h)
        mesh_object('Gable', [a, b, c], [(0, 1, 2)], wall, smooth=False)
        for p in (a, b):
            mesh_object('Slates', [p, c, (x, y+.4, z+h), (p[0], y+.4, z)],
                        [(0, 1, 2, 3)], tile, smooth=False)
            line('Eave', [p, c], .027, tile)
        line('Cornice', [a, b], .02, edging)
        center = (x, y-.388, z+h*.375)
        shape('Dormer', center, (.065, .015, .065), pane)
        oval('Window frame', center, (.069, 0, 0), (0, 0, .069), .012, iron)
        line('Mullion', [(x, y-.41, center[2]+i*.062) for i in (-1, 1)], .009, iron)
        if rng.random() < .73:
            pipe = [(x+.194, y, z+h*.32), (x+.194, y, z+h+.027)]
            line('Chimney', pipe, .062, tile)
            line('Cap', [pipe[1], (x+.194, y, z+h+.068)], .08, edging)
    for start, end, h in [(-5.4, -.46, 1.17), (-.46, 4.4, 1.17)]:
        wire = [(start+(end-start)*i/48, 2.84, h-.695*sin(pi*i/48)) for i in range(49)]
        line('Festoon', wire, .012, iron)
        for x, y, z in wire[1::3]:
            shape('Socket', (x, y, z-.017), (.023, .022, .039), iron)
            shape('Fairy light', (x, y, z-.077), (.04, .04, .053), lit)
    line('Light pole', [(-.46, 2.84, -.46), (-.46, 2.84, 1.21)], .024, iron)


def garden(rng):
    clay(stone, grain=105, depth=.012, variation=.22)
    pots = [pigment('b84545'), pigment('20888a')]
    bands, soil = paint('ffb869'), paint('592b3b')
    leaves = [pigment(code, grain=27, depth=.002) for code in ['307274', '589c7c', '85b973']]
    petals = [paint(code) for code in ['ff985d', 'ff6380', 'ffcf69']]
    pollen = paint('ffad29', .31)
    for i, (x, y, scale) in enumerate([(-2.96, -.41, 1.02), (2.36, -.34, .82), (2.99, .12, 1.35)]):
        pot = group('Window garden', (x, y, 0))
        pot.scale = (scale,)*3
        rings = [[(r*cos(j*tau/40), r*sin(j*tau/40), z) for j in range(40)]
                 for r, z in [(.192, 0), (.214, .025), (.267, .32), (.283, .33),
                              (.291, .404), (.28, .42)]]
        loft('Planter', rings, pots[i%2], pot)
        oval('Glaze', (0, 0, .268), (.261, 0, 0), (0, .261, 0), .016, bands, pot)
        shape('Soil', (0, 0, .42), (.26, .26, .039), soil, pot)
        for j in range(13):
            a = j*2.4
            leaf = shape('Leaf', (.214*cos(a), .214*sin(a), rng.uniform(.43, .62)),
                         (.075, .043, .243), rng.choice(leaves), pot,
                         (0, rng.uniform(.47, 1.52), a))
            leaf.scale.z *= rng.uniform(.8, 1.26)
        for j in range(-1, 2):
            top = Vector((.263*j, -.053, 1.02-.163*abs(j)+rng.uniform(-.073, .073)))
            line('Stem', [(0, 0, .401), (top.x*.42, 0, .72), top], .016, leaves[0], pot)
            for k in range(6):
                a = tau*k/6
                shape('Petal', top+Vector((.072*sin(a), 0, .072*cos(a))), (.048, .032, .079),
                      petals[(j+i)%3], pot, (0, a, 0))
            shape('Pollen', top+Vector((0, -.033, 0)), (.055, .038, .055), pollen, pot)
        for j in range(18):
            r = rng.uniform(.02, .07)
            shape('Moss', (x+rng.uniform(-.72, .72), rng.uniform(.19, .85), 0),
                  (r, r, .66*r), rng.choice(leaves))


def build_set():
    rng = Random(73)
    sky()
    lighting()
    heavens(rng)
    clouds(rng)
    roofline(rng)
    garden(rng)
