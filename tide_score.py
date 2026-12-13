"""Light Symphony. A one-minute score for Star Tide, in concert pitch."""
from pathlib import Path
import sys

# Blender's script runner omits the script directory from the import path.
if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from tide_audio import Mix
from tide_cues import COOS
from tide_foley import effects, spark


def phrase(mix, part, t, notes):
    """Play (MIDI pitch, seconds to next beat, dynamic). Zero is a rest."""
    for pitch, length, level in notes:
        if pitch:
            mix.note(t, part, pitch, length, level)
        t += length


def strings(mix, t, length, level, bass, middle, top):
    for part, pitch, gain in [('cello', bass, 1.18), ('viola', middle, .84),
                              ('violin', top, .79)]:
        mix.note(t, part, pitch, length, level*gain)


def harp(mix, t, step, notes, level, pan=-.45, end_pan=-.45):
    for i, pitch in enumerate(notes):
        side = pan + (end_pan-pan)*i/(len(notes)-1)
        mix.note(t+i*step, 'harp', pitch, 1.24, level*(1 if i == 0 else .78), side)


def waltz(mix, t, bass, low, high, level):
    # The plucked cellos push off the roof. The violins mark the next two flaps.
    mix.note(t, 'pluck', bass, .62, level)
    for beat, weight in [(.49, .68), (1.01, .51)]:
        mix.note(t+beat, 'pizz', low, .32, level*weight)
        mix.note(t+beat+.018, 'pizz', high, .32, level*weight*.87)


def rooftop(mix):
    # Dipper's little upward fourth. Pip tries it in the clarinet.
    harp(mix, .04, .082, [55, 62, 67, 71], .39)
    spark(mix, .08, 86, .085, 0)
    spark(mix, .37, 91, .069, 0)
    phrase(mix, 'clarinet', .34, [(62, .22, .46), (67, .35, .62), (71, .22, .54)])
    # The lamp drops to Pip's right, then teases him up off his toes.
    harp(mix, 1.4, .132, [79, 76, 74, 71, 67], .32, .02, .44)
    spark(mix, 1.54, 88, .043, .14)
    spark(mix, 1.94, 79, .052, .44)
    mix.note(2, 'pluck', 43, .72, .56)
    phrase(mix, 'clarinet', 2.03, [
        (69, .21, .43), (71, .25, .57), (74, .57, .61), (0, .16, 0),
        (72, .34, .49), (71, .18, .38), (69, .44, .51)])
    for t, p in [(2.5, 62), (2.97, 67), (3.52, 54), (3.96, 60), (4.26, 62)]:
        mix.note(t, 'pizz', p, .29, .39)
    mix.note(3.48, 'pluck', 38, .85, .58)
    mix.note(3.88, 'viola', 66, .87, .28)
    harp(mix, 4.12, .105, [54, 57, 62, 66, 69, 74], .38, .19, .41)
    spark(mix, 4.59, 90, .069, .37)
    mix.note(4.81, 'pluck', 50, .19, .46)


def climb(mix):
    # Three beats per bar at 120. Pip's turn takes the tune from flute to strings.
    for i, chord in enumerate([(43, 59, 62, .76), (42, 57, 62, .65), (40, 55, 62, .61),
                               (38, 57, 66, .65), (48, 59, 64, .69), (47, 55, 62, .55),
                               (45, 60, 64, .49)]):
        waltz(mix, 5+i*1.5, *chord)
    for i, chord in enumerate([(43, 59, 74), (42, 57, 69), (40, 59, 67), (38, 60, 66)]):
        strings(mix, 5+i*1.5, 1.5, .33, *chord)
    phrase(mix, 'flute', 4.96, [
        (74, .28, .58), (79, .76, .76), (83, .24, .63), (81, .26, .54),
        (78, .72, .68), (74, .48, .52), (71, .26, .47),
        (76, .76, .68), (74, .25, .52), (71, .49, .57),
        (69, .73, .62), (71, .24, .51), (72, .28, .48), (74, .25, .56)])
    harp(mix, 7.76, .133, [59, 64, 67, 71, 74], .31)
    phrase(mix, 'clarinet', 8, [(64, .99, .38), (67, .5, .36), (66, 1.44, .40)])
    phrase(mix, 'violin', 11, [
        (76, .75, .66), (79, .25, .59), (83, .50, .64),
        (81, .51, .63), (79, .50, .56), (74, .49, .51),
        (76, .68, .53), (72, .30, .47), (69, .52, .42)])
    phrase(mix, 'viola', 11, [(64, 1.5, .34), (62, 1.5, .35), (60, 1.5, .32)])
    phrase(mix, 'cello', 11, [(48, 1.5, .42), (47, 1.5, .4), (45, 1.5, .36)])
    harp(mix, 11.61, .245, [79, 76, 72, 67, 62, 59, 55, 50], .39, .45, -.48)
    spark(mix, 11.62, 91, .054, .41)
    spark(mix, 12.17, 88, .047, -.04)
    spark(mix, 13.48, 86, .066, -.48)
    harp(mix, 14.17, .134, [57, 60, 64, 69, 72, 76, 81], .31, -.54, .03)
    spark(mix, 14.93, 93, .056, .03)
    # Out of the clouds. Leave space for the coo and the first distant reply.
    mix.note(15.49, 'pluck', 38, .9, .56)
    mix.note(15.5, 'viola', 57, 2.44, .24)
    phrase(mix, 'clarinet', 16.13, [(69, .33, .51), (67, .41, .45), (66, .84, .38)])
    mix.note(16.44, 'cello', 50, 1.51, .38)
    mix.note(17.1, 'violin', 72, .89, .25)


