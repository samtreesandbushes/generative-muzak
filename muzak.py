"""Generative muzak: lounge chords, bossa bass, vibraphone and shaker, synthesised with numpy."""
import numpy as np, wave

SR = 44100

def midi(n): return 440 * 2 ** ((n - 69) / 12)

def tone(f, d, amp=0.2, kind="ep"):
    t = np.arange(int(SR * d)) / SR
    if kind == "ep":      # FM electric piano
        s = np.sin(2*np.pi*f*t + 1.2*np.exp(-t*4)*np.sin(2*np.pi*f*t)) * np.exp(-t*2.2)
    elif kind == "bass":
        s = (np.sin(2*np.pi*f*t) + 0.3*np.sin(4*np.pi*f*t)) * np.minimum(1, t*80) * np.exp(-t*3)
    else:                 # vibraphone with tremolo
        s = (np.sin(2*np.pi*f*t) + 0.2*np.sin(8*np.pi*f*t)) * np.exp(-t*3) * (1 + 0.3*np.sin(2*np.pi*5.5*t))
    return amp * s

PROG = [(53,[57,60,64]),(52,[55,59,62]),(50,[53,57,60]),(43,[53,59,64]),
        (53,[57,60,64]),(52,[55,59,62]),(50,[53,57,60]),(43,[53,59,64]),
        (46,[57,62,65]),(45,[55,60,64]),(43,[53,58,62]),(48,[52,58,62])]
MEL = [72,74,76,72, 71,72,74,67, 69,72,69,65, 67,71,74,77]

def render(seed=3, bpm=96, prog=PROG):
    rng = np.random.default_rng(seed)
    beat = 60 / bpm; bar = 4 * beat
    out = np.zeros(int(SR * bar * len(prog)) + SR * 2)
    def add(s, t0):
        i = int(t0 * SR); out[i:i+len(s)] += s[:max(0, len(out)-i)]
    mel = list(rng.permutation(MEL)) if seed != 3 else MEL
    for b, (root, ch) in enumerate(prog):
        t0 = b * bar
        for off, n, a in [(0,root,.35),(1.5,root+7,.3),(2,root,.3),(3.5,root+7,.25)]:
            add(tone(midi(n), beat*1.3, a, "bass"), t0 + off*beat)
        for off in [0.5, 1.5, 2.75, 3.5]:
            for n in ch: add(tone(midi(n), beat*1.5, 0.07, "ep"), t0 + off*beat)
        for k in range(4):
            if rng.random() < 0.8:
                add(tone(midi(mel[(b*4+k) % len(mel)] - (2 if b >= 8 else 0)), beat*1.6, 0.13, "vib"),
                    t0 + k*beat + (0.5*beat if k % 2 else 0))
        for k in range(8):
            nz = rng.standard_normal(int(SR*0.04)) * np.exp(-np.arange(int(SR*0.04))/SR*90)
            add(nz * (0.04 if k % 2 else 0.025), t0 + k*beat/2)
    d = int(SR*0.23); out[d:] += 0.25 * out[:-d]
    return normalise(out), beat

def normalise(x, peak=0.9): return x / (np.max(np.abs(x)) + 1e-9) * peak

def save(x, path):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
