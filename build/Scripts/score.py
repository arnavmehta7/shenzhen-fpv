"""Futian After Dark • original 120 BPM stereo score. No samples."""

import numpy as np
from scipy import signal as dsp
from scipy.io import wavfile
from pathlib import Path

sr = 48000
length = 35
N = sr * length
rng = np.random.default_rng(1758)
pi = np.pi
drums, low, pads, notes, fx = [np.zeros((2, N), np.float32) for _ in range(5)]


def tme(d):
    return np.arange(round(d * sr)) / sr


def place(track, start, a, gain=1, pan=0):
    i = round(start * sr)
    n = min(N - i, len(a))
    if n <= 0 or i < 0:
        return
    track[0, i : i + n] += gain * np.sqrt(1 - pan) * a[:n]
    track[1, i : i + n] += gain * np.sqrt(1 + pan) * a[:n]


def filt(a, hz, typ="lowpass", order=2):
    return dsp.sosfilt(dsp.butter(order, hz, fs=sr, btype=typ, output="sos"), a)


def air(t, lo, hi):
    a = filt(rng.normal(size=t.shape), [lo, hi], "bandpass")
    return a / np.std(a)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(t, a, r):
    return np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / r, 0, 1)


def tone(k, t):
    return 2 * pi * hz(k) * t


def kick(at, g=1):
    t = tme(0.43)
    body = np.sin(
        2 * pi * (49 * t + 2.66 * (1 - np.exp(-t * 41)) + 0.24 * (1 - np.exp(-t * 376)))
    )
    a = body * np.exp(-t * 10.7) + 0.21 * air(t, 1200, 6000) * np.exp(-t * 380)
    place(drums, at, np.tanh(1.46 * a) * env(t, 0.0006, 0.06), 0.56 * g)


def snare(at, g=1):
    t = tme(0.34)
    r = air(t, 1100, 9000)
    z = air(t, 440, 2600)
    a = (
        0.23
        * np.sin(2 * pi * (176 * t + 0.54 * (1 - np.exp(-t * 75))))
        * np.exp(-t * 22)
    )
    a += 0.116 * r * np.exp(-t * 20) + 0.103 * z * np.exp(-t * 26)
    for x in [0, 0.008, 0.018]:
        a += 0.126 * r * np.where(t > x, np.exp(-(t - x) * 260), 0)
    place(drums, at, a * env(t, 0.0007, 0.08), 0.77 * g)


def cym(at, g=0.07, decay=42, pan=0.05):
    t = tme(min(1.6, 8 / decay))
    a = air(t, 6500, 14800) * np.exp(-decay * t) * env(t, 0.0015, 0.01)
    place(drums, at, a, g, pan)


def bass(at, m, d, g):
    t = tme(d)
    a = tone(m, t)
    v = (
        np.sin(a)
        + 0.3 * np.sin(2 * a)
        + 0.22 * np.sin(3 * a)
        + 0.16 * np.sin(4 * a) * np.exp(-t * 9)
    )
    place(low, at, np.tanh(1.12 * v) * env(t, 0.007, 0.06), 0.265 * g)


def chord(at, ch, d, g):
    t = tme(d + 0.58)
    for j, m in enumerate(ch):
        for k in [-1, 1]:
            ph = (
                tone(m, t) * (1 + k * (0.0016 + 0.0003 * j))
                + 0.036 * np.sin(t * 10 + k * 2.2)
                + rng.uniform(-pi, pi)
            )
            v = sum(np.sin(n * ph) / n**1.36 for n in range(1, 8))
            place(
                pads,
                at,
                v * env(t, 0.19, 0.65) * (0.86 + 0.12 * np.sin(t * 3 + 2 * j)),
                g * 0.047,
                k * 0.64,
            )


