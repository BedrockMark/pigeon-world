"""Synthesize a music box, plucked bass and two springy impacts."""
import math
import wave
from array import array
from pathlib import Path

rate = 48000
mix = [0.0] * (6 * rate)


def note(frame, midi, level, decay=.36, slide=0):
    start = round((frame - 1) * rate / 20)
    freq = 440 * 2 ** ((midi - 69) / 12)
    for i in range(min(len(mix) - start, int(rate * decay * 7))):
        t = i / rate
        phase = math.tau * (freq*t + slide*.055*(1-math.exp(-t/.055)))
        tone = math.sin(phase) + .32*math.sin(2.01*phase) + .13*math.sin(4.13*phase)
        mix[start+i] += level * tone * min(1,t*160) * math.exp(-t/decay)


for frame, bass, chord in [(1,48,[64,67,71]), (21,45,[64,67,72]),
                           (41,41,[60,64,69]), (61,43,[62,65,71]),
                           (86,48,[64,67,72])]:
    note(frame,bass,.21,.42)
    for n, key in enumerate(chord):
        note(frame+n*2,key,.075,.48)

for frame, key in [(6,79),(11,76),(16,74),(21,72),(28,79),(33,84),
                   (43,81),(48,84),(53,88),(57,91),(77,86),
                   (86,84),(89,88),(92,91),(95,96),(109,91),(111,96)]:
    note(frame,key,.115,.24)
for frame in (68,86):
    note(frame,43,.28,.105,330)
    note(frame,65,.16,.13,-210)

samples = array('h')
for i,value in enumerate(mix):
    fade = min(1,(len(mix)-i)/rate/.33)
    samples.append(round(30500*math.tanh(value)*fade))
with wave.open(str(Path(__file__).with_name('score.wav')), 'wb') as out:
    out.setparams((1,2,rate,0,'NONE','NONE'))
    out.writeframes(samples.tobytes())
