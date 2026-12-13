"""The fluke strikes the underside of the sea. The first rain reaches the sill."""
from math import sin, cos, tau, pi

from stage import (sky, prop, shape, ring, turn, size, twinkle, gold, pearl, aqua,
                   bulb, ease, pulse)
from harbor import tower, ocean, row, bunting, flotilla, boat
from puppets import bird, marina
from props import glass, water, bell, sill, shell, music
from shore import drops


def stroke(sh):
    sh.camera((-.06, .069, 12.48), (.24, .14, 11.51), .021, aperture=.71)
    sky(sh, 'night', (-2.77, .88, .83), pitch=.021)
    def tide(t):
        return 3.61+.26*ease(t, 0, 3.5)-1.14*ease(t, 3.69, 4.36)+.8*ease(t, 4.36, 5.53)
    ocean(sh, tide, fish=False)
    flash = bulb((2.46, -.91, 2.3), 0, 1.48, '7df4ff')
    for t in sh.frames():
        windup = ease(t, .06, 3.48)
        blow = ease(t, 3.73, 4.41)
        recovery = ease(t, 4.41, 6.31)
        marina(sh, t, -.058-.79*windup-1.17*recovery,
               -.36-.42*windup+.67*blow-.48*recovery, .94,
               angle=.039+.32*windup-.706*blow+.51*recovery,
               phase=3.17+1.98*windup+3.79*blow+3.11*recovery,
               sleep=pulse(t, 3.49, 1.21), blinks=(.98, 4.39))
        bird(sh, t, -4.85+.22*windup, -.74+.16*cos(2*t)+.34*blow, .504,
             fly=1, turn=.98, look=(.91, .73), blinks=(2.44, 4.28), surprise=blow)
        sh.key(flash.data, t, energy=1610*pulse(t, 4.32, .38)+156*pulse(t, 4.42, .95))
    for j in range(182):
        rng = sh.rand
        obj = (twinkle('Star spray', (0, 0, 0), 0, pearl) if j%3 else
               shape('Broken tide', (0, 0, 0), size(0), glass))
        delay = 4.19+rng.random()**2*.61
        speed, a = rng.uniform(1.63, 7.44), rng.uniform(0, tau)
        r = rng.uniform(.029, .119)
        vz = rng.uniform(-2.67, 1.46)
        for k in range(15):
            dt = k*.205
            h = r*ease(dt, 0, .14)*ease(dt, 2.95, 1.91)
            sh.key(obj, delay+dt, location=(2.53+speed*cos(a)*dt, -.48+speed*sin(a)*dt*.53,
                                           2.42+vz*dt-1.99*dt**2),
                   scale=(h, h, h if j%3 else h*(1+dt*.45)),
                   rotation_euler=(0, dt*(1.5+.5*(j%5)) if j%3 else .14, 0))


def shower(sh, count, y, spread, height=8, thin=False):
    # One bank per depth plane. Replacement droplets enter only above the camera.
    rng = sh.rand
    for j in range(count):
        x, depth = rng.uniform(-8, 8), y+rng.uniform(-spread, spread)
        speed = rng.uniform(2.77, 4.88) if not thin else rng.uniform(5.2, 8.67)
        r = rng.uniform(.014, .051) if not thin else rng.uniform(.004, .01)
        scale = (r, r, r*(1.49 if not thin else 13))
        drop = shape('Rain', (0, 0, 0), scale, (aqua if thin else glass), rot=(0, .171, 0))
        period = height/speed
        t = -period*rng.random()
        while t <= sh.duration:
            sh.key(drop, t, location=(x, depth, height*.5))
            sh.key(drop, t+period-1/12, location=(x-.17*height, depth, -height*.5))
            t += period
            x += rng.uniform(-1.3, 1.3)
        for fc in drop.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            for point in fc.keyframe_points:
                point.interpolation = 'LINEAR'


