"""Salt flats and the three ingredients of the wave."""
from math import cos, sin, tau, pi
from functools import lru_cache

from stage import (sky, prop, shape, size, line, loft, ring, box, turn, gold, wood, dark,
                   pearl, teal, copper, milk, sea, cream, red, aqua, pigment,
                   mesh_object, instance, library, ease, pulse)
from harbor import row, bunting, crease, paper
from props import water, glass, shell, music, fold
from puppets import bird

salt = pigment('f1ceb1', grain=114, depth=.043, variation=.23)
oak = pigment('854228', grain=56, depth=.021, prints=3)
rope = pigment('e8ae69', depth=.006)


def flats(sh, ground, count=95):
    box('Salt pan', (0, 0, ground-.15), (25, 15, .15), salt)
    for i in range(count):
        x, y = sh.rand.uniform(-9, 9), sh.rand.uniform(-2.51, 7)
        r = sh.rand.uniform(.03, .144)
        shape('Rock salt', (x, y, ground), (r*1.65, r*.91, r*.56),
              (milk, cream, copper)[i%3], rot=(.13, .12, x))
    for i in range(24):
        x, y = sh.rand.uniform(-11, 11), sh.rand.uniform(4.7, 9.5)
        r = sh.rand.uniform(1, 3.4)
        shape('Dune', (x, y, ground-.17), (r, r*.54, r*.32), salt)


def pile(x, y, ground, height):
    post = prop('Mooring', (x, y, ground), height)
    turn('Bollard', [(-.11, .22), (.88, .191), (.91, .217), (1, .221), (1.02, .19)],
         oak, post, uneven=.048)
    ring((0, 0, .933), .22, .023, copper, post)
    for i in range(4):
        ring((0, 0, .65+.071*i), .205, .041, rope, post)
    for i in range(7):
        x = -.146+.048*i
        line('Grain', [(x+.01*sin(j+i), -.198+2*x*x, j*.042) for j in range(15)],
             .006, wood, post)
    return post


def hull(parent, scale, portholes=7):
    cabin = prop('Sloop', (0, 0, 0), scale, parent)
    sections = []
    for i in range(49):
        x = (i-24)/24
        r = max(.02, 1-x*x)
        sections.append([(3*x, .81*r**.65*cos(a), .63*r**.4*sin(a)+.45*x*x)
                         for a in [j*tau/40 for j in range(40)]])
    obj = loft('Strakes', sections, red, cabin)
    obj.data.materials.append(teal)
    for face in obj.data.polygons:
        if face.index%40 > 20:
            face.material_index = 1
    for side in (-1, 1):
        for z, mat in [(.042, gold), (.33, cream), (.44, wood)]:
            pts = [(3*x, side*.81*(1-x*x)**.65*cos(z*1.46), z*(1-x*x)**.4+.45*x*x)
                   for x in [j/42 for j in range(-42, 43)]]
            line('Gunwale', pts, .043, mat, cabin)
    for j in range(portholes):
        x = (j-(portholes-1)/2)*.57
        at = (x, -.813*(1-(x/3)**2)**.65, .186+.046*x*x)
        ring(at, .095, .022, gold, cabin, True)
        shape('Porthole', at, (.097, .032, .097), dark, cabin)
    return cabin


def wreck():
    ship = prop('Stranded', (-1.14, 2.14, -1.48), 1.31, rot=(.075, -.086, -.33))
    deck = hull(ship, 1)
    box('Wheelhouse', (-1.3, 0, .812), (.705, .47, .412), milk, deck)
    box('Roof', (-1.3, 0, 1.22), (.793, .564, .063), teal, deck)
    for j in range(3):
        box('Pane', (-1.72+.4*j, -.487, .948), (.148, .031, .161), dark, deck)
    line('Mast', [(.25, 0, .42), (.25, 0, 3.44)], .053, wood, deck)
    line('Yard', [(-.59, 0, 2.59), (1.46, 0, 2.59)], .044, wood, deck)
    for x in (-2.77, 2.74):
        line('Stay', [(.25, 0, 3.33), (x, 0, .55)], .015, rope, deck)
    for j in range(2):
        x0, x1 = [(.34, 1.36), (-.54, .17)][j]
        verts = []
        for k in range(17):
            v = k/16
            z = 2.55-v*1.54
            for i in range(13):
                u = i/12
                verts.append((x0+(x1-x0)*u+v*.25, -.19*sin(v*pi)+.07*sin(u*19+v),
                              z+.084*sin(8*u)*v+.087*v*sin(i*5)))
        mesh_object('Salt-stiff canvas', verts, [(i, i+13, i+14, i+1)
                    for i in range(16*13) if i%13 != 12], cream, deck)
    crease('Wind pennant', [(.25, 0, 3.32), (1.32, 0, 3.17), (.25, 0, 3.02)], red, deck)
    shape('Truck', (.25, 0, 3.44), size(.083), gold, deck)


