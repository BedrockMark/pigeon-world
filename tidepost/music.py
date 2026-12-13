"""The Tide Post Office. Concert pitches, times in seconds. Render at 48 kHz."""
from pathlib import Path
import sys
import wave

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from tide_audio import Mix, RATE, clock, ease, hall
from tide_foley import spark
from sounds import soundscape


# Voicings are written from the cello up. The top string often holds a ninth.
CHORDS = {
    "D": (38, 57, 66), "D/F#": (42, 57, 74), "D/A": (45, 54, 74),
    "Bm": (47, 54, 74), "Bm/A": (45, 59, 66), "G": (43, 59, 74),
    "Em": (40, 55, 71), "Em/G": (43, 59, 76), "A": (45, 61, 69),
    "Asus": (45, 59, 74), "A/C#": (37, 57, 76), "Am": (45, 60, 76),
    "C": (48, 55, 76), "F#m": (42, 57, 73), "Bb": (46, 53, 74),
    "Gm": (43, 58, 74), "F": (41, 57, 72), "Dm": (38, 57, 65),
    "D9": (38, 54, 76), "B7": (47, 57, 75), "A7": (45, 55, 73),
}
# One trip out to sea and home, in 6/8. In the lullaby it is played half as fast.
WAVE = [(69, 1), (74, 2), (76, 1), (78, 2),
        (76, 1), (74, 2), (71, 1), (69, 2)]


def sing(m, part, start, notes, gain=.48, unit=1/3, transpose=0):
    for i, (pitch, beats) in enumerate(notes):
        length = unit * beats
        if pitch:
            dynamic = (1, .93, .78, 1.08, .88, .98, .8, .84)[i % 8]
            m.note(start, part, pitch + transpose, length*.98, dynamic*gain)
        start += length


def sweep(m, start, notes, gain=.26, step=.158, pan=-.37):
    for j, note in enumerate(notes):
        m.note(start + step*j, "harp", note, 1.56, gain*(1 if j == 0 else .81),
               pan * (1 - 2*j/(len(notes)-1)))


def chords(m, start, names, gain=.29, length=2, motion=0):
    for i, name in enumerate(names.split()):
        t = start + length*i
        if name == "-":
            continue
        pitches = CHORDS[name]
        for part, pitch, level in zip(("cello", "viola", "violin"), pitches, (1.1, .86, .69)):
            m.note(t, part, pitch, length+.04, gain*level)
        if motion:
            bass, middle, top = pitches
            m.note(t, "pluck", bass, .56, motion)
            m.note(t+length/2, "pluck", middle-12, .43, .76*motion)
            # The upbeats alternate between desks.
            for j, pitch in [(1, middle), (2, top), (4, top), (5, middle)]:
                m.note(t+length*j/6, "pizz" if j % 2 else "harp",
                       pitch, .44, motion*(.46 if j == 5 else .55))


def air_mail(m):
    chords(m, .14, "D9 D/A G Asus", .26, 1.96)
    sweep(m, .31, [50, 57, 62, 66, 69, 76], .18, .31)
    sing(m, "horn", 2.1, [(45, 2), (50, 3), (52, 1), (54, 2), (52, 2), (50, 1)], .35, .47)
    spark(m, 5.91, 86, .044, -.33, .58)
    sweep(m, 7.14, [57, 64, 69, 71, 76, 81], .28, .143)
    chords(m, 8, "D Bm G A", .36, motion=.38)
    sing(m, "clarinet", 8, WAVE, .57)
    sing(m, "flute", 12, [(79, 2), (78, 1), (76, 2), (74, 1),
                          (73, 3), (71, 1), (69, 2)], .51)
    sing(m, "violin", 10, [(71, 3), (69, 3), (67, 4), (71, 2), (69, 5)], .38)
    sweep(m, 15.75, [57, 64, 69, 73, 76], .28, .14)
    m.note(16.94, "pluck", 38, .64, .52)
    # Tiny clockwork while the paper folds. Leave the brass bell a bar to itself.
    for j, p in enumerate([50, 57, 62, 69, 54, 62, 66, 71, 55, 62, 67, 71]):
        m.note(18.94+j/3, "pluck" if j%4 == 0 else "pizz", p, .31, .34)
    sing(m, "clarinet", 20.06, [(62, 1), (66, 1), (69, 2), (0, 2), (67, 1), (71, 2), (69, 2)], .39)
    sweep(m, 23.39, [45, 52, 57, 64, 69, 73, 76, 81], .29)
    chords(m, 25, "D A/C# Bm G", .34, motion=.48)
    sing(m, "flute", 25, WAVE, .56)
    sing(m, "violin", 29, [(78, 1), (81, 2), (83, 2), (81, 1),
                           (79, 2), (76, 1), (74, 2)], .56)
    sweep(m, 30.96, [79, 74, 71, 67, 62, 59], .31, .23, .55)


