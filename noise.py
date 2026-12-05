"""Noise generators to set against the muzak."""
import numpy as np
from muzak import SR

rng = np.random.default_rng(7)

def white(n): return rng.standard_normal(n)

def harsh(n):
    """Clipped, ring-modulated noise with a wandering filter: the 'intense' end."""
    t = np.arange(n) / SR
    x = white(n)
    # crude resonant sweep: moving-average width follows a slow LFO
    w = (8 + 40 * (0.5 + 0.5*np.sin(2*np.pi*0.3*t))).astype(int)
    lp = np.zeros(n)
    for start in range(0, n, 2048):
        ww = w[start]; seg = x[start:start+2048+ww]
        sm = np.convolve(seg, np.ones(ww)/ww, mode="same")[:2048]
        lp[start:start+len(sm)] = sm
    hp = x - lp
    ring = np.sin(2*np.pi*(80 + 900*np.abs(np.sin(2*np.pi*0.11*t)))*t)
    y = np.tanh(6 * (0.6*hp + 1.5*lp) * (0.5 + 0.5*ring))
    return y / np.max(np.abs(y))

def bursts(n, beat, density=0.3):
    """Short gated noise hits on an eighth-note grid."""
    y = np.zeros(n); step = int(SR * beat / 2)
    for i in range(0, n, step):
        if rng.random() < density:
            L = min(step, n - i); env = np.exp(-np.arange(L)/SR*12)
            y[i:i+L] += white(L) * env * rng.uniform(.5, 1)
    return y

def crush(x, bits=4, hold=8):
    q = 2 ** bits
    y = np.round(x * q) / q
    return np.repeat(y[::hold], hold)[:len(x)]