def port(sh):
    sh.camera((-1.77, .36, 13.48), (1.42, -.58, 9.83), .142, focus=.41)
    sky(sh, 'day', (3.11, 1.06, .78), pitch=.142)
    flats(sh, -2.16, 197)
    wreck()
    for i in range(4):
        pile(i*2.22-6.72, -1.57+.22*i, -2.16, .87+.22*sin(i*6.6))
    shell((4.02, -.29, -1.773), .51)
    for t in sh.frames():
        u = ease(t, .05, 8.9)
        v = ease(t, 6.4, 8.3)
        x = -7.3+9.23*u
        z = 1.43-3.59*u+.32*(1-v)*sin(2.08*t)
        bird(sh, t, x, z, .69+.26*v, fly=1-v, turn=1.12-.35*v,
             lean=.25*(1-v)+.19*pulse(t, 8.35, .36), look=(1, -.51),
             squash=-.14*pulse(t, 8.32, .34), blinks=(2.3, 5.11, 8.34))


def listen(sh):
    sh.camera((0, -.23, 7.53), (.26, -.33, 5.99), .18, focus=-.42, aperture=.34)
    sky(sh, 'day', pitch=.18)
    flats(sh, -1.61)
    pile(-3.17, 1.36, -1.61, 2.12)
    pile(3.35, 2.7, -1.61, 1.53)
    line('Hawser', [(-3.17+6.52*i/52, 1.36+1.34*i/52, .028-.48*i/52-.56*sin(i*pi/52))
                    for i in range(53)], .065, rope)
    conch = shell((1.74, -.58, -.68), 1.18)
    for t in sh.frames():
        u = ease(t, .44, 2.54)-ease(t, 5.42, 7.29)
        sleep = ease(t, 2.07, 2.61)-ease(t, 4.84, 5.34)
        sh.key(conch, t, location=(1.74-.28*u, -.58-.058*u, -.68+.21*u),
               rotation_euler=(.31+.16*u, -.26+.53*u, .45+.12*u))
        bird(sh, t, -1.09, -1.61, 1.31, turn=.826, lean=.095+.31*u,
             roll=.11+.23*u, reach=u, cup=1, look=(.91, -.44-.36*u),
             sleep=sleep, blinks=(.68, 5.56, 7.25), wind=.19,
             surprise=.68*ease(t, 5.25, 6.8))


@lru_cache(None)
def rush(n):
    with library(f'Bulrush {n}') as col:
        mat = pigment(['579354', '9ca440', '367952'][n])
        straw = pigment(['ce702e', 'e99838', 'be5325'][n], grain=71, depth=.011)
        line('Stem', [(.153*u*u, 0, u) for u in [j/16 for j in range(17)]], .009, mat)
        for side in (-1, 1):
            leaf = []
            for j in range(19):
                u = j/18
                r = .043*sin(pi*u)+.002
                leaf.append([(side*(u**1.6*.295+.03)+r*cos(a), .012*sin(a)*sin(u*pi),
                              .094+(.55+.09*side)*u+.061*sin(u*pi)) for a in
                             [k*tau/10 for k in range(10)]])
            loft('Blade', leaf, mat, None)
        shape('Head', (.177, 0, 1.064), (.052, .052, .174), straw, rot=(0, .267, 0))
        shape('Tip', (.223, 0, 1.246), (.009, .009, .064), rope, rot=(0, .267, 0))
        for j in range(11):
            shape('Pollen', (.151+j*.005+.024*sin(j*5), -.046, .973+.019*j),
                  (.008, .007, .016), cream, rot=(0, -.27, 0))
    return col


def marsh(sh, close):
    sky(sh, 'day', (-2.44, 1, .73))
    row(sh, 6.6, -1.44, .74)
    box('Spring', (0, 1, -2.18), (15, 9, .21), water)
    for j in range(64):
        x = sh.rand.uniform(-8, 8)
        y = sh.rand.uniform(1.71, 5.52)
        if j < 14:
            x, y = sh.rand.uniform(1.63, 5.7), sh.rand.uniform(-.69, .83)
        elif j < 20:
            x, y = sh.rand.uniform(-6.72, -3.71), -1.74
        height = sh.rand.uniform(1.27, 2.86) if j >= 14 else sh.rand.uniform(2.47, 3.48)
        ob = instance(rush(j%3), (x, y, -2.09), height)
        a = sh.rand.uniform(-.28, .23)
        for t in sh.frames(3):
            phase = 3.37*t+.59*x+.54*y
            swing = .07*sin(phase)+.016*sin(t*7+j)+.098*sin(phase*.5)
            sh.key(ob, t, rotation_euler=(.037*sin(t*3+j), a-.17+swing, a*2))
    for j in range(37):
        seed = shape('Fluff', (0, 0, 0), (.061, .017, .019), pearl)
        x, y, z = sh.rand.uniform(0, 14), sh.rand.uniform(-.7, 2), sh.rand.uniform(-1, 2)
        for t in sh.frames(4):
            sh.key(seed, t, location=(x-1.78*t, y, z+.15*sin(t*3+j)),
                   rotation_euler=(0, .54*cos(3*t+j), 0))
    if close:
        pile(.264, -.34, -1.98, 1.14)
        box('Collecting tray', (.36, -.34, -.834), (1.047, .668, .059), wood, radius=.05)