def pluck(at, m, g=1, d=0.8, pan=0.0, soft=False):
    t = tme(d)
    a = tone(m, t)
    f = np.exp(-t * (5.6 if not soft else 2.9))
    s = (
        np.sin(a + 0.87 * f * np.sin(2 * a))
        + np.sin(1.002 * a) * 0.33
        + 0.25 * np.sin(2.004 * a) * f
        + 0.16 * f * np.sin(3.01 * a)
    )
    place(notes, at, s * env(t, 0.004, 0.07) * f, 0.112 * g, pan)


def rush(at, d, g, pan=0):
    t = tme(d)
    n = air(t, 280, 3900) * 0.73 + air(t, 55, 460) * 0.5 + air(t, 4500, 10800) * 0.23
    place(
        fx, at, n * env(t, 0.16, 0.1) * np.exp(-(((t / d - 0.67) / 0.205) ** 2)), g, pan
    )


def crash(at, g=1):
    t = tme(2.02)
    place(
        fx,
        at,
        air(t, 3600, 12200) * np.exp(-t * 2.65) * env(t, 0.008, 0.34),
        0.086 * g,
        -0.27,
    )
    place(
        fx,
        at,
        np.sin(2 * pi * (38 * t + 2.1 * (1 - np.exp(-t * 8))))
        * np.exp(-t * 3.9)
        * env(t, 0.005, 0.44),
        0.31 * g,
    )


# F-sharp minor with open ninths and a luminous Dmaj7 resolution
F = (30, [49, 56, 57, 61, 68])
D = (26, [50, 57, 61, 64, 69])
A = (33, [49, 52, 59, 64, 69])
E = (28, [47, 54, 59, 64, 68])
Bm = (35, [47, 54, 57, 62, 66])
Cs = (25, [49, 56, 59, 64, 68])
chords = [F, D, A, E, F, D, A, E, F, D, A, E, Bm, D, E, Cs, D, A, E, F]
times = [0, 2, 4, 6, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 26, 26.5, 27, 29, 31, 33, 35]
for j, (root, ch) in enumerate(chords):
    at = times[j]
    d = times[j + 1] - at
    chord(at, ch, d, 1.02 if at < 7 else 0.9 if at < 27 else 1.24)
    if at < 7 or at >= 27:
        bass(at, root, d - 0.025, 0.83 if at < 7 else 1)
    else:
        for off, note, dur, velocity in [
            (0, 0, 0.218, 0.86),
            (0.25, 0, 0.43, 1.15),
            (0.75, 12, 0.235, 0.89),
            (1, 0, 0.34, 1.0),
            (1.375, 7, 0.20, 0.77),
            (1.75, 0, 0.22, 1),
        ]:
            if off < d:
                bass(at + off, root + note, min(d - off, dur), velocity)
    # Eight and sixteen-note stepping ostinato
    seq = [0, 1, 2, 1, 3, 2, 4, 1, 2, 3, 1, 2, 4, 3, 2, 1]
    step = 0.25 if at < 4 or 27 <= at < 31 else 0.125
    for i in range(round(d / step)):
        if j == 19 and i > 3:
            break
        x = at + i * step
        si = seq[i]
        pluck(
            x,
            ch[si] + (12 if si < 2 else 0),
            (0.46 if i % 2 == 0 else 0.24) * (0.91 if at < 19 else 1.03),
            0.4,
            (-1) ** i * 0.43,
        )
# recurring bell hook, stretched and reharmonized over the last skyline
for at, seq, g in [
    (0, [73, 76, 80, 78, 76, 73], 0.92),
    (4, [76, 80, 83, 81, 80, 76], 0.78),
    (7, [73, 76, 80, 78, 76, 73], 0.92),
    (11, [76, 80, 83, 81, 80, 76], 0.86),
    (15, [73, 76, 80, 78, 76, 73], 1),
    (19, [76, 80, 83, 81, 80, 76], 1),
    (23, [78, 81, 85, 83, 81, 80], 1.06),
    (27, [81, 85, 88, 85, 83, 80], 0.88),
    (31, [80, 76, 71, 73, 68, 66], 0.81),
]:
    for (j, x), m in zip(enumerate([0, 0.375, 0.75, 1.5, 2.25, 2.875]), seq):
        if at + x < 34:
            pluck(
                at + x,
                m,
                g * (1 if j in (0, 3) else 0.73),
                1.23,
                (-1) ** j * 0.13,
                True,
            )
