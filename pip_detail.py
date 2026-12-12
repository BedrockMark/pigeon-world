"""Feather, face and costume details for the Star Tide version of Pip."""
from math import asin, cos, pi, sin, tau
import bpy
from mathutils import Vector

from film import (s, body, head, wings, eyes, pip, ribbon, group, slate, ink,
                  teal, silver, lilac, gold, red, white, coral, paint)
from tide_art import brass, clay, enamel, line, loft, noise, oval, pigment, pose, relief, shape, twinkle


def press(x, y, z):
    # Broad flats and slight dents in the silhouette, even in a long shot.
    return (.013*sin(8*x+4*z)*cos(6*y-2*z) + .009*sin(12*z-3*x)*cos(7*x-6*y)
            + .005*cos(15*y+9*z)*sin(14*x+2*y) + .003*sin(21*z-11*y+8*x))


def breast(a, h, lift=0):
    """Point on the pear-shaped body at longitude a and latitude h."""
    x, y, z = sin(a)*cos(h), -cos(a)*cos(h), sin(h)
    r = 1 + press(x, y, z) + lift
    waist = 1-.19*z
    return (.716*x*r*waist, .018-.048*z + .795*y*r*waist, .706+.725*z*r)


def model_pip():
    def skull(a, h):
        x, y, z = sin(a)*cos(h), -cos(a)*cos(h), sin(h)
        r = 1+press(x, y, z)*.85
        return (.574*x*r*(1-.084*z), .554*y*r, .555*z*r-.011*x)

    for name, surface, mat, joint in [('Belly', breast, lilac, body), ('Crown', skull, slate, head)]:
        rings = [[surface(i*tau/112, (j/64-.5)*(pi-.001)) for i in range(112)]
                 for j in range(65)]
        loft(name, rings, mat, joint)

    # Flatten a second sheet of pale clay around the chest and roll its edge in.
    rings = []
    for j in range(49):
        t = j*pi/48
        h = -.2-1.015*cos(t)
        width = 1.04*max(.002, sin(t))**.73
        ring = []
        for i in range(72):
            u = tau*i/72
            a = width*sin(u)
            edge = .016*sin(9*a+6*h)+.01*cos(17*h-4*a)
            ring.append(breast(a, h+edge, .004+.039*cos(u)*sin(t)**.5))
        rings.append(ring)
    loft('Bib', rings, silver, body)
    down = pigment('f3eee2', grain=23, depth=.002)
    for j in range(2):
        for k in range(5-j):
            a = (k-2+.5*j)*.224
            h = asin(.276-.205*j+.075*abs(a/.45)+.018*sin(4*k+j))
            shape('Down', breast(a, h, .039), (.053, .025, .078-.009*j), down, body,
                  (-.13-h, -.35*a+.08*sin(3*k), a))


def feather(name, at, length, width, thick, droop, mat, joint):
    rings = []
    for j in range(21):
        t = (1-cos(j*pi/20))/2
        radius = max(.006, sin(pi*j/20))*(1.12-.34*t)
        rings.append([(thick*radius*cos(i*tau/16), length*t,
                       -width*radius*sin(i*tau/16) - droop*t*t)
                      for i in range(16)])
    obj = loft(name, rings, mat, joint)
    obj.location = at
    return obj


def plumage():
    denim = pigment('586e9d', grain=46, depth=.005, prints=3)
    dusk = pigment('304370', grain=54, depth=.004)
    coverts = pigment('91b2d2', grain=38, depth=.003)
    for side, wing in wings:
        fan = group('Wrist', (0, 0, 0), wing)
        shape('Shoulder', (.055*side, .19, -.15), (.209, .555, .382),
              slate, fan, (-.29, 0, 0))
        for j in range(6):
            quill = feather('Primary', (.073*side, .29, -.06-.068*j),
                            .97-.069*j, .128, .104, .065, ink if j%2 else dusk, fan)
            for t, f in [(4.8, 0), (5.35, 1), (55.42, 1), (55.92, 0)]:
                # Splay the feathers into a fan as the wrist turns out.
                pose(quill, t, rotation_euler=(.085-.056*j+f*(.45-.157*j), 0, 0),
                     scale=(1, 1+f*.46, 1))
        for row in range(2):
            for j in range(5-row):
                y = .18-.23*row+.012*j
                x = side*(.153+.047*row+.026*sin(pi*j/4))
                z = .094-.133*j-.055*row
                quill = feather('Covert', (x, y, z), .63-.055*j, .124, .087, .09,
                                (dusk, denim)[row], fan)
                quill.rotation_euler.x = -.12-.034*j
        for j in range(4):
            shape('Pearl band', (.299*side, .17+.078*j, -.36+.108*j),
                  (.032, .111, .046), coverts, fan, (-.51, 0, 0))
        for j in range(2):
            feather('Tail fan', (side*(.046+.125*j), .31, .35), 1.41-.13*j, .075, .14,
                    -.14, (ink, dusk)[j], body).rotation_euler = (.155, 0, -side*(.06+.12*j))