def letter(m):
    chords(m, 33, "Em C D Bm", .29)
    sing(m, "horn", 35, [(47, 2), (52, 3), (55, 1), (54, 2), (50, 3), (45, 1)], .52)
    sweep(m, 37.3, [50, 54, 57, 62, 69, 74], .25, .18, .59)
    chords(m, 41, "G A", .24)
    sing(m, "clarinet", 40.38, [(66, 2), (71, 1), (69, 3), (67, 1), (64, 3), (61, 2)], .38)
    sweep(m, 44.82, [69, 64, 57, 52], .29, .13)
    chords(m, 46, "Bm Bm/A G Gm", .25)
    sing(m, "flute", 46.35, [(74, 2), (71, 3), (69, 2), (66, 4), (0, 2),
                           (67, 2), (69, 1), (71, 2), (70, 3)], .34)
    for j, pitch in enumerate([59, 62, 66, 69, 55, 62, 58, 62]):
        m.note(46+j, "harp", pitch, 1.67, .24)
    # The empty harbour borrows the parallel minor. Wind takes over at the shell.
    chords(m, 54, "Dm F Bb Am Gm", .26, 1.8)
    sing(m, "horn", 55.1, [(50, 3), (53, 2), (57, 2), (60, 2),
                          (58, 4), (57, 3), (53, 1), (50, 4)], .38, .35)
    sweep(m, 59.83, [69, 64, 60, 57], .18, .37)
    m.note(63, "cello", 38, 2.86, .22)
    m.note(64.72, "viola", 57, 1.52, .17)
    m.note(69.82, "harp", 50, 1.51, .32)


def found_sounds(m):
    chords(m, 71, "Gm Dm Bb", .18, 2.3)
    sing(m, "clarinet", 73.61, [(62, 1), (65, 2), (69, 4), (67, 2), (65, 3)], .27)
    # Returning F sharp changes the colour when the first boat forms.
    chords(m, 78, "G D/F# Em A7", .25, 1.75)
    sing(m, "flute", 78.13, [(67, 1), (71, 2), (74, 3), (76, 1), (78, 2), (74, 3),
                             (71, 2), (67, 1), (64, 3), (69, 5)], .42, 1.75/6)
    sweep(m, 82.05, [52, 59, 62, 67, 71, 76], .26)
    chords(m, 85, "D D/F# G Asus A", .2, 1.8, .42)
    sing(m, "clarinet", 85.25, [(66, 1), (69, 1), (74, 2), (0, 2),
                                (69, 1), (66, 2), (64, 1), (62, 2),
                                (67, 3), (71, 2), (74, 1), (76, 3),
                                (74, 2), (71, 1), (69, 4)], .43, .3)
    # An inverted response to the three drops. Play BETWEEN water impacts.
    chords(m, 94, "D Bm G A", .18)
    for j, notes in enumerate([[74, 69, 66], [71, 66, 62], [67, 62, 59], [69, 64, 61]]):
        for dt, pitch in zip((.04, .88, 1.78), notes):
            m.note(94+2*j+dt, "pizz", pitch, .24, .33)
    m.note(102.01, "pluck", 38, .62, .45)
    sing(m, "clarinet", 106.78, [(69, 1), (68, 1), (67, 1), (65, 1), (62, 3)], .4, .29)
    m.note(108.94, "pluck", 38, .48, .39)


