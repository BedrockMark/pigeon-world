"""From the failed rehearsal to the whale hearing the surf."""
from math import sin, cos, tau

from stage import (sky, ease, pulse, size, prop, shape, line, ring, gold,
                   wood, copper, red, cream, milk, sea, ink, teal, pearl, bulb, pigment, twinkle)
from harbor import row, tower, ocean, boat, flotilla, crease
from props import bell, sill
from puppets import bird, marina
from shore import hull


def trial(sh):
    sh.camera((0, -.13, 8.9), (-.38, -.16, 7.93), .201, focus=-.42, aperture=.52)
    sky(sh, 'night', (.94, 1.04, .68), clouds=False, pitch=.201)
    sill(sh, night=True)
    bell(sh, -3.08, .96, 1.68, .69, (4.78,))
    for i in range(3):
        x = -.39+i*1.33
        mail = boat(i, (x, -.77, -1.48), .627)
        light = bulb((x, -.83, -.96), 0, .57, ('ffad24', 'ff5131', '50ffcf')[i])
        for t in sh.frames():
            jump = pulse(t, (.92, 2.1, 3.29)[i], (.79, .46, .45)[i])
            clash = pulse(t, 4.35, .59)
            h = jump+clash+.24*pulse(t, 5.04+i*.073, .24)
            sh.key(mail, t, location=(x+.18*(1-i)*clash, -.77, -1.524+.94*h),
                   rotation_euler=(.16*h, h*.33*cos(t*9+i), .08*sin(i+t)*h))
            sh.key(light.data, t, energy=6+42*h)
    for t in sh.frames():
        flinch = pulse(t, 4.49, .31)
        sad = ease(t, 4.89, 6.63)
        sleep = ease(t, 5.45, 6.1)-ease(t, 7.11, 7.48)
        bird(sh, t, -1.99, -1.53+.34*flinch, 1.24, turn=.77,
             look=(.92-.54*sad, -.71+.17*cos(5*t)+1.38*flinch-.24*sad),
             lean=.19*sad-.19*flinch, roll=.17*sin(2*t)-.21*flinch,
             sleep=sleep, surprise=flinch-sad*.54, fly=.55*flinch,
             squash=-.17*pulse(t, 4.8, .159), blinks=(.5, 2.31, 4.46, 7.48))


def memory_bird(sh, parent, young):
    """Two small clay figures on the rocking keepsake."""
    size_factor = .69 if young else 1.05
    puppet = prop('Nestling' if young else 'Mother', (.66 if young else -.68, 0, .38),
                  size_factor, parent, rot=(0, 0, -.46 if young else .39))
    clay = pigment('637ba8' if young else '86527c', grain=56, depth=.008, prints=4)
    shape('Body', (0, 0, .56), (.68, .62, .68), clay, puppet)
    shape('Bib', (0, -.241, .58), (.551, .45, .57), milk, puppet)
    face = prop('Head', (0, -.097, 1.4), parent=puppet)
    shape('Crown', (0, 0, 0), (.57, .56, .55), clay, face)
    shape('Upper beak', (0, -.544, -.032), (.131, .228, .075), gold, face)
    lower = shape('Bill', (0, -.518, -.114), (.123, .184, .069), copper, face)
    for i in range(3):
        shape('Crest', ((i-1)*.113, .04, .53), (.06, .19, .054),
              clay, face, rot=(.26, 0, (1-i)*.37))
    for side in (-1, 1):
        shape('Blush', (side*.347, -.414, -.113), (.094, .034, .054),
              red, face, rot=(0, 0, side*.62))
        eye = prop('Blink', (side*.273, -.472, .079), parent=face)
        shape('Bead', (0, 0, 0), size(.116), ink, eye)
        shape('Glint', (-.027, -.1, .041), size(.027), pearl, eye)
        line('Lid', [(side*.273+i*.024, -.519+.011*i*side, .045+.00184*i*i)
                     for i in range(-5, 6)], .02, ink, face)
        for j in range(4):
            shape('Wing', (side*.596, -.21+.14*j, .59-.034*j), (.147, .26, .366-.03*j),
                  clay, puppet, rot=(-.35, 0, .15*side))
        for t in sh.frames(3):
            shut = ease(t, 1, 2.53) if young else pulse(t, 1.25, .32)+pulse(t, 4.33, .48)
            sh.key(eye, t, scale=size(1-shut))
    if not young:
        shape('Scarf', (0, -.066, 1.03), (.6, .59, .154), red, puppet)
        shape('Brooch', (0, -.646, 1.03), (.12, .046, .12), gold, puppet)
        twinkle('Star', (0, -.697, 1.03), .101, pearl, puppet)
    for t in sh.frames():
        nod = ease(t, 1, 2.65) if young else .22*sin(2.7*t)
        sh.key(face, t, rotation_euler=(.184+.24*nod, -.157 if young else .18, .11*sin(t)))
        if not young:
            sh.key(lower, t, rotation_euler=(.22+.21*cos(t*5.2), 0, 0))


