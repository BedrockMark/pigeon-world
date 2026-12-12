"""Dipper's lantern, comet tail and the spout of stars."""
from math import sin, cos, pi, tau
from random import Random

from film import s, star, gem, group, paint, light, rgb
from tide_art import brass, line, loft, noise, pose, relief, shape, twinkle


def lantern():
    # The original extrusion forms the housing. A curved lip catches the key light.
    metal = brass()
    gem.data.materials[0] = metal
    gem.data.extrude = .052
    lens = paint('ffb329', 1.85, .29)
    lens.name = 'Dipper • frosted amber plastic'
    nodes, links = lens.node_tree.nodes, lens.node_tree.links
    p = nodes['Principled BSDF']
    p.inputs['Coat Weight'].default_value = .29
    coords = nodes.new('ShaderNodeTexCoord')
    split = nodes.new('ShaderNodeSeparateXYZ')
    ramp = nodes.new('ShaderNodeValToRGB')
    stops = ramp.color_ramp.elements
    stops[0].color, stops[1].color = rgb('fff1a7'), rgb('d74d04')
    stops.new(.42).color = rgb('ffad19')
    links.new(coords.outputs['Generated'], split.inputs[0])
    links.new(split.outputs['Y'], ramp.inputs[0])
    links.new(ramp.outputs[0], p.inputs['Emission Color'])
    links.new(relief(lens, noise(lens, 94, 2), .001, .36), p.inputs['Normal'])
    lens.cycles.emission_sampling = 'NONE'

    # Round the alternating points with short quadratic arcs.
    corners = [complex(0, 1)*complex(cos(i*pi/5), sin(i*pi/5))*(1 if i%2 == 0 else .547)
               for i in range(10)]
    outline = []
    for i, pt in enumerate(corners):
        for j in range(6):
            t = j/5
            outline.append(pt + .115*((corners[i-1]-pt)*(1-t)**2 + (corners[(i+1)%10]-pt)*t*t))

    def rim(r, y):
        return [(r*v.real, y, r*v.imag) for v in outline]

    line('Gold bezel', rim(.259, -.081), .013, metal, star, True)
    line('Inner lip', rim(.226, -.089), .006, metal, star, True)
    loft('Moulded diffuser', [rim(r, y) for r, y in [
        (.232, -.078), (.228, -.09), (.211, -.10), (.15, -.114),
        (.094, -.126), (.039, -.13), (.001, -.131)]], lens, star)
    for j in range(5):
        a = j*tau/5
        shape('Rivet', (.26*sin(a), -.081, .26*cos(a)), (.011, .01, .011), metal, star)
    for obj in star.children:
        if obj.type != 'LIGHT':
            obj.visible_shadow = False
    lamp = next(o for o in star.children if o.type == 'LIGHT')
    lamp.name = 'Dipper • amber bulb'
    lamp.location = (0, -.14, 0)
    lamp.data.shadow_soft_size = .31
    lamp.data.color = rgb('ff9935')[:3]
    for i in range(121):
        t = i/2
        pulse = sin(t*4.5)
        pose(lamp.data, t, energy=99+12*pulse)
        pose(p.inputs['Emission Strength'], t, default_value=2.08+.27*pulse)
        pose(star, t, delta_rotation_euler=(.15*sin(3*t), 0, .28*cos(2.6*t)))


def guide():
    lantern()
    honey = paint('ffca3c', 2.48, .34)
    shine = paint('fff5ae', 5.1)
    twinkle('Spark', (0, -.133, 0), .077, shine, star)

    # Leave a fading wake in world space. Slow hovers gather sparks around the star.
    curves = star.animation_data.action.layers[0].strips[0].channelbags[0].fcurves
    track = [curve for curve in curves if curve.data_path == 'location']
    lift = next(c for c in curves if c.data_path == 'delta_location' and c.array_index == 2)
    for i in range(12):
        mote = twinkle('Fairy dust', (0, 0, 0), .04, shine if i%3 == 0 else honey)
        delay = i+1
        for frame in range(1, s.frame_end+2, 2):
            t = (frame-1)/s.render.fps
            x, y, z = [axis.evaluate(frame-delay) for axis in track]
            z += lift.evaluate(frame-delay)
            a = t*4.6+i*2.4
            r = .054*(1-i/15)*(.81+.37*sin(1.73*a))
            r *= max(0, min(1, t*2, (59.4-t)*2, max((37.1-t)*2, (t-39)*3)))
            spread = .051+.017*i
            pose(mote, t, location=(x+spread*cos(a), y+.13, z+spread*sin(a)-.013*i),
                 scale=(r,)*3, rotation_euler=(0, a*.36, 0))
    return honey


def fountain(whale):
    # Keep the source fixed to Marina's blowhole during the exhale.
    spout = group('Star spring', (-.3, 0, 1.74), whale)
    aqua, foam = paint('45d5fc', 1.37), paint('afffff', 2.9)
    lamp = light('POINT', (0, -.1, .35), 45, '69edff', .72, spout)
    for t, h in [(38.75, 0), (39, .17), (39.5, 1), (40, .74), (41.2, .97), (42.2, .81),
                 (43, 1), (44.1, .73), (44.6, 0)]:
        pose(spout, t, scale=(h,)*3)
        pose(lamp.data, t, energy=84*h)
    for j in range(-3, 4):
        points = []
        for k in range(37):
            u = k/36
            points.append((j*.57*u**1.8+.092*sin(5*u+j)*u, .27*cos(4*u+j)*u,
                           (2.15-.18*abs(j))*u*(2.62-1.67*u)))
        stream = line('Spindrift', points, .041 if j%2 else .029, aqua if j%2 else foam, spout)
        for k, pt in enumerate(stream.data.splines[0].points):
            pt.radius = 1.5-1.43*k/36
        for k in range(21):
            pose(stream, 39+.28*k, rotation_euler=(0, .11*sin(j+k*1.8), 0),
                 scale=(1+.17*cos(j+k), 1, 1+.12*sin(j*2+k*1.6)))
    rng = Random(6)
    for j in range(94):
        drop = shape('Pearl', (0, 0, 0), (.04,)*3, foam if j%3 else aqua, spout)
        t = 38.96+j*.05
        vx, vy, v = rng.uniform(-2.37, 2.37), rng.uniform(-.7, .7), rng.uniform(3.1, 6.1)
        for i in range(10):
            dt = i*.19
            r = .048*min(1, i, (9-i)*.39)
            pose(drop, t+dt, location=(vx*dt, vy*dt, v*dt-3.4*dt*dt),
                 scale=(r, r, r*(1.18+.51*cos(dt*2))))
