"""The sea overhead and the night shift at the post office."""
from math import cos, sin

from stage import (sky, ease, pulse, size, prop, label, shape, line, ring, box,
                   pearl, lamp, red, cream, teal, sea, wood, copper, ink, luminous, twinkle)
from harbor import tower, row, bunting, ocean, boat, flotilla, crease
from props import bell, sill, fold, music, shell
from puppets import bird, marina


def hundred(sh):
    sh.camera((-.39, .24, 11.8), (.32, -.18, 10.3), aperture=.91)
    sky(sh, 'dusk', (-2.6, -.24, .81))
    ocean(sh, 1.56)
    row(sh, 4, -1.73, .84)
    row(sh, 1.6, -1.81, .99)
    tower(sh, (3.24, 1, -.78), .77, 6)
    flotilla(sh, 10, -.91, .87, .082, .17, .23, y=-.46)
    for t in sh.frames():
        marina(sh, t, .51-.63*t, 1.69+.11*sin(1.76*t), .424, y=-.29,
               angle=.09*sin(1.7*t), blinks=(1.8, 5.5))


def title(sh):
    sh.camera((-.49, .12, 10.74), (.02, .06, 9.58), aperture=.83)
    sky(sh, 'dusk', (3.32, .81, .94), clouds=False)
    tower(sh, (2.48, .2, .42), 1.01, 6)
    row(sh, 5, -1.93, .86)
    row(sh, 2.4, -1.85, .91)
    row(sh, -.91, -2.04, 1.18)
    bunting((-6, -1.1, -.72), (.6, -1.1, -1.47), .65)
    bunting((2.89, -1.1, -1.88), (6, -1.1, -.59), .32, 9)
    flotilla(sh, 14, -1.12, .56, .092, .19, .244, y=-.46)
    for i, word in enumerate('听潮邮局'):
        x = -3.61+1.185*i
        glyph = prop(word, (x, -.31, .58))
        label(word, (0, 0, 0), 1.08, luminous('ffdd83', .8), glyph, .049)
        label(word, (.022, .096, -.046), 1.1, wood, glyph, .067)
        for t in sh.frames(2):
            v = ease(t, .18+i*.13, .93+i*.13)
            sh.key(glyph, t, location=(x, -.31, .63+(1-v)*3.34+.04*cos(i+t*2)),
                   rotation_euler=(0, .065*sin(2*t+i), .08*cos(i+t)))
    stamp = prop('Chop', (.746, -.48, .87), rot=(0, .075, 0))
    box('Seal', (0, 0, 0), (.195, .052, .351), red, stamp, .054)
    for i, word in enumerate('天海'):
        label(word, (0, -.066, .153-.295*i), .238, pearl, stamp)
    label('T H E   T I D E   P O S T   O F F I C E', (-1.82, -.32, -.339), 3.91,
          pearl, font='timesbd.ttf')
    for t in sh.frames(3):
        sh.key(stamp, t, scale=size(ease(t, 1.18, 1.63)))


def guest(sh):
    sh.camera((-.07, .1, 11.5), (-.25, .02, 9.9), focus=-.57)
    sky(sh, 'night', (-3.01, 1.14, .74))
    ocean(sh, 3.31, fish=False)
    flotilla(sh, 12, -1.31, 1.04, .11, .24, .19, y=2)
    letter = boat(3, (0, 0, 0))
    for t in sh.frames():
        u = ease(t, 0, 5.8)
        v = ease(t, 4.24, 7)
        bird(sh, t, -4.35+1.49*u, -1.23+.21*sin(t*2.25), .61, fly=1,
             turn=1.06, look=(.91, .35+.12*v), blinks=(1.34, 4.91), surprise=v)
        marina(sh, t, 8.2-6.61*u, .16+.21*sin(t*1.44), 1.03,
               angle=.088*cos(t*1.4), blinks=(2, 5.58))
        sh.key(letter, t, location=(-1.17-.67*v, -.9, -.15+.13*sin(4*t)+.29*v),
               scale=size(.43*v), rotation_euler=(.12, .24*sin(4*t), .3*cos(t)))


def counter(sh):
    sh.camera((0, -.05, 8.81), (-.05, -.08, 7.47), .205, focus=-.31, aperture=.41)
    sky(sh, 'cabin', (-2.22, 1.29, .58), pitch=.205, clouds=False)
    sill(sh)
    bell(sh, .41, .19, 1.72, .81, (.54, 1.58, 2.62))
    fold(sh, 0, (.24, -.83, -1.5), .99, 2.22, 4.63, (3.04, -.5, 1.22), 5, 8)
    music(sh, .43, 4.29, (.41, .1, 1.28), (.24, -.83, -1.36), count=35)
    for t in sh.frames():
        press = ease(t, 1.64, 2.58)-ease(t, 4.28, 5.34)
        rise = ease(t, 5.11, 7.8)
        bird(sh, t, -1.54, -1.53, 1.23, look=(.91, .36-1.23*ease(t, 1, 2)+1.46*rise),
             turn=.79+.16*rise, lean=.19*press, roll=-.12+.21*press,
             reach=press, blinks=(1.31, 4.15, 6.86), surprise=rise, wind=.14)


