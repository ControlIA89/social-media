"""Sottofondo rock strumentale per i reel, suonato da zero (riff originale, nessuna registrazione o brano di terzi).
Richiesta di Emanuele del 16 dic 2026 per il reel sui widget di Claude. Chitarra distorta, basso, batteria; nessuna voce.
Uso: python3 musica_rock.py <durata_secondi> <file_uscita.wav>
"""
import sys
import numpy as np
import soundfile as sf

SR = 48000
dur, out = float(sys.argv[1]), sys.argv[2]
n = int(SR * (dur + 1.0))
L = np.zeros(n)
R = np.zeros(n)
rng = np.random.default_rng(7)
BPM = 132
BEAT = 60 / BPM
E8 = BEAT / 2


def hz(k):
    return 440 * 2 ** ((k - 69) / 12)


def place(sig, at, gain=1.0, pan=0.5):
    i = int(at * SR)
    if i >= n or i < 0:
        return
    j = min(n, i + len(sig))
    L[i:j] += sig[: j - i] * gain * (1 - pan)
    R[i:j] += sig[: j - i] * gain * pan


def saw(f, x, det=0.0):
    ph = (f * (1 + det)) * x
    return 2 * (ph - np.floor(ph + 0.5))


def chitarra(root, length, muted=False):
    """power chord: fondamentale, quinta, ottava, poi distorsione"""
    x = np.arange(int(SR * length)) / SR
    s = sum(saw(hz(root + iv), x, d) for iv, d in ((0, 0.0), (7, 0.002), (12, -0.002)))
    env = (1 - np.exp(-x * 900)) * np.exp(-x / (0.07 if muted else 0.9))
    s = np.tanh(s * env * 4.0)
    # filtro passa-basso semplice per togliere l'asprezza
    k = np.exp(-2 * np.pi * 3200 / SR)
    y = np.empty_like(s)
    a = 0.0
    for i in range(len(s)):
        a = (1 - k) * s[i] + k * a
        y[i] = a
    fade = np.clip((length - x) / 0.02, 0, 1)
    return y * fade


def basso(k, length):
    x = np.arange(int(SR * length)) / SR
    f = hz(k)
    s = np.sin(2 * np.pi * f * x) + 0.4 * np.sin(4 * np.pi * f * x) + 0.2 * saw(f, x)
    return np.tanh(s * 1.5) * (1 - np.exp(-x * 600)) * np.exp(-x / 0.35) * np.clip((length - x) / 0.02, 0, 1)


def cassa():
    x = np.arange(int(SR * 0.28)) / SR
    f = 48 + 110 * np.exp(-x * 38)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 13)


def rullante():
    x = np.arange(int(SR * 0.22)) / SR
    return (rng.normal(0, 1, len(x)) * np.exp(-x * 22) * 0.7 + np.sin(2 * np.pi * 190 * x) * np.exp(-x * 30)) * 0.9


def charleston(open_=False):
    x = np.arange(int(SR * (0.25 if open_ else 0.05))) / SR
    s = rng.normal(0, 1, len(x))
    s = np.diff(s, prepend=0)  # passa-alto grezzo
    return s * np.exp(-x * (12 if open_ else 90))


def piatto():
    x = np.arange(int(SR * 1.6)) / SR
    return np.diff(rng.normal(0, 1, len(x)), prepend=0) * np.exp(-x * 2.6)


# riff originale in mi: quattro battute che si ripetono (MIDI: E2=40)
BARS = [40, 43, 45, 48]              # E5, G5, A5, C5
RIT = [1, 0, 1, 1, 0, 1, 0, 1]       # 1 = aperto, 0 = stoppato (ottavi)
K, Sn = cassa(), rullante()
t, bar = 0.0, 0
while t < dur + 0.5:
    root = BARS[bar % 4]
    if bar % 4 == 0:
        place(piatto(), t, 0.22, 0.5)
    for e in range(8):
        te = t + e * E8
        g = chitarra(root, E8 * (0.98 if RIT[e] else 0.5), muted=not RIT[e])
        place(g, te, 0.50, 0.22)
        place(g, te + 0.011, 0.50, 0.78)   # doppia chitarra ai lati
        place(basso(root - 12, E8 * 0.95), te, 0.75, 0.5)
        place(charleston(e == 7 and bar % 2 == 1), te, 0.20, 0.6)
    for b in (0, 2):
        place(K, t + b * BEAT, 1.0, 0.5)
    place(K, t + 2.5 * BEAT, 0.8, 0.5)
    for b in (1, 3):
        place(Sn, t + b * BEAT, 0.8, 0.5)
    if bar % 4 == 3:                 # piccolo stacco di rullante a fine giro
        for q in (3.5, 3.75):
            place(Sn, t + q * BEAT, 0.6, 0.5)
    t += 4 * BEAT
    bar += 1

m = int(SR * dur)
st = np.stack([L[:m], R[:m]], axis=1)
fade = np.ones(m)
fo = int(SR * 1.2)
fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
fade[: int(SR * 0.03)] = np.linspace(0, 1, int(SR * 0.03))
st *= fade[:, None]
st = np.tanh(st * 0.9)
st /= np.max(np.abs(st)) + 1e-9
sf.write(out, st * 0.85, SR)
print("rock", round(dur, 2), "s")
