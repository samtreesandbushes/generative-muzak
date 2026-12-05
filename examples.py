"""Render the example mixes of muzak and noise into examples/."""
import numpy as np, subprocess, os
from muzak import render, save, normalise, SR
import noise

m, beat = render()
n = len(m)
bar = int(SR * beat * 4)
hn = noise.harsh(n)

mixes = {}
mixes["01-muzak"] = m
mixes["02-overlay"] = normalise(m + 0.35 * hn)
# 03: splice - alternate bars, then halves, then beats
sp = m.copy(); edges = []
pos = 0; sizes = [bar]*4 + [bar//2]*8 + [bar//4]*16 + [bar//8]*32
for k, s in enumerate(sizes):
    if pos >= n: break
    if k % 2: sp[pos:pos+s] = hn[pos:pos+s] * 0.8
    pos += s
mixes["03-spliced"] = normalise(sp)
# 04: swallow - noise fades in over the whole piece while muzak fades out
r = np.linspace(0, 1, n) ** 1.5
mixes["04-swallowed"] = normalise(m * (1 - 0.8*r) + hn * r * 0.9)
# 05: noise bursts on the beat grid, ducking the muzak
b = noise.bursts(n, beat, 0.35)
duck = 1 - 0.85 * np.minimum(1, np.abs(np.convolve(b, np.ones(400)/400, "same")) * 4)
mixes["05-bursts"] = normalise(m * duck + 0.8 * b)
# 06: crushed - muzak bitcrushed, getting worse every 2 bars
cr = m.copy()
for k, (bits, hold) in enumerate([(12,1),(8,2),(6,4),(5,6),(4,8),(3,12)]):
    a = k * 2 * bar; cr[a:a+2*bar] = noise.crush(m[a:a+2*bar], bits, hold)
mixes["06-crushed"] = normalise(cr)

os.makedirs("examples", exist_ok=True)
for name, x in mixes.items():
    save(x, f"examples/{name}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"examples/{name}.wav", "-b:a", "128k", f"examples/{name}.mp3"], check=True)
    os.remove(f"examples/{name}.wav")
print("done")
