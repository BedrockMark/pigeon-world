"""The miniature roof garden, lantern-lit city, moon and ocean of clouds."""
from math import sin, cos, pi, tau
from random import Random
import bpy
from mathutils import Vector

from film import s, cam, rgb, group, light, stone, paint
from tide_art import (brass, shape, clay, pigment, pose, line, loft, mesh_object,
                      noise, oval, relief, twinkle)


def lighting():
    # Carry one overhead key, a cool edge and a bounce card through the camera lift.
    s.world.color = (.103, .145, .26)
    for obj in list(s.objects):
        if obj.type == 'LIGHT' and obj.data.type == 'AREA':
            bpy.data.objects.remove(obj, do_unlink=True)
    for name, at, target, power, color, size in [
            ('Moon • softbox', (-7, -5, 7.8), (0, 0, 0), 1810, 'ffdfb5', 3.5),
            ('Blue edge', (5, 2.2, 4.4), (0, 0, 0), 920, '87ceff', 3.1),
            ('Bounce', (0, -5, -.4), (0, 0, 0), 67, 'cfcbff', 4.5),
            ('Sky rake', (-3.3, 7.45, -4.9), (0, 10, -1), 410, 'ffe0ce', 2.8)]:
        obj = light('AREA', at, power, color, size)
        obj.name = name
        obj.rotation_euler = (Vector(target)-obj.location).to_track_quat('-Z', 'Y').to_euler()
        obj.location.z -= 5.55
        lift = obj.constraints.new('COPY_LOCATION')
        lift.target, lift.use_offset = cam, True
        lift.use_x = lift.use_y = False


def paper(code, glow=.14):
    """Dyed pulp in local coordinates, including small flecks and larger creases."""
    mat = paint(code, glow, .91)
    mat.name = 'Sugar paper • ' + code
    mat.cycles.emission_sampling = 'NONE'
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    p = nodes['Principled BSDF']
    local = nodes.new('ShaderNodeTexCoord').outputs['Object']
    pulp = noise(mat, 45, 2.4, local)
    flecks = nodes.new('ShaderNodeValToRGB')
    for stop, v, mult in zip(flecks.color_ramp.elements, (.28, .72), (.67, 1.33)):
        stop.position = v
        stop.color = tuple(c*mult for c in rgb(code)[:3])+(1,)
    links.new(pulp, flecks.inputs[0])
    for channel in ('Base Color', 'Emission Color'):
        links.new(flecks.outputs[0], p.inputs[channel])
    folds = relief(mat, noise(mat, 2.6, 3, local), .054, .61)
    links.new(relief(mat, pulp, .01, .44, folds), p.inputs['Normal'])
    return mat


def card(name, outline, depth, mat, parent=None, thickness=.045):
    # Cut a front face in the XZ plane. A narrow edge catches the raking light.
    verts = [(x, depth, z) for x, z in outline]
    obj = mesh_object(name, verts, [tuple(reversed(range(len(verts))))], mat, parent, False)
    edge = obj.modifiers.new('Card stock', 'SOLIDIFY')
    edge.thickness = thickness
    bevel = obj.modifiers.new('Scissor edge', 'BEVEL')
    bevel.width, bevel.segments = min(.012, thickness*.24), 2
    return obj


def sky():
    bpy.data.objects['Sky'].hide_render = True
    rng = Random(193)
    # Heights are measured in the plane through Pip, accounting for the camera tilt.
    sheets = [(24, '113960'), (15.1, '135278'), (13.6, '164267'), (11.7, '172d59'),
              (8.8, '272961'), (6.9, '38336d'), (5.3, '383667'), (3.52, '523672'),
              (2.86, '7f477a'), (2.3, 'b95c7b'), (1.85, 'ee836a'), (1.38, 'ffbf79')]
    for i, (level, color) in enumerate(sheets):
        y = 11.85-i*.22
        outline = [(-13, -4)]
        for k in range(521):
            x = k/20-13
            swell = .56*sin(.81*x+i*1.72)+.26*cos(1.43*x+.96*i)+.14*sin(.47*x-2*i)
            z = level-.154*y + min(.98, level*.16)*swell
            outline.append((x, z+.017*sin(5*x+i)+rng.uniform(-.013, .013)))
        outline.append((13, -4))
        card('Sky', outline, y, paper(color, .25), thickness=.054)