def descent(sh):
    sh.camera((-.26, 1.12, 7.12), (.32, -.96, 6.47), pitch=lambda t: -.067+.233*ease(t, 0, 6),
              focus=-.43, aperture=.52)
    sky(sh, 'night', (1.53, .05, .82))
    row(sh, 5.71, -3.61, 1.41)
    ocean(sh, 3.38, fish=False)
    shower(sh, 107, 2.5, 1.69, 10)
    shower(sh, 103, -1.9, .64, 10, True)
    jewel = prop('First drop', (0, 0, 0))
    turn('Pearl of rain', [(-.53, .021), (-.49, .188), (-.41, .318), (-.28, .393),
                           (-.13, .424), (.032, .391), (.26, .28), (.54, .13), (.83, .012)],
         glass, jewel)
    twinkle('Reflection', (-.06, -.43, -.1), .18, pearl, jewel)
    shape('Catchlight', (-.238, -.269, .112), (.049, .056, .117), pearl, jewel, rot=(0, .49, 0))
    ring((0, 0, -.23), .415, .013, gold, jewel)
    for t in sh.frames():
        u = t/6
        sh.key(jewel, t, location=(.31-.57*u, -.41, 2.04-2.72*u-1.52*u*u),
               rotation_euler=(.012, .18+.053*cos(3*t), .15*sin(2*t)),
               scale=size(.57+.49*sin(u*pi)))


def reply(sh):
    sh.camera((-1.01, .18, 11.07), (.85, -.37, 9.87), pitch=.152, aperture=.63)
    sky(sh, 'night', (-2.01, .66, .88), clouds=False, pitch=.152)
    tower(sh, (1.22, 2.14, .44), 1.04, 4)
    row(sh, 4.86, -.96, .83)
    row(sh, 2.35, -1.35, .86)
    row(sh, -.15, -1.94, 1.162)
    bunting((-6.42, -.85, -.37), (-.14, -.85, -1.78), .67)
    bunting((2.54, -.85, -1.61), (6.4, -.85, -.58), .48)
    shower(sh, 121, .58, 1.13)
    shower(sh, 163, -2.12, 1.04, thin=True)
    flotilla(sh, 13, -.77, 1.174, .14, .33, .24, y=-.85)
    for t in sh.frames():
        u = t/6
        bird(sh, t, -5.58+10.49*u, .196-1.58*u+.158*sin(t*2.77), .686,
             y=-1.11, fly=1, turn=1.11, lean=.24, look=(.91, -.51),
             blinks=(1.47, 4.66), wind=.19)


def coda(sh):
    sh.camera((.08, -.28, 8.58), (.31, -.32, 7.48), .238,
              focus=lambda t: -.09-.67*ease(t, 3, 5), aperture=.47)
    sky(sh, 'cabin', (.65, 1.16, .58), clouds=False, pitch=.238)
    sill(sh)
    bell(sh, -3.32, 1.2, 1.21, .68, (.49, 1.53))
    shower(sh, 107, 3.63, 1.41, thin=True)
    shape('Puddle', (1.08, -.48, -1.511), (2.35, 1.217, .048), water)
    shell((2.54, -.168, -.663), 1.095)
    drops(sh, (1.155, -.75, -1.457), 2.65, [.77+i*1.61 for i in range(4)], .75)
    light = bulb((1.96, -.534, -.36), 0, .21)
    mail = boat(3, (0, 0, 0), .69)
    music(sh, 1.57, 6.29, (1.144, -.757, -1.42), (1.941, -.72, -.44), 2, 16)
    for i in range(3):
        halo = ring((0, 0, 0), 1, .01, aqua, vertical=True)
        for t in sh.frames():
            u = ((t-1.7-.43*i)/1.95)%1
            r = .21+.59*u
            sh.key(halo, t, location=(1.97-.847*u, -.91-.23*u, -.37+.078*u),
                   rotation_euler=(.03, 0, -.57),
                   scale=size(r if t > 1.7+.43*i else 0))
            sh.key(halo.data, t, bevel_depth=.016*sin(pi*u))
    for t in sh.frames():
        u = ease(t, 4.14, 4.66)
        sh.key(light.data, t, energy=1+25*ease(t, 1.4, 2.7)*(1+.51*cos(t*3.91)))
        sh.key(mail, t, location=(-.104, -.91, -1.437+.041*sin(t*3.91)),
               rotation_euler=(.01, .093*cos(3.91*t), -.21+.063*sin(2*t)))
        bird(sh, t, -1.67, -1.53, 1.22, lean=.065+.097*u, turn=.89,
             look=(.94, -.581+.168*sin(t*1.86)), sleep=u, roll=.09+.117*u+.066*sin(t*1.52),
             blinks=(1.61, 3.09), wind=.059)
