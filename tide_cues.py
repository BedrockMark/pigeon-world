"""Actions shared by the puppets and the soundtrack, in seconds from frame 1."""
from math import sin, tau
from random import Random


COOS = (1.16, 15.72, 23.52, 29.74, 32.10, 46.72, 59.18)


def wing_motion(t):
    phase = tau*2*t + .24*sin(t*3)
    glide = sum(max(0, 1-abs(t-at)/span)
                for at, span in [(8, .68), (13, 1), (20, .66), (31, 1.14), (42, 2),
                                 (47, 1.1), (50, 1.45), (53, .76)])
    return phase, glide


def star_paths():
    rng = Random(38)
    jets = [(39+i*.067, rng.uniform(3, 6), rng.uniform(-3.4, 3.4),
             rng.uniform(.9, 2.75), rng.uniform(.24, .77)) for i in range(84)]
    motes = [(53+i*.34, rng.choice([-1, 1])*rng.uniform(1.2, 3.4)) for i in range(16)]
    return jets, motes
