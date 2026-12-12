"""Marina. One swept body with a traveling bend and a counter-rotating fluke."""
from math import asin, cos, pi, sin, tau
from random import Random

from mathutils import Vector

from film import black, group, paint, white
from tide_art import brass, enamel, line, loft, oval, pigment, pose, shape, twinkle
from tide_set import suspension


# Nose to tail stock. Each station gives x, center height, half-width and half-height.
PROFILE = [
    (-3.01, -.29, .006, .006), (-2.96, -.27, .38, .41),
    (-2.76, -.20, .77, .83), (-2.36, -.12, 1.12, 1.21),
    (-1.75, -.04, 1.37, 1.51), (-.85, 0, 1.56, 1.70),
    (0, 0, 1.59, 1.72), (.89, -.02, 1.47, 1.58),
    (1.65, -.06, 1.19, 1.26), (2.28, -.06, .84, .88),
    (2.86, .07, .54, .58), (3.34, .30, .36, .40),
    (3.76, .65, .26, .31), (4.02, .89, .23, .24),
    (4.18, .99, .006, .006),
]


def section(u):
    i = min(int(u), len(PROFILE)-2)
    t = u-i
    rows = [PROFILE[max(0, min(j, len(PROFILE)-1))] for j in range(i-1, i+3)]
    return tuple(b + .5*t*((c-a) + t*((2*a-5*b+4*c-d) + t*(3*(b-c)+d-a)))
                 for a, b, c, d in zip(*rows))


def surface(u, angle, offset=0, side=-1):
    x, z, width, height = section(u)
    return Vector((x, side*(width+offset)*cos(angle), z+(height+offset)*sin(angle)))


def flank(u, z, offset=0, side=-1):
    _, center, _, height = section(u)
    return surface(u, asin((z-center)/height), offset, side)


def seam(u):
    # The cream bib sweeps up to meet the corners of the mouth.
    return -.18 - .18*min(1, max(0, (u-3)/5)) + .045*sin(2*u)


def wave(x):
    falloff = max(0, (x-1.66)/2.36)
    return .85*falloff**1.7, 1.1*falloff


def skin(root, sea, cream):
    rings = []
    for k in range(14*8+1):
        u = k/8
        boundary = seam(u)
        angles = [boundary-(pi+2*boundary)*j/40 for j in range(40)]
        angles += [-pi-boundary-(pi-2*boundary)*j/64 for j in range(64)]
        rings.append([surface(u, a) for a in angles])
    mesh = loft('Marina • mantle and belly', rings, sea, root)
    mesh.data.materials.append(cream)
    for face in mesh.data.polygons:
        if face.index % 104 < 40:
            face.material_index = 1

    # Two quadrature shapes move the wave down the tail without a rigid hinge.
    base = mesh.shape_key_add(name='Rest')
    bends = []
    for name, fn in [('Lift', cos), ('Follow', sin)]:
        bend = mesh.shape_key_add(name=name)
        bend.slider_min = -1
        for p, rest in zip(bend.data, base.data):
            amplitude, lag = wave(rest.co.x)
            p.co.z += amplitude*fn(lag)
        bends.append(bend)
    return bends


def blade(parent, name, profile, axis, chord, mat, trim):
    """Sweep an airfoil across each fin, then inlay the leading edge."""
    axis, chord = Vector(axis).normalized(), Vector(chord).normalized()
    normal = axis.cross(chord)
    rings, edge = [], []
    for distance, sweep, width, thickness in profile:
        c = distance*axis + sweep*chord
        rings.append([c + width*cos(tau*j/24)*chord + thickness*sin(tau*j/24)*normal
                      for j in range(24)])
        edge.append(c - width*chord)
    paddle = loft(name, rings, mat, parent)
    sub = paddle.modifiers.new('Soft outline', 'SUBSURF')
    sub.render_levels = sub.levels = 2
    line('Fin piping', edge[1:-1], .019, trim, parent)


def fins(root, bends, fin, turquoise):
    tail = group('Fan', (4.02, 0, .89), root)
    paddles = []
    for side in [-1, 1]:
        blade(tail, 'Fluke', [
            (-.13, .04, .17, .08), (0, .04, .27, .18), (.21, .13, .43, .205),
            (.48, .16, .53, .18), (.79, .21, .49, .14), (1.05, .28, .4, .107),
            (1.31, .45, .24, .073), (1.48, .67, .085, .047), (1.50, .74, .009, .009)
        ], (0, .69*side, .72*side), (1, 0, 0), fin, turquoise)
        arm = group('Pectoral', (.27, side*1.39, -.28), root)
        blade(arm, 'Flipper', [
            (-.24, 0, .02, .02), (-.16, -.01, .24, .16), (.06, 0, .39, .24),
            (.36, .09, .46, .28), (.84, .20, .43, .235), (1.26, .25, .33, .16),
            (1.66, .19, .21, .11), (1.87, .08, .09, .07), (1.96, 0, .006, .006)
        ], (1, 0, 0), (0, 0, 1), fin, turquoise)
        paddles.append((arm, side))
        for j in range(3):
            shape('Flipper spot', (.62+j*.24, side*(.256-.034*j), .17+j*.04),
                  (.091-.015*j, .029, .052), turquoise, arm)
    # All three movements use the same phase. The tips lag the shoulders.
    for i in range(72, 321):
        t = i/6
        phase = t*2.1 + .32*sin(t*1.3)
        pose(bends[0], t, value=sin(phase))
        pose(bends[1], t, value=-cos(phase))
        pose(tail, t, location=(4.02, 0, .89+.85*sin(phase-1.1)),
             rotation_euler=(.18*sin(phase), -.32-.56*sin(phase-1.58), 0))
        for arm, side in paddles:
            pose(arm, t, rotation_euler=(side*.13*cos(phase), .67+.46*cos(phase+side*.32),
                                         side*(.47+.16*sin(phase))))