def greeting(mix):
    # Marina takes a much longer breath. The fourth returns low in the horn.
    for t, length, level, chord in [
        (18, 3, .29, (40, 59, 67)), (21, 3, .42, (48, 55, 71)),
        (24, 1.5, .38, (47, 55, 74)), (25.5, 1.5, .39, (40, 59, 67)),
        (27, 1.5, .35, (45, 60, 67)), (28.5, 1.31, .29, (38, 57, 66))]:
        strings(mix, t, length, level, *chord)
    phrase(mix, 'horn', 19.47, [
        (47, .58, .42), (52, .95, .53), (55, 1.42, .71), (59, .55, .60),
        (57, .48, .53), (0, .55, 0), (55, .99, .56), (50, .51, .49),
        (52, 1.47, .55), (48, .96, .45), (52, .56, .45), (50, .94, .36)])
    harp(mix, 20.91, .182, [48, 55, 60, 64, 67, 71, 76], .46)
    spark(mix, 22.24, 95, .047, .58)
    phrase(mix, 'flute', 24.12, [
        (71, .38, .44), (74, .75, .55), (79, .25, .49), (76, 1.01, .49),
        (74, .47, .41), (72, .77, .46), (71, .25, .4), (69, .54, .44), (66, .71, .35)])
    harp(mix, 26.96, .34, [57, 64, 67, 72], .31)
    # Nose to nose. The strings thin out for the exchange of nods and coos.
    mix.note(29.99, 'pluck', 43, .75, .46)
    mix.note(30.04, 'viola', 59, 1.4, .22)
    harp(mix, 30.77, .136, [55, 62, 67], .31)
    mix.note(31.05, 'pizz', 71, .27, .38)
    mix.note(31.53, 'pluck', 48, .55, .36)
    mix.note(31.72, 'pizz', 64, .31, .30)
    phrase(mix, 'clarinet', COOS[4]+.39, [(67, .26, .45), (71, .25, .48), (72, .76, .55)])


def wish(mix):
    # Follow the lamp from the two faces to the blowhole.
    strings(mix, 33, 1.5, .32, 45, 60, 64)
    strings(mix, 34.5, 1.5, .37, 38, 57, 66)
    phrase(mix, 'flute', 33.78, [
        (69, .47, .4), (72, .25, .44), (74, .74, .53), (78, .27, .52), (81, .48, .57)])
    harp(mix, 34.48, .244, [50, 57, 62, 66, 69, 74, 78], .41, -.04, .31)
    mix.note(36, 'cello', 43, 1.42, .38)
    mix.note(36, 'viola', 60, 1.46, .26)
    phrase(mix, 'violin', 36, [(79, .58, .45), (76, .46, .38), (72, .46, .30)])
    spark(mix, 36.64, 91, .06, .28)
    # Dipper's trail disappears. Hold the suspension, resolve, then a rest.
    strings(mix, 37.5, .93, .22, 38, 60, 69)
    phrase(mix, 'clarinet', 37.51, [(67, .52, .37), (66, .39, .31)])
    mix.note(38.39, 'pluck', 38, .22, .37)


