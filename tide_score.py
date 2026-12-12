"""Star Tide. A music-box waltz in 30 two-second bars."""
from array import array
from functools import lru_cache
from math import exp, sin, tanh, tau
import wave

rate = 48000
track = array('f', [0]) * (60*rate)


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


def play(t, pitch, level, instrument='bell'):
    start = round(t*rate)
    for i,v in enumerate(voice(pitch,instrument)[:len(track)-start],start):
        track[i] += level*v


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
    play(t,pitch,.24,'call')
for t in [4.8,38.9,55.83,58]:
    play(t,43,.22,'spring')
for i,pitch in enumerate([72,76,79,84,88,91,96]):
    play(39+i*.093,pitch,.095)
for t,pitch in [(58.26,88),(58.6,91),(59.5,96)]:
    play(t,pitch,.1)
with wave.open('tide.wav','wb') as out:
    out.setparams((1,2,rate,0,'NONE','NONE'))
    out.writeframes(array('h',(round(32000*tanh(v*1.45)*min(1,(len(track)-i)/24000))
                               for i,v in enumerate(track))).tobytes())