def coming_in(m):
    sweep(m, 109.88, [50, 57, 62, 66, 69], .21, .115)
    sing(m, "clarinet", 110, WAVE, .35, .5, -12)
    chords(m, 110, "D G", .18, 3)
    # Three seconds per sweep. The beat accelerates as the town joins.
    for j, bass in enumerate([38, 43]):
        t = 116+3*j
        m.note(t, "cello", bass, 2.95, .32)
        for k in range(6):
            m.note(t+.5*k, "harp", bass+[12, 19, 24, 28, 24, 19][k], 1.23, .26)
        m.note(t+1.5, "horn", bass+12, 1.41, .36)
    chords(m, 122, "Bm D/A G A7", .33, motion=.4)
    sing(m, "violin", 122, [(66, 2), (69, 1), (71, 3), (74, 3), (76, 3),
                            (79, 2), (78, 1), (76, 2), (74, 1), (73, 4), (69, 1)], .48)
    sweep(m, 129.14, [52, 57, 61, 64, 69, 73, 76, 81], .38, .108)
    chords(m, 130, "D A/C# Bm D/A G D/F#", .38, 1.5, .51)
    sing(m, "flute", 130, WAVE, .52, .25)
    sing(m, "violin", 130, WAVE, .56, .25)
    sing(m, "horn", 130, [(50, 4), (54, 2), (52, 3), (45, 3), (47, 3), (50, 3),
                           (54, 2), (57, 4), (59, 3), (55, 3), (54, 6)], .46, .25)
    sing(m, "violin", 133, [(78, 2), (81, 2), (83, 2), (81, 3), (78, 3),
                            (79, 3), (76, 2), (74, 1), (78, 3), (76, 3)], .63, .25)
    sweep(m, 134.18, [81, 78, 74, 69, 66, 62, 57], .35, .14, .45)
    sweep(m, 137.41, [54, 57, 62, 66, 69, 74, 78], .32, .18)
    # Thin the orchestra so the crest and the long undertow stay audible.
    chords(m, 139, "Em Gm D/A A", .31)
    sing(m, "horn", 139, [(52, 3), (55, 3), (58, 3), (55, 2), (50, 3), (54, 2), (57, 5)], .4)
    sing(m, "flute", 141.39, [(79, 3), (77, 2), (76, 2), (74, 3), (73, 4)], .3)
    chords(m, 147, "D9 Bm G", .22)
    sweep(m, 147, [50, 57, 62, 66, 69, 74, 81], .28, .248, .5)
    m.note(152.35, "clarinet", 69, 1.27, .21)


def rain_letter(m):
    chords(m, 154, "Em Asus", .31, 1.75)
    sweep(m, 156.5, [52, 57, 62, 64, 69, 74, 76], .36, .146)
    # Hold a breath before the fluke hits the underside of the sea at 158.24.
    sweep(m, 158.29, [50, 57, 62, 66, 69, 74, 78, 81], .43, .084)
    chords(m, 158.35, "D G Bm A", .34, 2.15)
    sing(m, "violin", 158.45, [(81, 3), (78, 3), (76, 1), (74, 2), (71, 3),
                               (74, 3), (78, 2), (76, 1), (73, 3), (69, 2)], .46, .35)
    sing(m, "horn", 159, [(50, 3), (54, 2), (55, 3), (59, 2), (57, 3)], .37, .49)
    chords(m, 167, "D Bm G", .31)
    sing(m, "flute", 167, WAVE, .43)
    sing(m, "clarinet", 169, [(66, 2), (62, 3), (64, 1), (67, 3), (71, 3)], .36)
    chords(m, 173, "Asus D", .23, 2.5)
    sweep(m, 173.02, [57, 62, 64, 69], .22, .34)
    sing(m, "clarinet", 173.86, [(69, 1), (67, 1), (64, 2), (62, 3)], .33, .38)
    sweep(m, 176.97, [50, 57, 62, 66, 74], .2, .244)
    spark(m, 178.52, 86, .048, .05, .45)


def render():
    m = Mix()
    m.music = np.zeros((180*RATE, 2), np.float32)
    m.effects = np.zeros_like(m.music)
    for section in (air_mail, letter, found_sounds, coming_in, rain_letter):
        section(m)
    soundscape(m)
    for t, length, gain in [(33.7, 1.7, .69), (41.6, 1.6, .8), (71.8, 2.4, .6),
                            (78.8, 1.84, .73), (86.1, 3.4, .65), (94.4, 6.9, .71),
                            (130, 8.5, .85), (140.1, 6, .72), (148, 3.5, .56)]:
        m.ride(t, t+length, gain, .35)
    wet = hall(m.music+.54*m.effects, np.random.default_rng(122))
    mix = m.music + m.effects + wet
    for start in range(0, 180, 6):
        section = mix[start*RATE:(start+6)*RATE]
        print('%3ds  RMS %5.1f dB  peak %5.1f dB' %
              (start, 10*np.log10(np.mean(section**2)), 20*np.log10(np.max(np.abs(section)))))
    mix[:RATE] *= ease(clock(1)/.35)[:, None]
    mix[-RATE:] *= ease(1-clock(1))[:, None]
    pcm = np.rint(29200*np.tanh(mix*1.27)).astype('<i2')
    with wave.open(str(HERE/'public'/'tidepost.wav'), 'wb') as out:
        out.setparams((2, 2, RATE, 0, 'NONE', 'NONE'))
        out.writeframes(pcm.tobytes())


if __name__ == '__main__':
    render()
