"""The puppets, lamp, air and fountain in Star Tide."""
from math import tau

import numpy as np

from tide_audio import RATE, clock, ease
from tide_cues import COOS, star_paths, wing_motion


def spark(mix, start, pitch, level, pan, decay=.36):
    """A glassy attack above a pair of slowly beating tines."""
    t = clock(6*decay)
    phase = tau*440*2**((pitch-69)/12)*t
    note = np.sin(phase) + .37*np.sin(1.0021*phase)
    strike = .31*np.sin(2.99*phase) + .16*np.sin(4.13*phase)
    sound = (note + strike*np.exp(-20*t))*ease(t/.005)*np.exp(-t/decay)
    mix.add(start, sound, level, pan)


def air(mix, start, seconds, level, pan, low, high):
    """Shape a puff of air between two cutoffs in Hz."""
    t = clock(seconds)
    band = np.fft.rfftfreq(len(t), 1/RATE)
    colour = ease(band/low)/(1+(band/high)**2)
    noise = np.fft.irfft(np.fft.rfft(mix.foley.standard_normal(len(t))) * colour, len(t))
    mix.add(start, noise*np.sin(np.pi*t/seconds)**2, level/noise.std(), pan)


def coo(mix, start, hz, pan):
    # Two open bill poses. Peaks at 61 and 218 ms.
    for dt, ratio, length in [(0, 1, .123), (.132, .81, .172)]:
        t = clock(length)
        f = hz*ratio*(1+.137*np.sin(.70*tau*t/length))
        phase = np.cumsum(f)*(tau/RATE)
        tone = np.sin(phase) + .21*np.sin(phase*2)
        mix.add(start+dt, tone*np.sin(np.pi*t/length)**2, .155, pan)


def call(mix, start, pitch, length, pan, level):
    # Marina scoops up to a chord tone, then tails away into the clouds.
    t = clock(length)
    u = t/length
    hz = 440*2**((pitch-69)/12)
    bend = 1 - .34*np.exp(-11*u) - .19*ease((u-.55)/.46)
    phase = np.cumsum(hz*bend)*(tau/RATE) + .65*np.sin(23*t)
    tone = np.sin(phase) + (.27+.22*u)*np.sin(phase*2) + .13*np.sin(phase*3)
    song = tone*ease(u/.24)*ease((1-u)/.68)
    mix.add(start, song, level, pan)
    mix.add(start+.36, song, level*.24, -pan)
    mix.add(start+.73, song, level*.09, pan)


def tap(mix, start, hz, level, pan):
    # The low, soft impact of clay and a shorter click from the painted surface.
    t = clock(.24)
    phase = tau*hz*(t+.009*(1-np.exp(-60*t)))
    tap = np.sin(phase) + .33*np.sin(phase*2.36) + .18*np.sin(phase*4.12)
    mix.add(start, tap*ease(t/.003)*np.exp(-28*t), level, pan)
    air(mix, start, .036, level*.21, pan, 550, 2400)


def flight(mix):
    # Find the downstroke between the high and low poses. Quiet distant wings.
    for start, count, pan, level in [
        (5, 8, .04, .036), (11, 7, -.08, .017), (16, 6, -.26, .018),
        (28.5, 10, -.38, .013), (39, 5, -.3, .015), (46, 5, .33, .015),
        (52, 8, .04, .023)]:
        for j in range(count):
            at = start+.5*j+.25
            phase, glide = wing_motion(at)
            at -= (phase % tau - np.pi)/(2*tau)
            gain = level*(1-.9*glide)*mix.foley.uniform(.76, 1.12)
            width = mix.foley.uniform(.19, .29)
            air(mix, at-width/2, width, gain, pan, 160, 670)
            air(mix, at-.113, .16, gain*.38, pan, 1100, 3700)
    for t, pan in [(4.92, -.22), (9.86, .28), (12.11, -.39),
                   (44.43, -.45), (47.43, -.48), (51.04, .29)]:
        air(mix, t, 2.58, .012, pan, 160, 490)
    tap(mix, 4.91, 148, .12, -.15)
    tap(mix, 55.75, 98, .19, -.08)
    tap(mix, 55.81, 134, .14, .04)
    air(mix, 55.91, .44, .017, 0, 520, 1840)
    tap(mix, 58, 320, .102, 0)
    tap(mix, 58.59, 391, .065, 0)


def shower(mix):
    for side in [-1, 1]:
        air(mix, 38.73, 1.38, .029, side*.34, 260, 1750)
        air(mix, 39.11, 5.72, .012, side*.68, 900, 4800)
    # The bright stream at the centre appears before the stars spread out.
    for i, pitch in enumerate([79, 83, 86, 91, 95, 98]):
        spark(mix, 39+i*.087, pitch, .064, .07, decay=.26)
    # Ring only the larger stars as they crest. Height = v*t - 1.48*t*t.
    jets, motes = star_paths()
    for start, speed, dx, _, size in jets:
        if size > .56:
            rise = speed/2.96
            pan = (1.3+dx*rise)/9
            at = start + rise
            if at < 42 or 43.5 <= at < 45:
                notes = [86, 90, 93, 98]
            else:
                notes = [88, 91, 96, 100] if at < 45 else [86, 91, 95, 98]
            gain = .066 if at < 43.5 else .045
            spark(mix, at, mix.foley.choice(notes), gain*size, pan, decay=.27)
    for i, (start, x) in enumerate(motes):
        if i % 2 == 0:
            pitch = [91, 88, 86, 81, 79, 83, 86, 91][i//2]
            spark(mix, start+.46, pitch, .032, x/4.5, decay=.23)


def effects(mix):
    for start, (hz, pan) in zip(COOS, [(525, -.14), (461, -.31), (498, -.46),
                                      (587, -.34), (523, -.34), (442, .35), (523, 0)],
                               strict=True):
        coo(mix, start, hz, pan)
    for cue in [(17.98, 47, 1.68, .62, .115), (20.93, 52, 1.97, .52, .15),
                (25, 50, 1.25, .22, .092), (30.05, 55, 1.32, .31, .16),
                (33, 52, 1.14, .37, .13), (44.02, 50, 1.49, -.19, .13),
                (47.04, 48, 1.72, -.57, .125)]:
        call(mix, *cue)
    flight(mix)
    shower(mix)