def face():
    iris = enamel('ffab36')
    mask = pigment('374268', grain=37, depth=.003)
    sky = paint('9de7e9', .24)
    rose = pigment('ed8881', grain=28, depth=.002)
    blush = paint('ffa99c')
    for side, eye in zip((-1, 1), eyes):
        eye.location = (.315*side, -.424, .065)
        shape('Eyeliner', (0, .023, 0), (.19, .152, .194), ink, eye)
        for part in list(eye.children):
            name = part.name.split('.')[0]
            if name == 'Iris':
                part.data.materials[0] = iris
                part.scale = (.168, .154, .171)
            elif name == 'Pupil':
                part.location = (side*.018, -.047, -.002)
            elif name == 'Catchlight':
                part.location = (side*.018-.035, -.164, .052)
                part.scale = (.029, .017, .029)
        shape('Sky reflection', (.054+side*.018, -.17, -.031), (.015,)*3, sky, eye)
        # A second rim makes the catchlight legible in profile.
        shape('Side glint', (side*.11, -.128, .043), (.014,)*3, white, eye)
        shape('Brow plumage', (.302*side, -.33, .297), (.135, .044, .042), mask, head,
              (0, side*.24, side*.67))
        shape('Cheek', (.365*side, -.385, -.134), (.122, .032, .069),
              rose, head, (.22, 0, side*.74))
        for j in range(3):
            shape('Freckle', (side*(.305+.036*j), -.47+.031*j, -.13+.014*(j%2)),
                  (.013,)*3, blush, head)
        shape('Nostril', (.085*side, -.67, -.021), (.022, .042, .012), ink, head, (.34, 0, -.3*side))
        shape('Cere lobe', (.045*side, -.588, -.003), (.062, .066, .044), silver, head)
    for j in (-1, 0, 1):
        tuft = feather('Crest', (j*.094, -.187, .51), .48-.06*abs(j),
                       .048, .082, -.073, slate, head)
        tuft.rotation_euler = (.04, 0, -.33*j)
    jaw = group('Chirp', (0, -.455, -.132), head)
    lower = bpy.data.objects['Lower bill']
    lower.parent, lower.location = jaw, (0, -.103, -.043)
    shape('Mouth', (0, -.126, -.007), (.135, .202, .032), paint('692444'), jaw)
    for t in [1.23, 2.78, 15.8, 18.46, 23.6, 29.82, 32.18, 38.82, 41.5, 46.8, 57.4, 59.26]:
        for dt, angle in [(-.16, 0), (0, .39), (.25, .12), (.42, 0)]:
            pose(jaw, t+dt, rotation_euler=(angle, 0, 0))