def face(root, dark, aqua):
    eyes = []
    peach, blush = paint('ffb699'), pigment('fa787a', grain=28, depth=.002)
    honey = enamel('fdad56', .32)
    for side in (-1, 1):
        eye = group('Wink', flank(3.94, .13, .012, side), root)
        eye.rotation_euler.z = .34*side
        eyes.append(eye)
        shape('Socket', (0, 0, 0), (.288, .105, .29), dark, eye)
        shape('Amber rim', (0, side*.044, 0), (.248, .126, .25), honey, eye)
        shape('Eye', (-.016, side*.084, .019), (.221, .155, .226), black, eye)
        for x, z, size in [(-.092, .11, .062), (.053, -.042, .026)]:
            shape('Glimmer', (x, side*.219, z), (size,)*3, white, eye)
        brow = [flank(3.53+j*.038, .51+.06*sin(pi*j/11), .018, side) for j in range(12)]
        line('Brow', brow, .026, dark, root)
        shape('Blush', flank(4.42, -.205, .012, side), (.28, .057, .128),
              blush, root, (0, 0, .22*side))
        for j in range(3):
            shape('Blush highlight', flank(4.25+.112*j, -.188+.036*(j%2), .068, side),
                  (.025, .016, .026), peach, root)
        smile = [surface(j/16, seam(j/16)+.01+.106*(j/53)**12, .012, side)
                 for j in range(54)]
        line('Smile', smile, .037, dark, root)
        shape('Dimple', smile[-1], (.054,)*3, dark, root)
        # Fine folded ribs follow the underside all the way to the midline.
        for j in range(9):
            u = 2.94+j*.384
            arc = [surface(u+.37*sin(k*pi/40), -.44-(pi/2-.44)*k/20, .001, side)
                   for k in range(21)]
            line('Throat pleat', arc, .021, peach, root)
        for j in range(4):
            shape('Sea foam', flank(3.04+j*.19, .19+.09*sin(j*1.2), .008, side),
                  (.038, .039, .038), aqua, root)
    return eyes


def night_map(root, mint):
    # The dipper is sewn into the blue skin. Follow the curvature between pins.
    cord, lamp = enamel('ffb45b', .63), paint('ffcf64', 3.7)
    pins = [(4.66, .67), (5.21, .94), (5.74, .88), (6.32, .56),
            (6.98, .42), (7.45, .86), (6.44, 1.03)]
    rng = Random(18)
    for side in [-1, 1]:
        for j, (u, h) in enumerate(pins):
            p = flank(u, h, .038, side)
            other, z = pins[j+1 if j < 6 else 3]
            line('Star chart', [flank(u+(other-u)*k/14, h+(z-h)*k/14, .012, side)
                                for k in range(15)], .012, cord, root)
            shape('Gold setting', p, (.1, .062, .1), cord, root)
            shape('North light', p+Vector((0, side*.04, .014)), (.067,)*3, lamp, root)
            if j in (0, 3, 5):
                twinkle('Beacon', p+Vector((0, side*.09, 0)), .194, lamp, root)
        for j in range(42):
            u = rng.uniform(4.9, 7.95)
            z = rng.uniform(.06, .93*section(u)[3])
            if all(abs(u-v)>.21 or abs(h-z)>.18 for v, h in pins):
                r = rng.uniform(.019, .057)
                shape('Mottle', flank(u, z, .001, side), (r, .019, r), mint, root)


def build_whale():
    root = group('Marina', (0, 0, 0))
    sea = pigment('1d92a6', grain=190, depth=.016, variation=.25, prints=11)
    cream = pigment('ffe7c4', grain=170, depth=.012)
    fin = pigment('235786', grain=60)
    dark, mint = paint('17345a'), paint('68d9cc', .15)
    bends = skin(root, sea, cream)
    fins(root, bends, fin, mint)
    eyes = face(root, dark, mint)
    night_map(root, mint)
    wire, metal = paint('deb881', .09), brass()
    for x, z, width, height in (section(4), section(7.7)):
        suspension(root, x, z+height+.018, wire, metal, length=10, radius=.008, pin=False)
    shape('Blowhole', (-.3, 0, 1.72), (.24, .145, .046), dark, root)
    oval('Blowhole rim', (-.3, 0, 1.727), (.246, 0, 0), (0, .15, 0), .04, sea, root)
    return root, eyes
