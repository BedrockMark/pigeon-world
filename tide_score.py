"""Star Tide. A music-box waltz in 30 two-second bars with stereo foley."""
from array import array
from functools import lru_cache
from math import exp, sin, sqrt, tanh, tau
from random import Random
import wave

rate = 48000
samples = 60*rate
left, right = (array('f', [0])*samples for _ in range(2))
rng = Random(28)


@lru_cache(None)
def voice(pitch, instrument):
    hz = 440 * 2**((pitch-69)/12)
    attack, decay, bend, overtone = {
        'bell': (.009,.38,0,.33), 'harp': (.005,.26,4,.19),
        'bass': (.025,.51,2,.34), 'call': (.38,.86,-35,.23),
        'spring': (.01,.11,320,.2),
    }[instrument]
    result = array('f')
    for i in range(int(rate*decay*6)):
        t = i/rate
        glide = .42 if instrument == 'call' else .05
        phase = tau*(hz*t + bend*glide*(1-exp(-t/glide)))
        if instrument == 'call':
            phase += .78*sin(24*t)
        tone = sin(phase) + overtone*sin(2.007*phase) + .09*sin(4.12*phase)
        result.append(tone * min(1,t/attack)*exp(-t/decay))
    return result


def mix(t, sound, level, pan=0):
    start = round(t*rate)
    l, r = level*sqrt(1-pan), level*sqrt(1+pan)
    for i, v in enumerate(sound[:samples-start], start):
        left[i] += l*v
        right[i] += r*v


def play(t, pitch, level, instrument='bell', pan=None):
    if pan is None:
        pan = {'bass': 0, 'bell': .16, 'harp': -.24, 'call': .28, 'spring': 0}[instrument]
    note = voice(pitch, instrument)
    mix(t, note, level, pan)
    if instrument == 'call':
        # Marina's reply returns from the far side of the clouds.
        mix(t+.36, note, level*.28, -.55)
        mix(t+.73, note, level*.115, .48)
    elif instrument in ('bell', 'harp'):
        mix(t+.084, note, level*.11, -2*pan)


def rustle(t, seconds, level, pan, cutoff):
    # Band-limited noise. The upper cutoff falls with each downstroke.
    n = round(seconds*rate)
    sound = array('f')
    lo = hi = 0
    for i in range(n):
        u = i/n
        hi += cutoff*(1-.68*u)*(rng.uniform(-1, 1)-hi)
        lo += .025*(hi-lo)
        sound.append((hi-lo)*sin(.5*tau*u)**2)
    mix(t, sound, level, pan)


def chirp(t, hz, pan):
    # A rounded two-note coo for the small opening of Pip's bill.
    for dt, ratio, duration in [(0, 1, .123), (.132, .81, .172)]:
        sound = array('f')
        phase = 0
        n = round(duration*rate)
        for i in range(n):
            u = i/n
            phase += tau*hz*ratio*(1+.137*sin(.70*tau*u))/rate
            sound.append((sin(phase)+.21*sin(phase*2))*sin(.5*tau*u)**2)
        mix(t+dt, sound, .054, pan)


chords = dict(C=(36,55,64,71), A=(33,57,64,72), F=(41,57,64,69),
              G=(43,59,62,69), D=(38,57,65,72), E=(40,55,64,71))
# Each phrase answers the previous one in a different register.
phrases = [
    ('C', [79,76,74,72]), ('F',[77,81,84]), ('G',[79,74,71,74,79]),
    ('A',[72,76,79,84]), ('F',[81,84,88]), ('C',[91,88,84,79]),
    ('D',[81,84,89,88]), ('G',[86,83,79]), ('E',[76,71]),
    ('A',[]), ('F',[72,69]), ('C',[]), ('D',[65,69,72]), ('G',[71,74]),
    ('C',[79,76,74,72]), ('A',[76,72]), ('F',[77,81,84]),
    ('D',[81,77,74]), ('G',[71,74,79,83]), ('C',[84,88,91]),
    ('F',[93,89,88,84]), ('A',[88,84,81,79]), ('D',[77,81,84,89]),
    ('G',[86,83,79]), ('E',[83,79,76]), ('A',[84,81,76,72]),
    ('F',[81,77,76,72]), ('G',[74,71,67,71]), ('F',[72,77,81]), ('C',[84]),
]
for bar,(name,melody) in enumerate(phrases):
    t = bar*2
    bass,a,b,c = chords[name]
    play(t,bass,.22,'bass')
    for i,pitch in enumerate([a,b,c,b,c,b]):
        if i > 2 and (bar in (9,11,15,18,29)):
            break
        play(t+i/3,pitch,.069,'harp')
    for i,pitch in enumerate(melody):
        play(t+i/3,pitch,.115)
    if 19 <= bar <= 23:
        for i,pitch in enumerate([a,b,c,b]):
            play(t+i/3+1/6,pitch+24,.053)
for t,pitch in [(18,49),(21,48),(25,53),(30,55),(33,50),(44,55),(47,52)]:
    play(t,pitch,.22,'call', .38 if t < 45 else -.51)
for t in [4.8,38.9,55.83,58]:
    play(t,43,.22,'spring')
for i,pitch in enumerate([72,76,79,84,88,91,96]):
    play(39+i*.093,pitch,.095)
for t,pitch in [(58.26,88),(58.6,91),(59.5,96)]:
    play(t,pitch,.1)

for t, hz, pan in [(1.16, 525, -.14), (15.72, 461, -.31), (23.52, 498, -.46),
                   (29.74, 587, -.34), (32.10, 523, -.34), (46.72, 442, .35),
                   (59.18, 523, 0)]:
    chirp(t, hz, pan)

# A few audible wingbeats at takeoff, in close-up and during the landing.
for start, count, pan in [(5.12, 7, .07), (16.12, 5, -.29), (28.62, 4, -.38),
                          (32.62, 3, -.26), (47.62, 4, .32), (53.12, 6, 0)]:
    for j in range(count):
        rustle(start+j*.5, .186, .116*(1-.43*j/count), pan, .175)
for t, pan in [(5.12, -.22), (9.86, .28), (36.54, -.39), (47.43, -.44), (51.04, .29)]:
    rustle(t, 3.28, .074, pan, .058)
for side in [-1, 1]:
    rustle(38.82, 1.7, .091, side*.54, .15)
    rustle(39.23, 5.76, .034, side*.71, .34)
for j in range(26):
    play(39.2+j*.24+rng.uniform(-.072, .072), rng.choice([91, 96, 100, 103]),
         rng.uniform(.01, .033), 'bell', rng.uniform(-.48, .48))

stereo = array('h')
for i, (l, r) in enumerate(zip(left, right)):
    gain = 32000*min(1, (samples-i)/24000)
    stereo.append(round(gain*tanh(l*1.45)))
    stereo.append(round(gain*tanh(r*1.45)))
with wave.open('tide.wav','wb') as out:
    out.setparams((2,2,rate,0,'NONE','NONE'))
    out.writeframes(stereo.tobytes())
