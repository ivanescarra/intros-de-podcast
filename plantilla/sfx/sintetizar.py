"""Efectos propios, sin derechos y SIN TONO. Cualquier tono sostenido entre 400 Hz y 6 kHz (riser, golpe metálico, «ding», bips en ráfaga) suena a ALARMA: nos lo rechazaron dos veces.
golpe.wav caída de 120 a 48 Hz con saturación, nada por encima de 380 Hz · toque.wav golpe seco y corto · aire.wav ruido con barrido (whoosh)"""
import os, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7); F = lambda o, f, t, x: sosfilt(butter(o, f, t, fs=SR, output="sos"), x)
def guarda(n, x):
    x = x / np.abs(x).max() * .7
    with wave.open(f"{D}/{n}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
t = np.arange(int(2.6 * SR)) / SR; f = 48 + 80 * np.exp(-t / .16)
c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .85) * np.minimum(1, t / .004); g = F(4, 220, "low", rng.standard_normal(len(t))) * np.exp(-t / .035) * 3; guarda("golpe", F(4, 380, "low", np.tanh(3.2 * (c + g))))
t = np.arange(int(.45 * SR)) / SR; f = 70 + 110 * np.exp(-t / .03); c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .10) * np.minimum(1, t / .002); g = F(2, 1500, "low", rng.standard_normal(len(t))) * np.exp(-t / .012) * 1.6; guarda("toque", F(4, 900, "low", np.tanh(2.4 * (c + g))))
t = np.arange(int(.42 * SR)) / SR; n = rng.standard_normal(len(t)); o = np.zeros_like(n)
for i in range(0, len(n), 240): m = 500 + 2200 * np.sin(np.pi * i / len(n)); o[i:i + 240] = F(2, [m * .5, m * 1.6], "band", n[max(0, i - 3000):i + 240])[-len(n[i:i + 240]):]
guarda("aire", o * np.sin(np.pi * np.clip(t / .42, 0, 1)) ** 2)