def suspension(parent, x, z, wire, metal, *, y=0, length=4, radius=.008, pin=True):
    """A brass eyelet and a thread tied to it. Gravity keeps the thread vertical."""
    eye = (x, y, z)
    oval('Eyelet', eye, (.044, 0, 0), (0, 0, .052), .012, metal, parent)
    path = [(0, -.012, .03), (.004, .005, .085), (0, 0, .14), (0, 0, length)]
    cord = line('Suspension', path, radius, wire, parent)
    cord.location = eye
    level = cord.constraints.new('LIMIT_ROTATION')
    level.use_limit_x = level.use_limit_y = level.use_limit_z = True
    for i in range(3):
        shape('Knot', (0, 0, .075+.014*i), (.017, .018, .013), wire, cord)
    if pin:
        shape('Pin', (0, 0, length), (.04, .04, .04), metal, cord)
    return cord


def foil_star(parent, at, size, metal):
    # Fold each ray along its center. Alternating facets catch the light as it turns.
    points = [(0, -.28, 0)]
    for j in range(10):
        r = 1 if j%2 == 0 else .47
        points.append((r*sin(j*pi/5), 0 if j%2 == 0 else -.08, r*cos(j*pi/5)))
    obj = mesh_object('Gilt star', points, [(0, 1+(i+1)%10, 1+i) for i in range(10)],
                      metal, parent, False)
    obj.location, obj.scale = at, (size,)*3
    obj.modifiers.new('Folded foil', 'SOLIDIFY').thickness = .062
    return obj


def heavens(rng, wire, metal):
    moon = bpy.data.objects['Moon']
    halo = group('Moon', (-2.73, 5.84, 1.36))
    moon.parent, moon.location = halo, (0, 0, 0)
    moon.scale = (.498, .092, .498)
    moon.data.materials[0] = paper('ffcf81', 1.93)
    crater = paper('ed9850', 1.03)
    for dx, dz, r in [(-.24, .18, .112), (-.086, .3, .042), (-.24, -.19, .049),
                      (.27, -.13, .112), (.12, -.23, .062), (.26, .19, .046)]:
        shape('Crater', (dx, -.079, dz), (r, .013, r), crater, halo)
    for r, w in [(.49, .024), (.55, .008)]:
        oval('Lunar halo', (0, 0, 0), (r, 0, 0), (0, 0, r), w, metal, halo)
    suspension(halo, 0, .564, wire, metal, length=2.34, radius=.011)
    for side in (-1, 1):
        shape('Spacer', (.52*side, 0, 0), (.034, .023, .023), metal, halo)

    for i, (x, z, scale) in enumerate([
            (2.12, 1.73, .235), (2.88, 1.32, .145), (-3.49, 1.05, .152),
            (-1.15, 3.98, .186), (2.82, 6.98, .248), (-6.73, 11.84, .21),
            (4.14, 12.51, .25)]):
        pendant = group('Pin', (x, 6.6, z))
        foil_star(pendant, (0, 0, -scale), scale, metal)
        suspension(pendant, 0, .014, wire, metal, length=2.2+.31*(i%3), radius=.008)
        for j in range(41):
            pose(pendant, j*1.5, rotation_euler=(0, .145*sin(2.4*j+i), .36*cos(j*2.65+i)))
    starlight = [paint(code, 1.65) for code in ['ffd997','c1dbff','94abed']]
    for j in range(308):
        x, z = rng.uniform(-10.4, 10.4), rng.uniform(1.84, 18.3)
        r = .011+.018*rng.random()**3
        shape('Dust', (x, rng.uniform(7, 9), z), (r,)*3, rng.choice(starlight))
    for j in range(53):
        p = (rng.uniform(-9, 9), 8, rng.uniform(.4, 17.4))
        r = rng.uniform(.035, .105)
        ray = twinkle('Twilight', p, r, rng.choice(starlight))
        for i in range(19):
            t = i*3.5
            pose(ray, t, scale=(r*(.73+.48*sin(i*1.93+4.54*j)),)*3)
    cord = paint('9189ce', .39)
    for points in [[(-5.9, 11.8), (-4.8, 12.2), (-4.42, 11.84), (-3.56, 12.9), (-3.06, 12.49)],
                   [(1.8, 5.4), (2.5, 5.94), (3.4, 5.71), (3.01, 4.97), (1.8, 5.4), (1.55, 4.8)],
                   [(4.39, 13.17), (5.01, 14.16), (6.4, 13.51), (6.96, 14.24), (7.94, 14.4)]]:
        points = [(x, 8, z) for x, z in points]
        line('Constellation', points, .008, cord)
        for p in points:
            twinkle('Pin', p, .096, starlight[1])