def lullaby(sh):
    sh.camera((0, .033, 8.54), (0, .064, 7.72), .042, focus=.08, aperture=.72)
    sky(sh, 'memory', (1.21, .87, .51), clouds=False, pitch=.042)
    # The ship and the birds move together. The layers of waves travel independently.
    cradle = prop('Music box', (0, 0, -.88))
    hull(cradle, .72)
    memory_bird(sh, cradle, False)
    memory_bird(sh, cradle, True)
    for t in sh.frames(2):
        sh.key(cradle, t, location=(.16*sin(t*1.44), 0, -.88+.14*cos(t*2.13)),
               rotation_euler=(0, .097*sin(t*2.13), .13*sin(t*.74)))
    for j in range(5):
        y = .97-j*.56
        wave = prop('Tide', (0, y, 0))
        edge = [(.051*i, 0, .091*sin(i*.186)+.064*sin(i*.23)) for i in range(-120, 121)]
        crease('Wave', edge+[(6, 0, -3), (-6, 0, -3)], (sea, teal)[j%2], wave, .075)
        line('Roll', edge, .028, cream, wave)
        for t in sh.frames(3):
            sh.key(wave, t, location=(.57*sin(t*2-j*.46), y, -.61-.23*j+.089*cos(t*2+.62*j)))
    for j, r in enumerate([2.024, 2.124, 2.27, 2.39, 2.51, 2.67, 2.9, 3.37, 4.1, 5]):
        ring((0, -1.59, 0), r, (.061, .053, .161, .066, .092, .16, .25, .46, .51, .59)[j],
             (gold, wood, copper, gold, wood, wood, wood, wood, wood, wood)[j], vertical=True)
    for j in range(46):
        a = tau*j/46
        shape('Rivet', (2.25*cos(a), -1.771, 2.25*sin(a)), size(.049), gold)
        if j%2 == 0:
            twinkle('Inlay', (2.59*cos(a), -1.823, 2.59*sin(a)), .093, pearl)
    bulb((-1.2, -1.24, .47), 39, .73)


def lantern(sh):
    sh.camera((.43, .07, 9.32), (.07, .051, 8.04), .074, focus=-.16, aperture=.69)
    sky(sh, 'night', (.28, 1.34, .52), pitch=.074, clouds=False)
    row(sh, 4.41, -1.57, .8)
    tower(sh, (-2.02, .36, .08), 1.23, 3)
    for i in range(3):
        obj = boat(i, (0, 0, 0), .39)
        for t in sh.frames(2):
            u = ease(t, 1.6+.28*i, 5.31+.29*i)
            sh.key(obj, t, location=(-.73+.93*i+.61*u, -1.46, -1.49+.128*sin(3*t+i)+2.92*u),
                   rotation_euler=(.13, .14*cos(2.17*t+i)-.27*u, i*.14))
    for t in sh.frames():
        u = ease(t, .3, 5.7)
        bird(sh, t, .67+1.98*ease(t, .15, 3.98), -.94+.26*cos(2.094*t)+.34*u, .986, fly=1,
             turn=-.87+1.68*ease(t, 3.6, 4.7),
             look=(-1+1.94*ease(t, 3.3, 4.25), .56*cos(2.094*t)-.24),
             blinks=(.98, 3.51, 5.08), surprise=pulse(t, .46, .33)+pulse(t, 3.46, .33))


