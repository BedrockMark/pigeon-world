"""Practical effects and hero props used in several miniature sets."""
from math import sin, cos, pi, tau, exp
from functools import lru_cache

from stage import (size, prop, shape, line, ring, box, turn, mesh_object, pigment,
                   gold, red, wood, dark, teal, cream, pearl, luminous,
                   bulb, twinkle, instance, library, ease, pulse)
from harbor import row, tower, boat, rims, crease, lining

water = pigment('218d91', depth=.004)
surface = water.node_tree.nodes['Principled BSDF']
surface.inputs['Coat Weight'].default_value = .85
surface.inputs['Coat Roughness'].default_value = .098
glass = luminous('36c9da', .43).copy()
surface = glass.node_tree.nodes['Principled BSDF']
surface.inputs['Metallic'].default_value = .43
surface.inputs['Roughness'].default_value = .096
surface.inputs['Coat Weight'].default_value = .7


@lru_cache(None)
def conch():
    """An expanding coiled tube with ridged whorls and a flared glazed lip."""
    with library('The last shell') as col:
        apricot = pigment('f39457', depth=.006, grain=51, prints=5)
        blush = pigment('df5437', depth=.004)
        ivory = pigment('ffdb9f', depth=.006)
        def point(u, a, inner=0):
            r = exp(-u*.115)
            k = .573*r*(1+.21*exp(-u*7)+.04*cos(21*a+u*.4)+.031*sin(14*u)-inner)
            x = -.58+1.94*(1-exp(-.09*u))
            b = u+.22
            return (x+k*cos(a), (.48*r+k*sin(a))*sin(b), (.48*r+k*sin(a))*cos(b))

        n, m = 352, 126
        verts = [point(i*8*pi/n, k*tau/m) for i in range(n+1) for k in range(m)]
        faces = []
        for i in range(n):
            for j in range(m):
                a, b = m*i+j, m*i+(j+1)%m
                faces.append((a, a+m, b+m, b))
        obj = mesh_object('Nacre', verts, faces, ivory)
        obj.data.materials.append(apricot)
        obj.data.materials.append(blush)
        for f in obj.data.polygons:
            i, j = divmod(f.index, m)
            f.material_index = 2 if (i+3*j//16)%41 < 2 else int((i+j//9)%19 < 8)
        # Inset a warm, dark throat. Leave the last turn open to the viewer.
        for k, mat in enumerate([ivory, apricot, blush, wood, dark]):
            a, b = k*.126, (k+1)*.126
            verts = [point(u, j*tau/m, .08+.21*u) for u in (a, b) for j in range(m)]
            mesh_object('Lining', verts, [(j, (j+1)%m, (j+1)%m+m, j+m)
                                         for j in range(m)], mat)
        line('Rolled shell edge', [point(0, j*tau/m, .04) for j in range(m)], .052, ivory,
             closed=True)
        mesh_object('Throat', [point(.622, j*tau/m, .1) for j in range(m)],
                    [tuple(range(m))], dark)
    return col


def shell(at, scale, parent=None):
    return instance(conch(), at, scale, parent, (.31, -.26, .45))


def sill(sh, height=-1.53, night=False):
    row(sh, 5.2, -1.43, .97)
    tower(sh, (2.78, 5.23, .06), .73, 6)
    for side in (-1, 1):
        x = 4.27*side
        box('Oak jamb', (x, 1.92, 1), (.58, .51, 4), wood, radius=.067)
        box('Lacquer', (x-.57*side, 1.69, 1), (.091, .28, 4), teal)
        line('Brass edge', [(x-.51*side, 1.32, z) for z in (-2, 5)], .037, gold)
        for j in range(8):
            z = j*.583-1.11
            box('Drawer', (x+.06*side, 1.35, z), (.424, .144, .268), wood)
            box('Label holder', (x+.06*side, 1.191, z+.068), (.21, .027, .082), gold)
            box('Card', (x+.06*side, 1.163, z+.068), (.179, .008, .057), cream, radius=.01)
            shape('Pull', (x+.06*side, 1.14, z-.123), (.067, .066, .058), gold)
    for j in range(5):
        box('Walnut board', (0, 1.8-j*.91, height-.157), (6.9, .456, .157),
            wood if j%2 else pigment('a95734', depth=.013), radius=.044)
    box('Apron', (0, -2.19, height-.55), (6.9, .11, .39), teal)
    box('Lip', (0, -2.29, height-.22), (6.9, .043, .048), gold)
    for i, color in enumerate((cream, red, cream, teal, cream)):
        box('Parcel', (3.24, .66, height+.055+i*.099), (.58, .42, .048),
            color, radius=.026, rot=(0, 0, .25*sin(i*17)))
    bulb((-2.51, .48, .34), 65 if night else 35, .91)


def bell(sh, x, y, z, scale, strikes=()):
    root = prop('Wind chime', (x, y, z), scale)
    line('Twine', [(0, 0, .56), (0, 0, 6)], .019, dark, root)
    ring((0, 0, .55), .104, .033, gold, root, True)
    turn('Bell', [(-.34, .535), (-.29, .53), (-.23, .44), (.13, .379), (.32, .291),
                  (.4, .14), (.411, .035)], gold, root)
    ring((0, 0, -.302), .514, .041, gold, root)
    twinkle('Bell star', (0, -.433, .037), .186, red, root)
    striker = prop('Clapper', (0, 0, -.25), parent=root)
    line('String', [(0, 0, 0), (0, 0, -.97)], .019, dark, striker)
    shape('Tongue', (0, 0, -.187), size(.103), gold, striker)
    box('Prayer', (0, 0, -1.08), (.155, .019, .33), red, striker, .018)
    twinkle('Lucky star', (0, -.025, -1.03), .116, pearl, striker)
    for t in sh.frames(2):
        strike = sum(pulse(t, c, .32) for c in strikes)
        sh.key(root, t, rotation_euler=(0, .051*cos(t*4)+.18*strike, 0))
        sh.key(striker, t, rotation_euler=(0, .29*sin(t*4)+.53*strike, .33*cos(t*3)))


def music(sh, start, end, source, dest, color=0, count=22):
    """Tiny star pins trace the sound as the paper catches it."""
    for i in range(count):
        obj = twinkle('Echo', source, 0, rims[color])
        r = sh.rand.uniform(.035, .101)
        for j in range(13):
            t = start+(end-start)*(.45*i/count+.55*j/12)
            u = ease(j/12)
            a = sin(pi*u)
            point = [x+(y-x)*u for x, y in zip(source, dest)]
            point[0] += .36*a*sin(7*u+i*.57)
            point[1] -= .39*a
            point[2] += .41*a*cos(4*u+i*.38)
            sh.key(obj, t, location=point, rotation_euler=(0, 5*u, 0), scale=size(r*a))


def fold(sh, color, at, r, start, finish, dest, rise, end, reverse=False):
    """Alternating valley and mountain folds turn the listening paper into a boat."""
    base = prop('Fold', at, r)
    root = prop('Paper', (0, 0, 0), parent=base)
    mail = boat(color, (0, 0, 0), parent=base)
    flaps = []
    for side in (-1, 1):
        flap = prop('Hinge', (0, 0, .024), parent=root)
        crease('Paper', [(-1, 0, 0), (1, 0, 0), (1, side*.641, 0), (-1, side*.641, 0)],
               lining, flap)
        line('Dyed edge', [(-1, side*.626, .012), (1, side*.626, .012)], .019, rims[color], flap)
        for edge in (-1, 1):
            line('Diagonal', [(edge, 0, .019), (edge*.4, side*.626, .019)], .009, gold, flap)
        flaps.append((side, flap))
    light = bulb(at, 0, .51, ['ffba38', 'ff7034', '44ffed', '72ceff'][color])
    for t in sh.frames():
        f = ease(t, start, finish)
        u = ease(t, rise, end)
        a = 1-f if reverse else f
        pos = [x+(y-x)*u for x, y in zip(at, dest)]
        pos[2] += .088*u*sin(4*t)
        sh.key(base, t, location=pos, rotation_euler=(.11*u, .19*u*sin(3*t)-.11*u, .23*cos(t)*u))
        sh.key(light, t, location=(pos[0], pos[1]-.28, pos[2]+.51))
        sh.key(light.data, t, energy=25*r*r*(.3+.66*sin(pi*f)+.51*a))
        for side, flap in flaps:
            sh.key(flap, t, rotation_euler=(side*1.26*ease(a, 0, .63), 0, 0))
        sh.key(root, t, scale=(1-ease(a, .62, .91), 1-ease(a, .45, .84), 1-ease(a, .44, .9)))
        sh.key(mail, t, scale=(ease(a, .33, .7), ease(a, .55, .94), ease(a, .45, 1)))
    return base