def climb(sh):
    sh.camera((-3.5, -.23, 9.6), (3.5, 2.58, 8.39), pitch=lambda t: .17-.19*ease(t, 1, 8))
    sky(sh, 'dusk', (-1.94, 1.65, .72), pitch=.025)
    row(sh, 6.1, -.92, .96, 20)
    row(sh, 3.6, -1.53, 1.29)
    tower(sh, (.61, 2.86, .77), 1.17, 4)
    flotilla(sh, 16, .28, 1.51, .23, .65, .47, y=1.3, span=22)
    for t in sh.frames():
        p = ease(t, -.23, 8.3)
        bird(sh, t, -6.05+11.92*p, -1.57+4.07*p+.22*sin(3*t), 1.03-.32*p,
             fly=1, turn=1.22-.58*sin(t*.78)**2, lean=.08+.11*cos(2.1*t),
             roll=.17*sin(2*t), look=(1, .37+.31*sin(t*2.1)), blinks=(3.2, 6.45))


def delivery(sh):
    sh.camera((.12, .06, 7.61), (0, .08, 6.59), .145, focus=-.18, aperture=.38)
    sky(sh, 'night', (1.79, .88, .74), pitch=.145, clouds=False)
    mail = fold(sh, 3, (0, 0, 0), 1.09, 5.05, 5.71, (0, 0, 0), 8, 9, reverse=True)
    for t in sh.frames():
        u = ease(t, .15, 3.8)
        v = ease(t, 5.08, 6)
        touch = pulse(t, 3.74, .51)
        bird(sh, t, -1.78+.58*u, -1.36+.17*cos(2*t), 1.08, fly=1, turn=.94,
             lean=.17*touch, look=(1, .4-.91*u), blinks=(2.1, 3.93, 5.5), surprise=touch)
        sh.key(mail, t, location=(3.23-2.09*u-.28*touch-v, -.68-2.86*v, 1.29-1.62*u+.11*sin(t*3)+.54*v),
               rotation_euler=(1.31*v, -.13+.19*cos(2.4*t), .35*sin(t)*(1-v)),
               scale=size(.79+.32*u+2.17*v))


def note(sh):
    sh.camera((0, .01, 8.72), (.03, -.01, 9.43), .016, aperture=1.14)
    sky(sh, 'night', clouds=False, pitch=.016)
    card = prop('Sky mail 001', (0, 0, 0))
    box('Reed paper', (0, 0, 0), (3.93, .048, 2.141), cream, card, .053)
    for side in (-1, 1):
        for k in range(39):
            x = (k-19)*.194
            line('Air mail', [(x-.055, -.064, 2.031*side-.054), (x+.055, -.064, 2.031*side+.054)],
                 .024, red if k%2 else teal, card)
        for k in range(20):
            z = (k-9.5)*.193
            line('Air mail', [(side*3.819-.046, -.064, z-.058), (side*3.819+.046, -.064, z+.058)],
                 .024, red if k%2 else teal, card)
    line('Border', [(-3.72, -.061, -1.904), (3.72, -.061, -1.904),
                    (3.72, -.061, 1.904), (-3.72, -.061, 1.904)], .008, copper, card, True)
    for j in range(4):
        line('Rule', [(-3.07, -.055, .73-.61*j), (3.07, -.055, .73-.61*j)], .004, copper, card)
    stamp = prop('Whale stamp', (2.72, -.089, 1.19), parent=card, rot=(0, .123, 0))
    box('Gum', (0, 0, 0), (.564, .019, .507), pearl, stamp)
    box('Blue', (0, -.027, 0), (.512, .012, .456), teal, stamp)
    shape('Whale', (-.09, -.061, -.072), (.299, .037, .191), sea, stamp)
    shape('Eye', (-.244, -.099, -.048), (.036, .017, .036), pearl, stamp)
    crease('Tail', [(.12, -.057, -.105), (.38, -.059, .13), (.36, -.057, -.128)], sea, stamp)
    twinkle('North star', (.01, -.061, .247), .135, lamp, stamp)
    for r in (.34, .38):
        ring((2.15, -.234, 1.03), r, .011, red, card, True)
    label('天海', (2.15, -.24, 1.1), .39, red, card)
    label('〇〇一', (2.15, -.24, .916), .36, red, card)
    for i in range(3):
        line('Cancel', [(.57+j*.039, -.232, 1.108-.097*i+.043*sin(.27*j))
                        for j in range(34)], .009, red, card)
    shell((-2.48, -.29, -1.54), .364, card)
    for start, text, x, z, width in [(0, '小皮，', -2.38, 1.079, 1.08),
                                     (.62, '我快忘了浪拍在岸上的声音。', -.28, .416, 5.13),
                                     (1.52, '能寄一点给我吗？', -1.31, -.214, 3.24),
                                     (2.48, '玛琳', 2.41, -1.27, .88)]:
        words = label(text, (x, -.083, z), width, ink, card, .004)
        # Raise each line through the surface of the paper.
        for t in (max(0, start-.083), start+.24):
            sh.key(words, t, location=(x, -.083 if t > start else .17, z))
    for t in sh.frames(4):
        sh.key(card, t, rotation_euler=(.016*sin(t), -.043+.017*sin(t*.67), .049*cos(.54*t)))