def scarf():
    thread = paint('ffcf85', .09)
    trim = paint('ff6646')
    shadow = paint('ad1230')
    for fabric in (red, shadow, trim):
        bsdf = fabric.node_tree.nodes['Principled BSDF']
        bsdf.inputs['Sheen Weight'].default_value = .25
        bsdf.inputs['Roughness'].default_value = .81
        # Object coordinates keep the nap the same size across the knot and ends.
        local = fabric.node_tree.nodes.new('ShaderNodeTexCoord').outputs['Object']
        fuzz = noise(fabric, 102, 2, local)
        tint = fabric.node_tree.nodes.new('ShaderNodeValToRGB')
        for stop, v in zip(tint.color_ramp.elements, (.42, 1.55)):
            stop.color = tuple(c*v for c in fabric.diffuse_color[:3])+(1,)
        fabric.node_tree.links.new(fuzz, tint.inputs[0])
        fabric.node_tree.links.new(tint.outputs[0], bsdf.inputs['Base Color'])
        nap = relief(fabric, fuzz, .007, .76)
        fabric.node_tree.links.new(nap, bsdf.inputs['Normal'])
    for z, a, b, radius, mat in [(1.11, .478, .462, .108, shadow),
                                  (1.192, .481, .463, .119, red),
                                  (1.241, .586, .569, .013, trim),
                                  (1.055, .57, .552, .012, trim)]:
        oval('Wool', (0, -.132, z), (a, 0, .028), (0, b, 0), radius, mat, body)
    for k in range(43):
        t = tau*k/43
        p = (.603*cos(t), -.132+.583*sin(t), 1.166+.028*cos(t))
        shape('Running stitch', p, (.025, .009, .009), thread, body, (0, -.28, t+pi/2))
    clasp = group('Brooch', (-.213, -.679, 1.155), body)
    clasp.rotation_euler.z = -.34
    shape('Brass', (0, 0, 0), (.122, .045, .122), brass(), clasp)
    shape('Enamel', (0, -.032, 0), (.092, .027, .092), teal, clasp)
    twinkle('Compass', (0, -.061, 0), .077, thread, clasp)
    for n in (0, 1):
        # Flat woven ends, turned toward the camera. Stripes share the same mesh.
        axis = Vector((.39, 0, .92))
        normal = Vector((.92, 0, -.39))
        length = 1.24-.26*n

        def center(t):
            return Vector((-.34*t-.12*sin(pi*t), length*t, .13*sin(t*5.9)-.32*n*t+.17*t))

        rings = []
        for k in range(41):
            t = k/40
            rings.append([center(t) + .135*axis*cos(i*tau/16) + .043*normal*sin(i*tau/16)
                          for i in range(16)])
        end = loft('Striped scarf', rings, red if not n else shadow, ribbon)
        end.data.materials.append(thread)
        end.data.materials.append(trim)
        for face in end.data.polygons:
            row = face.index//16
            if row in (31, 33, 34, 37):
                face.material_index = 1 if row in (31, 37) else 2
        for j in range(10):
            a = .062*j+.15
            seam = [center(a+.031*k/3)-axis*.088-normal*.031 for k in range(4)]
            line('Hem stitch', seam, .006, thread, ribbon)
        for j in range(-3, 4):
            p = center(1)+axis*(j*.035)
            line('Fringe', [p, p+Vector((.04, .076, .041)), p+Vector((.069, .14+.015*cos(j), .062))],
                 .014, thread if j%2 else red, ribbon)


def prepare_pip():
    replace = {'Ribbon', 'Scarf', 'Tail', 'Coverts', 'Flight feather', 'Scallop',
               'Belly', 'Bib', 'Crown'}
    for o in list(s.objects):
        if o.name.split('.')[0] in replace:
            bpy.data.objects.remove(o, do_unlink=True)
    for material in [slate, silver, lilac, ink, teal, coral, gold]:
        main = material in (slate, silver, lilac)
        clay(material, grain=74 if main else 40, depth=.011 if main else .004,
             variation=.14, prints=4.5 if main else 0)
    model_pip()
    plumage()
    face()
    scarf()
    feet = []
    for side in (-1, 1):
        foot = group('Ankle', (.24*side, 0, .255), pip)
        for part in list(pip.children):
            if part.name.startswith('Toe') and part.location.x*side > 0:
                part.parent = foot
                part.location -= foot.location
        shape('Back toe', (0, .062, -.196), (.042, .114, .042), coral, foot)
        feet.append(foot)
    return feet, [(side, wing, wing.children[0]) for side, wing in wings]


def animate_pip(rig, t, flying):
    # Keep gliding beats between the bursts of six-frame wing strokes.
    phase = tau*2*t+.56*sin(t*3)
    glide = sum(max(0, 1-abs(t-at)/span)
                for at, span in [(8, .68), (13, 1), (20, .66), (31, .72), (42, 2),
                                 (47, 1.1), (50, 1.45), (53, .76)])
    feet, shoulders = rig
    for side, wing, wrist in shoulders:
        # Offset the two shoulders slightly and hold the extremes of each stroke.
        stroke = sin(phase+.061*side)
        flap = .16+.98*(1-.86*glide)*round(1.18*stroke-.18*stroke**3, 2)
        pose(wing, t, rotation_euler=(0, -side*flying*flap, 0))
        pose(wrist, t, rotation_euler=(.14*flying, -side*flying*(1.15+.24*cos(phase)),
                                      -side*flying*(1.26+.13*cos(phase))))
    for foot in feet:
        pose(foot, t, rotation_euler=(flying*(1.99+.09*sin(phase-.8)), 0, 0))
    pose(ribbon, t, rotation_euler=(.08*sin(t*7)+flying*(.24+.11*sin(phase-.9)), 0,
                                    .11*cos(t*5)+.21*flying))
