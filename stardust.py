"""Dipper's enamel setting, comet tail and the spout of stars."""
from math import sin, cos, pi
from random import Random

from film import s, star, gem, group, paint, light
from tide_art import enamel, line, place, pose, shape, twinkle


def guide():
    amber = enamel('ff8b18', .9)
    honey = paint('ffca3c', 2.48, .34)
    shine = paint('fff5ae', 5.1)
    gem.data.materials[0] = amber
    inside = gem.data.copy()
    inside.materials[0] = honey
    face = place('Starlight enamel', inside, star, (0, -.036, 0), (pi/2, 0, 0))
    face.scale = (.845, .845, .76)
    twinkle('Spark', (0, -.096, 0), .104, shine, star)
    for j in range(5):
        angle = j*2*pi/5
        shape('Stud', (.15*sin(angle), -.09, .15*cos(angle)), (.013,)*3, shine, star)
    lamp = next(o for o in star.children if o.type == 'LIGHT')
    for i in range(121):
        t = i/2
        pose(lamp.data, t, energy=20+6*sin(t*4.5))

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
