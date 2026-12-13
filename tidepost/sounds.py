"""Foley for The Tide Post Office. The surf uses the three sounds Pip finds."""
from math import tau, sin

import numpy as np

from tide_audio import RATE, clock, ease
from tide_foley import air, call, coo, spark, tap


def noise(m, t, low, high):
    f = np.fft.rfftfreq(len(t), 1/RATE)
    filt = ease(f/low)/(1+(f/high)**3)
    raw = np.fft.rfft(m.foley.normal(size=len(t)))
    band = np.fft.irfft(raw*filt, len(t))
    return band / band.std()


def reed(m, at, length, level, side):
    # Each stem bends slowly, with short, irregular high-frequency rasp.
    t = clock(length)
    u = t/length
    flutter = np.interp(t, clock(length)[::2400], m.foley.uniform(.5, 1, len(t[::2400])))
    pressure = (.84+.16*np.sin(t*5.2))*ease(u/.39)*ease((1-u)/.63)
    tone = noise(m, t, 330, 1290)*.75 + noise(m, t, 2380, 6300)*.33*flutter
    m.add(at, tone*pressure*flutter, level, side)


def linen(m, at, level, side):
    # Broad whoosh of cotton, then the seam cracks as it reverses.
    air(m, at-.33, .59, level*.35, side, 64, 523)
    for offset, rate, gain in [(-.045, 185, .49), (0, 119, 1), (.068, 90, .41)]:
        t = clock(.46)
        thump = np.sin(tau*rate*(.45*t+.012*(1-np.exp(-62*t))))
        env = ease(t/.012)*np.exp(-16*t)
        cloth = noise(m, t, 100, 1317)
        m.add(at+offset, (thump*1.9+cloth*.68)*env, level*gain, side)


def bubble(m, at, hz, level, side):
    # Water entrains a bubble. The pitch rises as its volume shrinks.
    t = clock(.21)
    env = ease(t/.0021)*np.exp(-t*35)
    phase = tau*hz*(t-.011*(1-np.exp(-52*t)))
    wave = np.sin(phase)+.25*np.sin(phase*2.07)+.16*np.sin(phase*3.4)
    m.add(at, wave*env, level, side)
    air(m, at-.003, .032, level*.112, side, 1700, 4500)


def drip(m, at, hz, side, level):
    bubble(m, at, hz, level, side)
    bubble(m, at+.063, hz*1.77, level*.39, side+.07)
    bubble(m, at+.11, hz*1.41, level*.18, side-.05)
    spark(m, at+.024, 74 if hz < 810 else 81, level*.115, side, .29)
    tap(m, at, 185, level*.22, side)


def wave(m, at, length, gain):
    # Overlapping dry stems become the wash. Sheets give it a breaking edge.
    for side in (-.73, .57):
        reed(m, at+.13*side, length*.93, .036*gain, side)
        air(m, at+.05*side, length, .038*gain, side, 62, 327)
        air(m, at+.36*length, length*.67, .014*gain, side, 277, 2801)
    for j in range(11):
        linen(m, at+length*(.32+j*.023)+m.foley.uniform(-.12, .12),
              gain*.031*(.81+.19*sin(j*.3)), -.69+j*.13)
    # Foam subsides at a different rate on the two channels.
    for _ in range(147):
        age = m.foley.beta(1.21, 2.45)
        bubble(m, at+length*(.43+.59*age), m.foley.uniform(430, 1800),
               gain*.025*(1-age)*m.foley.random(), m.foley.uniform(-.82, .82))


def atmospheres(m):
    for start, end, level, low, high in [
        (0, 17, .006, 84, 411), (17, 33, .007, 140, 820),
        (32, 53, .007, 80, 288), (53, 71, .011, 129, 771),
        (71, 102, .007, 212, 1270), (101, 116, .003, 132, 810),
        (116, 154, .007, 78, 492), (154, 161, .009, 64, 492),
        (161, 180, .008, 120, 1160),
    ]:
        for j in range(start-2, end, 3):
            for side in (-.68, .68):
                air(m, j+side*.16, 5.84, level, side, low, high)
    for at, side in [(4.7, -.47), (15.24, .13), (23.02, .49), (29, -.61),
                     (31.39, .57), (53, .29), (57, -.52), (62, .28),
                     (121.3, -.33), (129.24, .34), (137.4, -.6), (153.51, .28)]:
        air(m, at, 2.05, .017, side, 105, 661)
    # Feather strokes are locked to the local clock in cast.ts.
    for start, end, pan, level in [
        (25, 33, 0, .018), (33, 40, -.51, .009), (40, 45, -.44, .018),
        (54, 63, 0, .009), (71, 78, .1, .01), (78, 85, -.22, .013),
        (85, 94, .5, .009), (94, 102, -.52, .009), (116, 122, .27, .017),
        (122, 130, 0, .008), (130, 139, .04, .018), (139, 147, -.42, .008),
        (147, 153, -.49, .012), (167, 173, .22, .009)
    ]:
        for i, t in enumerate(np.arange(start, end-.13, 1/2.25)):
            air(m, t+.015, .21, level*(.82+.15*sin(i*1.44)), pan, 141, 558)
            air(m, t+.061, .12, level*.36, pan, 910, 3400)
    for at, hz, side in [(22.1, 479, -.35), (44.35, 587, -.28),
                         (82.91, 493, -.39), (116.43, 493, .12),
                         (119.43, 587, .21), (153, 442, -.45), (176.59, 493, -.25)]:
        coo(m, at, hz, side)
    for cue in [(.86, 45, 2.24, -.45, .068), (33.71, 47, 2.14, .54, .135),
                (37.89, 50, 1.42, .32, .105), (48.06, 47, 1.3, .44, .054),
                (142.44, 50, 2.04, .44, .094), (148.58, 54, 1.92, .55, .14),
                (151.21, 50, 1.43, .24, .113), (155.2, 52, 2.2, .22, .107),
                (168.64, 50, 1.88, .43, .053)]:
        call(m, *cue)