kick(0)
crash(0, 0.71)
for at in [1, 2, 2.75, 3.5, 4, 4.5, 5, 5.5, 6, 6.375]:
    kick(at, 0.77)
for i in range(24):
    cym(1 + i * 0.25, 0.026 + 0.0015 * i, 27 if i % 2 else 50, (-1) ** i * 0.36)
for j in range(40):
    at = 7 + 0.5 * j
    if at < 26.4:
        kick(at, 0.99)
    if j % 2 and at < 26.5:
        snare(at, 0.98)
    if j % 4 == 3 and at < 26:
        snare(at + 0.375, 0.31)
    if j % 8 == 7 and at < 26:
        kick(at + 0.25, 0.64)
    for k in range(4):
        if at + 0.125 * k > 26.76:
            continue
        cym(
            at + 0.125 * k + (0.009 if k % 2 else 0),
            [0.028, 0.017, 0.062, 0.023][k] * rng.uniform(0.88, 1.1),
            [53, 69, 21, 72][k],
            [-0.28, 0.31, 0.09, 0.4][k],
        )
for i in range(12):
    snare(25 + i * 0.125, 0.22 + 0.035 * i)
for at in [7, 15, 19, 27, 33]:
    crash(at, 1 if at in [7, 27] else 0.65)
for at in [27, 28, 29, 30, 31, 31.75, 32.5, 33]:
    kick(at, 0.88)
for at in [27.5, 28.5, 29.5, 30.5, 31.5, 32.5]:
    snare(at, 0.63)
for i in range(24):
    cym(27 + i * 0.25, 0.047 if i % 2 else 0.02, 24, (-1) ** i * 0.42)
for at, d, g, p in [
    (0, 1.5, 0.055, 0.07),
    (3.75, 4.83, 0.126, 0),
    (8.77, 0.81, 0.047, -0.68),
    (10, 1.1, 0.055, 0.58),
    (13.28, 2.54, 0.094, -0.37),
    (14.85, 1.3, 0.061, 0.49),
    (17.8, 1.86, 0.066, 0.05),
    (22.3, 5.6, 0.119, 0.21),
    (26.8, 2.3, 0.064, -0.3),
]:
    rush(at, d, g, p)
# Tempo delay and diffuse stereo space
mix = drums + fx
music = notes + pads
for i, d in enumerate([0.375, 0.75, 1.125, 1.5]):
    n = int(sr * d)
    music[:, n:] += notes[:: (-1 if i % 2 == 0 else 1), :-n] * (0.33 * 0.56**i)
for k in range(2):
    tt = tme(2.45)
    impulse = rng.normal(size=tt.shape) * np.exp(-tt * 3.42) * env(tt, 0.025, 0.45)
    impulse = filt(impulse, 5600)
    impulse /= np.sqrt(np.sum(impulse**2))
    music[k] += dsp.fftconvolve(music[k], impulse)[:N] * 0.23
time = tme(length)
pump = 1 - 0.34 * np.exp(-np.mod(time, 0.5) * 14) * ((time >= 7) & (time <= 27))
mix += (music + low) * pump
mix = filt(mix, 27, "highpass")
mix = np.tanh(1.37 * mix) * 0.86
mix *= np.clip((35 - time) / 1.1, 0, 1) ** 1.25 * np.clip(time / 0.005, 0, 1)
out = Path(__file__).resolve().parents[1] / "Assets" / "Futian_After_Dark.wav"
wavfile.write(out, sr, np.int16(mix.T * 32767))
print(out, np.max(abs(mix)), np.std(mix))