def rustle(sh):
    sh.camera((2.23, .17, 10.7), (-.57, -.036, 8.62), aperture=.46)
    marsh(sh, False)
    for t in sh.frames():
        u = ease(t, .05, 6.12)
        bird(sh, t, 7.35-8.42*u, .032-1.07*u+.19*sin(t*2.29), .88, y=-.3,
             turn=-1.13+1.95*ease(t, 4.37, 6.44), fly=1, look=(-.94+1.89*ease(t, 4.04, 5.8), -.23),
             roll=.19*sin(t*1.62), blinks=(1.43, 4.73, 5.68), surprise=u)


def reed(sh):
    sh.camera((.15, -.021, 8.05), (-.028, .027, 7.18), .19, focus=-.63, aperture=.39)
    marsh(sh, True)
    fold(sh, 0, (.36, -.36, -.745), .88, 2.34, 4.44, (1.4, -.76, 1.14), 4.55, 7)
    music(sh, .61, 3.76, (2.11, -.11, 1.26), (.36, -.36, -.69))
    for t in sh.frames():
        u = ease(t, 3.77, 6.68)
        bird(sh, t, -1.71, -1.24+.124*sin(3*t), 1.05, fly=1, turn=.85,
             look=(.97, -.78+1.4*u), blinks=(1.41, 3.78, 6.18), roll=.12*cos(t*1.97),
             surprise=.76*u)


def bedsheet(sh, x, y, z, w, h, delay):
    # Pins stay put. The billow travels down to the hem and snaps back.
    cols, rows = 42, 36
    grid = [(i/cols, j/rows) for j in range(rows+1) for i in range(cols+1)]
    def point(u, v, phase):
        a = phase-2.8*v-1.73*u
        hem = v**2
        return (x+w*(u-.5)+v*.19*sin(phase-2*v)+.38*hem,
                y+.113*sin(u*22+.69*v)+v*.17*sin(31*u+3*v)+.53*v*sin(a),
                z-h*v-.086*sin(u*pi)+hem*(.34+.27*sin(a)+.097*cos(16*u+phase)))
    faces = [(i, i+cols+1, i+cols+2, i+1) for i in range((cols+1)*rows) if i%(cols+1) != cols]
    fabric = paper('ffedcc', .06)
    fabric.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .48
    obj = mesh_object('Linen', [point(u, v, 0) for u, v in grid], faces, fabric)
    obj.data.materials.append(red)
    for f in obj.data.polygons:
        if f.index//cols in (rows-2, rows-4):
            f.material_index = 1
    obj.modifiers.new('Hem', 'SOLIDIFY').thickness = .021
    rest = obj.shape_key_add(name='Still')
    for k, fn in enumerate([cos, sin]):
        key = obj.shape_key_add(name=['Out', 'Return'][k])
        key.slider_min = -1
        for i, (u, v) in enumerate(grid):
            a = point(u, v, pi/2*k)
            b = point(u, v, pi/2*k+pi)
            if k == 0:
                rest.data[i].co = [(p+q)*.5 for p, q in zip(a, b)]
            key.data[i].co = a
        for t in sh.frames():
            beat = (t-.33-delay)*6.6
            sh.key(key, t, value=fn(beat+.47*sin(beat)+1.9))
    for side in (-1, 1):
        box('Clothes peg', (x+.443*w*side, y-.11, z+.03), (.061, .117, .198),
            wood, rot=(0, side*.166, 0))
        shape('Spring', (x+.443*w*side, y-.229, z+.021), size(.041), gold)