def paper(m):
    for at, side in [(19.54, .04), (20.53, .1), (21.43, .1), (45.07, .11),
                     (45.37, .04), (45.64, -.18), (80.45, .19),
                     (88.92, .14), (97.18, .5), (125.52, .3)]:
        for i in range(6):
            air(m, at+i*.023, .11, .013, side, 1390, 5100)
        tap(m, at+.185, 385, .054, side)
    for at, pitch, vol, side in [
        (8.48, 74, .097, .38), (9.86, 81, .048, .38),
        (17.54, 81, .118, .07), (18.58, 86, .095, .05),
        (19.62, 93, .051, .08), (21.62, 86, .095, .08),
        (22.44, 90, .069, .27), (27.8, 88, .066, -.26),
        (37.64, 86, .063, .51), (43.57, 83, .069, .12),
        (46.21, 78, .04, -.29), (82.57, 83, .082, .25),
        (91.13, 81, .079, .14), (99.35, 79, .084, .46),
        (116, 74, .093, -.48), (119, 79, .085, -.48),
        (122, 83, .071, -.51), (124, 81, .065, -.57),
        (126, 79, .069, -.59), (128, 81, .067, -.59),
        (173.49, 81, .064, -.59), (174.53, 86, .043, -.59)
    ]:
        spark(m, at, pitch, vol, side, .49)
        spark(m, at+.002, pitch+12, vol*.31, side, .16)
    for i in range(46):
        at = 123.12+i*.312
        pitch = [74, 81, 86, 90, 93, 90, 86, 81][i % 8]
        spark(m, at, pitch, .014+.014*(i % 3), sin(i*.82)*.6, .24)


def sources(m):
    # Resonance of the empty shell, interrupted by a gust to the left.
    for at, p in [(58.41, 149), (61.29, 130), (63.42, 217), (64.93, 350)]:
        tap(m, at, p, .079, -.17)
    for hz in (299, 397, 597):
        t = clock(4.76)
        tone = np.sin(t*tau*hz+.61*np.sin(9*t))
        m.add(64.9, tone*np.sin(t*np.pi/4.76)**2, .012, .19)
    air(m, 64.8, 4.94, .029, .09, 230, 498)
    air(m, 66.02, 2.41, .016, -.49, 675, 2650)
    for j in range(7):
        reed(m, 70.47+1.86*j, 3.6, .038 if j%2 else .048, -.62+.19*j)
    for i in range(9):
        at = 85.33+i*tau/6.6
        linen(m, at, .094 if i%2 else .063, -.25+.24*sin(i))
    for j in range(4):
        for dt, hz in [(.64, 736), (1.17, 874), (1.54, 1102)]:
            drip(m, 94+2*j+dt, hz, .1, .151)
    # Soloed boats, then an ill-timed tutti.
    reed(m, 102.27, 1.35, .069, -.11)
    linen(m, 104.1, .128, .2)
    for t in (105.28, 106.35):
        for dt, hz in [(0, 736), (.19, 874), (.35, 1102)]:
            drip(m, t+dt, hz, .42, .153)
    reed(m, 105.91, 1.04, .07, -.1)
    linen(m, 106.35, .144, .18)
    tap(m, 106.78, 167, .178, -.16)
    for at, length, gain in [
        (111.31, 4.04, .24), (116.04, 2.94, .34), (119, 2.97, .41),
        (122.42, 4.08, .57), (126.52, 3.9, .69), (130.12, 5.05, .86),
        (134.13, 5.64, .85), (138.72, 6.32, 1.31), (143.77, 6.21, 1.04),
        (149.23, 4.53, .51), (174.82, 4.5, .38)
    ]:
        wave(m, at, length, gain)


def rain(m):
    air(m, 157.42, 1.07, .05, .43, 57, 351)
    tap(m, 158.23, 67, .29, .36)
    linen(m, 158.24, .101, .51)
    for side in (-.39, .72):
        air(m, 158.12, .54, .067, side, 70, 470)
        air(m, 158.18, 2.69, .031, side, 165, 2177)
        air(m, 159.36, 4.9, .015, side, 990, 4310)
    for j in range(24):
        spark(m, 158.28+j*.135, [86, 88, 90, 93, 98, 100][j%6], .035, .65-.053*j, .26)
    for j in range(10):
        at = 161+1.8*j
        for side in (-.69, .69):
            air(m, at, 3.76, .010 if j<7 else .006, side, 559, 4310)
    for j in range(505):
        age = m.foley.uniform(0, 16)
        bubble(m, 161.84+age, m.foley.uniform(527, 3190), m.foley.uniform(.003, .022),
               m.foley.uniform(-.89, .89))
    for j in range(21):
        tap(m, 167.18+j*.267, m.foley.uniform(409, 668), m.foley.uniform(.017, .048),
            .67*sin(j*4.12))
    for j, hz in enumerate((736, 874, 1102, 736)):
        drip(m, 173.77+1.61*j, hz, .14, .143)


def soundscape(m):
    atmospheres(m)
    paper(m)
    sources(m)
    rain(m)