def cloud_edge(rng):
    # Trace a scalloped silhouette from left to right, then return along the base.
    edge = []
    for i, (start, end, h) in enumerate([(-1.92, -1.17, .39), (-1.27, -.56, .74),
                                        (-.74, .64, 1.06), (.53, 1.27, .63), (1.12, 1.92, .39)]):
        peak = h*rng.uniform(.87, 1.15)
        for k in range(31):
            a = pi*k/30
            x = start+(end-start)*(.5-.5*cos(a))
            z = peak*sin(a)+.04*sin(4*x)
            if (i == 0 or k >= 7) and (i == 4 or k <= 23):
                edge.append((x, z+rng.uniform(-.007, .007)))
    for k in range(1, 64):
        a = pi*k/64
        edge.append((1.92*cos(a), -.33*sin(a)+.04*sin(7.68*cos(a))))
    return edge


def clouds(rng, wire, metal):
    pearl, lilac, plum = [paper(code) for code in ('fff1e5', 'c7bde5', '8e81bf')]
    curl = paint('ffe2ae', .28)
    for i, (x, z, size) in enumerate([
            (-4.72, 4.29, 1.06), (4.2, 4.6, 1.25), (-2.5, 6.3, .54),
            (-7.4, 9.1, 1.39), (7.85, 11.23, .94), (-3.75, 12.66, .76),
            (1.6, 18.45, 1.28), (-7, 14.85, 1.1), (1.04, 5.76, .81),
            (6.2, 7.25, 1.41), (-.82, 3.44, .29), (5.16, 2.92, .42)]):
        cloud = group('Drift', (x, 5, z))
        cloud.scale = (size,)*3
        edge = cloud_edge(rng)
        card('Billow', edge, 0, pearl, cloud, .085)
        for j, mat in enumerate([lilac, plum]):
            scallops = [(u*(1-.064*j), v*(.57-.2*j)-.18-.15*j) for u, v in edge]
            card('Fold', scallops, -.095*(1+j), mat, cloud, .07)
        for dx, width in [(-1.16, .115), (.15, .19), (1.29, .112)]:
            spiral = []
            for k in range(51):
                a, r = k*.16, width*(.12+k*.021)
                spiral.append((dx+r*cos(a), -.212, -.224+r*sin(a)))
            line('Filigree', spiral, .013, curl, cloud)
        for u in ((-.9, .9) if i in (0, 1, 3, 4, 5, 7, 9) else ()):
            h = max(v for a, v in edge if abs(a-u) < .08)
            suspension(cloud, u, h-.064, wire, metal, y=-.024, length=2.35/size, radius=.007/size)
        if i in (0, 1, 3, 5, 7):
            for j in (-1, 0, 1):
                d = .93 if j else 1.28
                line('Mobile', [(.72*j, 0, -.28), (.72*j, 0, -d)], .008, wire, cloud)
                foil_star(cloud, (.72*j, 0, -d), .148, metal)
        for t in range(0, 61, 4):
            pose(cloud, t, location=(x+.74*sin(.14*t+i), 5, z+.14*sin(.33*t+i)),
                 rotation_euler=(0, .029*sin(.49*t+i), .104*cos(.57*t+i)))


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
    wire, metal = paint('be986e', .044), brass()
    heavens(rng, wire, metal)
    clouds(rng, wire, metal)
    roofline(rng)
    garden(rng)
