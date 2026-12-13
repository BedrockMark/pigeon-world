"""Instruments and stereo mix for Star Tide. Times are in seconds."""
from functools import cache
from math import sqrt, tau
from pathlib import Path
import subprocess
import wave

import numpy as np


RATE = 48000
ROOT = Path(__file__).resolve().parent

# Each FLAC holds equal-length notes in this order. Middle C = 60.
# Leave the centre of the stage open for the puppets.
INSTRUMENTS = {
    'violin': (-.42, (62, 66, 69, 72, 76, 79, 83)),
    'viola':  ( .12, (52, 55, 59, 62, 65, 69)),
    'cello':  ( .34, (36, 40, 43, 47, 50, 53, 57, 60)),
    'pluck':  ( .17, (36, 40, 43, 47, 50, 53, 57)),  # pizzicato cellos
    'pizz':   (-.36, (55, 59, 62, 66, 69, 72, 76)),  # pizzicato violins
    'horn':   ( .23, (43, 50, 53, 57, 60)),
    'flute':  (-.12, (64, 69, 72, 76, 81, 84)),
    'clarinet': (.09, (58, 62, 65, 70, 74, 77)),
    'harp':   (-.48, (45, 48, 52, 55, 59, 62, 65, 69, 72, 76, 79)),
}


@cache
def recordings(part):
    file = ROOT / 'orchestra' / f'{part}.flac'
    raw = subprocess.check_output([
        'ffmpeg', '-v', 'error', '-i', str(file), '-ar', str(RATE),
        '-ac', '2', '-f', 'f32le', '-',
    ])
    return np.frombuffer(raw, '<f4').reshape(len(INSTRUMENTS[part][1]), -1, 2)


def clock(seconds):
    return np.arange(round(seconds * RATE)) / RATE


def ease(x):
    x = np.clip(x, 0, 1)
    return x*x*(3 - 2*x)


def hall(dry, rng):
    """Stereo early reflections and a diffuse tail. Treble dies away first."""
    mono = dry.mean(axis=1)
    t = clock(2.1)
    size = 1 << (len(mono) + len(t) - 1).bit_length()
    source = np.fft.rfft(mono, size)
    wet = np.empty_like(dry)
    for channel in range(2):
        noise = rng.standard_normal(len(t))
        warm = np.convolve(noise, np.hanning(13)/6, 'same')
        ir = (warm + .48*noise*np.exp(-5*t)) * ease((t-.024)/.055) * np.exp(-3.45*t)
        ir *= .22 / np.linalg.norm(ir)
        for delay, gain in [(.017, .115), (.031, -.078), (.046, .064), (.068, .048)]:
            ir[round((delay + rng.uniform(-.004, .004))*RATE)] += gain
        wet[:, channel] = np.fft.irfft(source * np.fft.rfft(ir, size), size)[:len(mono)]
    return wet


class Mix:
    def __init__(self):
        self.music = np.zeros((60*RATE, 2), dtype=np.float32)
        self.effects = np.zeros_like(self.music)
        self.players = np.random.default_rng(72)
        self.foley = np.random.default_rng(28)

    def add(self, start, sound, level, pan=0, *, music=False):
        track = self.music if music else self.effects
        first = round(start * RATE)
        lo, hi = max(0, -first), min(len(sound), len(track)-first)
        if lo >= hi:
            return
        samples = sound[lo:hi]
        if samples.ndim == 1:
            samples = samples[:, None]
        gains = np.array([sqrt(1-pan), sqrt(1+pan)]) * level
        track[first+lo:first+hi] += samples * gains

    def note(self, start, part, pitch, duration, level, pan=None):
        seat, keys = INSTRUMENTS[part]
        index = min(range(len(keys)), key=lambda i: abs(keys[i]-pitch))
        sample = recordings(part)[index]
        speed = 2**((pitch-keys[index] + self.players.uniform(-.022, .022))/12)
        start += self.players.uniform(-.009, .009)
        level *= self.players.uniform(.96, 1.04)

        # Bow changes overlap the beat. Tongued notes speak much faster.
        bowed = part in ('violin', 'viola', 'cello')
        plucked = part in ('pluck', 'pizz', 'harp')
        if bowed:
            attack = min(.23, duration*.38)
            release = min(.24, duration*.42)
            offset = self.players.uniform(0, .36)
        elif plucked:
            attack, release, offset = .003, .09, 0
        else:
            attack, release, offset = (.105 if part == 'horn' else .042), .093, 0
        lead = attack*.53
        length = duration + lead + release*.55
        length = min(length, (len(sample)/RATE - offset)/speed)
        t = clock(length)
        pos = (offset + t*speed)*RATE
        grid = np.arange(len(sample))
        sound = np.column_stack([np.interp(pos, grid, ch) for ch in sample.T])
        env = ease(t/attack) * ease((length-t)/release)
        if not plucked:
            env *= .79 + .21*np.sin(.5*tau*t/length)
        if not bowed:
            level *= sqrt(2)  # FFmpeg spreads each mono take across two channels.
        self.add(start-lead, sound*env[:, None], level, seat if pan is None else pan,
                 music=True)

    def ride(self, start, end, gain, ramp):
        """Move the music fader into and out of a cue."""
        first = round((start-ramp)*RATE)
        t = clock(end-start + 2*ramp)
        weight = ease(t/ramp) * ease((t[-1]-t)/ramp)
        self.music[first:first+len(t)] *= (1 + (gain-1)*weight[:, None])

    def write(self):
        dry = self.music + self.effects
        mix = dry + hall(self.music + .65*self.effects, np.random.default_rng(42))
        # Let the last note ring under the wink, then close on the last frame.
        fade = ease(1 - clock(.28)/.28)
        mix[-len(fade):] *= fade[:, None]
        pcm = np.rint(30000 * np.tanh(mix*1.12)).astype('<i2')
        with wave.open(str(ROOT/'tide.wav'), 'wb') as out:
            out.setparams((2, 2, RATE, 0, 'NONE', 'NONE'))
            out.writeframes(pcm.tobytes())