def fountain(mix):
    # The spout opens at 38.75. All desks take Pip's tune at the first jet.
    harp(mix, 38.76, .056, [50, 55, 59, 62, 67, 71, 74, 79, 83], .52, .08, .27)
    for i, (bass, mid, high) in enumerate([(43, 59, 67), (42, 57, 62),
                                           (40, 55, 64), (38, 60, 66)]):
        t = 39 + i*1.5
        mix.note(t, 'cello', bass, 1.5, .57)
        mix.note(t, 'viola', mid, 1.5, .44)
        mix.note(t, 'violin', high, 1.5, .35)
        waltz(mix, t, bass, mid, high, .55)
    phrase(mix, 'violin', 39, [
        (74, .25, .63), (79, .75, .82), (83, .25, .70), (81, .25, .68),
        (78, .75, .77), (74, .5, .66), (71, .25, .57),
        (76, .75, .76), (79, .25, .71), (84, .5, .79),
        (81, .75, .72), (78, .25, .59), (74, .49, .54)])
    phrase(mix, 'horn', 39, [(55, 1.04, .62), (59, .46, .51), (57, 1.48, .56),
                             (60, .96, .66), (55, .54, .53), (50, 1.34, .55)])
    phrase(mix, 'flute', 39.25, [
        (79, 1, .46), (81, .25, .41), (86, .75, .44), (81, .51, .46), (78, .24, .37),
        (79, .74, .48), (83, .26, .43), (84, .5, .49), (81, .75, .46), (78, .46, .37)])
    harp(mix, 40.47, .18, [54, 57, 62, 66, 69, 74, 78, 81], .41, .18, -.51)
    harp(mix, 41.99, .18, [52, 55, 60, 64, 67, 72, 76, 79], .45, -.08, .58)
    harp(mix, 43.51, .195, [81, 78, 74, 72, 69, 66, 62], .39, .34, -.42)
    # The whale turns away. A borrowed minor chord under Pip's goodbye.
    strings(mix, 45, 1.5, .35, 43, 59, 67)
    strings(mix, 46.5, 1.5, .30, 48, 57, 63)
    phrase(mix, 'clarinet', 45, [(71, .77, .5), (69, .23, .39), (67, .54, .47)])
    mix.note(47.29, 'harp', 67, .67, .36)


def home(mix):
    # Descend through the paper layers. The tune comes back down in thirds.
    for i, chord in enumerate([(40, 55, 59, .58), (38, 54, 59, .54), (48, 55, 64, .61),
                               (47, 55, 62, .59), (45, 57, 60, .47)]):
        waltz(mix, 48+1.5*i, *chord)
    phrase(mix, 'violin', 48, [
        (79, .74, .65), (76, .28, .54), (71, .49, .55),
        (78, .74, .61), (74, .27, .52), (71, .48, .49),
        (76, .72, .57), (72, .28, .49), (67, .52, .50), (71, 1.43, .47)])
    phrase(mix, 'viola', 48, [(64, 1.5, .35), (62, 1.5, .31), (60, 1.5, .3), (59, 1.5, .28)])
    phrase(mix, 'cello', 48, [(40, 1.5, .38), (38, 1.5, .36), (48, 1.5, .35), (47, 1.5, .34)])
    harp(mix, 48.41, .18, [79, 76, 71, 67, 64, 59], .34, -.05, -.52)
    harp(mix, 49.94, .18, [59, 62, 66, 71, 74, 78], .33, -.45, .37)
    spark(mix, 49.54, 86, .052, -.36)
    spark(mix, 50.36, 90, .054, .09)
    spark(mix, 51.04, 91, .063, .45)
    phrase(mix, 'clarinet', 51, [
        (67, .51, .46), (69, .25, .4), (72, .75, .53),
        (71, .74, .56), (69, .24, .46), (67, .52, .48),
        (64, .46, .44), (69, .42, .52), (66, .59, .44)])
    strings(mix, 54, .83, .28, 45, 60, 64)
    strings(mix, 54.86, .74, .29, 38, 57, 66)
    harp(mix, 54.91, .139, [74, 69, 66, 62, 57], .38, .4, .07)
    # Touchdown. Answer the opening clarinet as the star returns to the hat.
    mix.note(55.75, 'pluck', 43, .85, .74)
    strings(mix, 55.76, 1.22, .29, 43, 59, 67)
    phrase(mix, 'clarinet', 55.8, [
        (62, .39, .48), (67, .68, .56), (71, .27, .53), (69, .59, .48)])
    harp(mix, 56.4, .25, [55, 59, 62, 67, 71, 74], .38, .41, .01)
    strings(mix, 57.04, .82, .24, 38, 60, 66)
    strings(mix, 58, 1.21, .30, 43, 59, 67)
    for t, p, level in [(58, 67, .53), (58.25, 74, .37), (58.59, 71, .42)]:
        mix.note(t, 'pizz', p, .35, level)
        spark(mix, t, p+12, .083, 0)
    mix.note(59.5, 'pluck', 55, .29, .46)
    spark(mix, 59.5, 91, .091, -.09, decay=.16)


if __name__ == '__main__':
    mix = Mix()
    rooftop(mix)
    climb(mix)
    greeting(mix)
    wish(mix)
    fountain(mix)
    home(mix)
    # Leave room at the front of the mix for the fountain and Pip's voice.
    mix.ride(39, 44.95, .82, .27)
    for t in COOS:
        mix.ride(t, t+.30, .78, .115)
    effects(mix)
    mix.write()