def answer(sh):
    sh.camera((-1.29, -.19, 11.61), (1.47, -.18, 10.64), .161, focus=.31, aperture=.78)
    sky(sh, 'night', (2.11, 1.27, .81), pitch=.161)
    tower(sh, (-3.88, 2.62, .65), 1.05, 4, .12)
    for j in range(3):
        y = 4.57-j*2.063
        top = -.34-j*.636
        row(sh, y, top, .81+.126*j, shift=j*.83)
        for i in range(10):
            x = -6.69+1.52*i+.31*j
            start = .1+i*.312+j*1.08
            mail = boat((i+j)%3, (0, 0, 0))
            h = top-.67+sh.rand.uniform(-.28, .21)
            r = .164+.073*j
            light = bulb((x, y-1.21, h), 0, .41)
            for t in sh.frames(3):
                u = ease(t, start, start+3.45)
                sh.key(mail, t, location=(x+u*2.13, y-1.16-1.15*u, h+u*(3.61+.34*j)+.17*sin(i+2.2*t)),
                       scale=size(r*ease(t, start, start+.51)), rotation_euler=(0, -.19+.2*cos(i+t*3), .18))
                sh.key(light.data, t, energy=pulse(t, start+.3, .76)*37)
    for t in sh.frames():
        bird(sh, t, -2.15+.88*t, -.57+.27*cos(2*t)+.11*t, .61, y=-.97, fly=1,
             turn=.99, look=(.85, -.67+.71*ease(t, 2.7, 7)), blinks=(2.25, 5.72))


def fleet(sh):
    sh.camera((-1.54, .41, 12.14), (1.33, -.04, 9.84), .1, focus=-.12, aperture=.53)
    sky(sh, 'night', (-1.94, .94, .89), pitch=.1)
    row(sh, 6.81, -2.63, .73, 19)
    for j in range(5):
        flotilla(sh, 23-j*2, 1.12-.708*j, 1.01+.115*j, .113, .62+.04*j,
                 .176+.058*j, y=4.46-1.56*j, span=18, wave=j)
    for t in sh.frames():
        u = ease(t, 0, 9)
        bird(sh, t, -4.21+7.21*u, -.83+.48*sin(1.67*t)+.54*u, .769+.14*sin(t*.38),
             y=-1.003, fly=1, turn=1.08-.5*sin(t*.85)**2, roll=.16*cos(t*1.51),
             look=(.94, .33*sin(t*1.45)), lean=.19*cos(1.67*t), blinks=(2.3, 5.71, 8.16))


def tide(sh):
    sh.camera((-.53, -.09, 13.63), (-.27, .05, 11.59), .054, focus=-.49, aperture=.79)
    sky(sh, 'night', (-2.65, .98, 1.22), pitch=.054)
    ocean(sh, 3.94, False)
    for j in range(3):
        flotilla(sh, 36, .52-.59*j, 1.07+.17*j, .078, .63, .214, y=3.56-.71*j, span=19, wave=j)
    for j in range(2):
        flotilla(sh, 20, -1.46-.53*j, 1.35+.19*j, .03, .49, .32+.085*j,
                 y=-2.43-j*.73, span=17, wave=j+3)
    for t in sh.frames():
        u = ease(t, 0, 8)
        marina(sh, t, 6.81-5.8*u, .24+.34*sin(1.4*t), 1.16,
               angle=-.084+.106*sin(t*1.38), blinks=(4.18, 7.1))
        bird(sh, t, -5.01+1.37*u, -.79+.27*sin(2*t), .66, fly=1, turn=1.073,
             look=(.95, .29), blinks=(2.44, 5.66))


def ear(sh):
    sh.camera((-.27, .116, 7.74), (.19, .09, 6.41), .104, focus=-.44, aperture=.55)
    sky(sh, 'night', (-.86, 1.42, .46), pitch=.104, clouds=False)
    for i in range(3):
        mail = boat(i, (0, 0, 0), .293)
        for t in sh.frames(2):
            sh.key(mail, t, location=(-1.044+.77*i+.37*t, -1.4, -.67+.14*sin(1.84*t+i)),
                   rotation_euler=(0, .146*cos(1.84*t+i), .21))
    for t in sh.frames():
        rest = ease(t, .71, 1.79)-ease(t, 3.82, 4.46)
        marina(sh, t, 4.37+.14*sin(t), .31+.095*cos(t*1.54), 1.59, y=1.7,
               angle=-.024+.086*rest, phase=t*.91, sleep=rest)
        bird(sh, t, -2.04+.43*ease(t, 0, 6), -1.02+.12*sin(t*2), .94, fly=1,
             turn=.87, look=(1, .067-.44*pulse(t, 4.23, .47)), roll=.12*sin(t*2.21),
             blinks=(1.23, 4.16, 5.53), surprise=pulse(t, 6, .42))