def laundry(sh):
    sh.camera((1.15, -.08, 9.41), (-.09, .054, 7.67), pitch=.085, focus=-.25, aperture=.53)
    sky(sh, 'day', (3.19, 1.25, .75))
    row(sh, 5.24, -1.17, .94)
    row(sh, 3.61, -1.95, 1.17)
    bunting((-2.23, 2.9, .8), (6.23, 2.9, 1.97), .58)
    line('Washing line', [(-7+i/5, 0, 1.672+.024*(-5+i/5)**2) for i in range(72)], .027, dark)
    bedsheet(sh, -1.86, 0, 1.74, 3.19, 3.23, 0)
    bedsheet(sh, -4.99, 0, 1.967, 2.58, 2.89, .23)
    music(sh, 2.51, 5.38, (-1.11, -.47, .34), (.32, -.76, -.92), 1)
    fold(sh, 1, (.32, -.76, -.92), .83, 3.81, 5.87, (.44, -.62, 1.12), 6.03, 8.85)
    for t in sh.frames():
        u = ease(t, .4, 3.39)
        bird(sh, t, 5.11-2.93*u, -1.25+.19*sin(2*t), .98, turn=-.96,
             fly=1, look=(-1, -.57+.96*ease(t, 5.11, 8.6)),
             blinks=(2.35, 4.32, 6.23), wind=.25, roll=-.19*sin(2*t))


def drops(sh, at, top, times, scale=1):
    x, y, z = at
    for hit in times:
        drop = shape('Drop', (x, y, top), size(0), glass)
        for t in sh.frames():
            dt = t-hit
            if -.81 < dt < .26:
                u = max(0, 1+dt/.41)
                r = .083*scale*ease(dt, -.66, -.38)*ease(dt, .029, -.055)
                sh.key(drop, t, location=(x, y, top+(z-top)*u*u), scale=(r, r, r*(1.44+u*.54)))
        for i in range(2):
            ripple = ring((0, 0, 0), 1, .024, pearl)
            for j in range(10):
                t = hit+j*.12+.085*i
                r = (.096+j*.102)*scale
                sh.key(ripple, t, scale=(r, r, 1), location=(x, y, z+.021-.054*(j/9)**4))
            sh.key(ripple, hit-.1+.085*i, scale=size(0))
        for i in range(5):
            spray = shape('Splash', at, size(0), glass if i%2 else aqua)
            a = i*tau/5
            for j in range(8):
                u = j/7
                sh.key(spray, hit+.56*u, scale=size(.049*sin(pi*u)*scale),
                       location=(x+.41*u*cos(a)*scale, y+.41*u*sin(a)*scale,
                                 z+(1.65+.55*cos(i))*u*(1-u)*scale))


def cistern(sh):
    sh.camera((0, -.24, 8.46), (.096, -.18, 7.65), .266, focus=-.32, aperture=.52)
    sky(sh, 'day', (2.81, .73, .84), pitch=.266)
    row(sh, 5.41, -1.37, 1.19)
    row(sh, 2.43, -2.31, .98)
    pot = prop('Glazed cistern', (.51, 0, -.99))
    turn('Stoneware', [(-2.24, 1.48), (-1.56, 1.95), (-.86, 2.04), (-.44, 1.97),
                       (-.15, 1.76), (0, 1.8), (.087, 1.83), (.11, 1.67), (-.24, 1.54)],
         teal, pot, uneven=.005)
    for z, r in ((.085, 1.78), (-.27, 1.87), (-.386, 1.942), (-.97, 2.037)):
        ring((0, 0, z), r, .032, gold, pot)
    for j in range(31):
        a = j*tau/31
        shape('Inlay', (2.013*sin(a), -2.013*cos(a), -.67+.064*cos(6*a)),
              (.081, .035, .156), sea, pot, (.11, .42, a))
    turn('Water', [(-.23, 1.65), (.012, 1.66)], water, pot)
    box('Fascia', (-2.63, .33, 2.177), (3.41, .69, .227), wood)
    for j in range(12):
        shape('Tile', (.47-j*.52, .16, 2.19), (.291, .91, .221), red, rot=(.266, 0, 0))
    line('Gutter', [(-5, -.461, 1.91), (.47, -.461, 1.91), (.47, -.461, 1.646)], .091, copper)
    drops(sh, (.47, -.461, -.967), 1.58, [j*2+dt for j in range(4) for dt in (.64, 1.17, 1.54)])
    music(sh, 1.17, 4.89, (.48, -.46, -.92), (2.28, -.32, .04), 2)
    fold(sh, 2, (2.28, -.32, .04), .77, 3.04, 5.18, (2.38, -.4, 1.11), 5.48, 8)
    for t in sh.frames():
        bird(sh, t, -2.23, -1.42+.12*sin(t*2.1), 1.02, fly=1, turn=.96,
             look=(1, .47*cos(t*pi)-.22), lean=.083, roll=.17*cos(t*2.64),
             blinks=(1.57, 3.58, 6.22))
