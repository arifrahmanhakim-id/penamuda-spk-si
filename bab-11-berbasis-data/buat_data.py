"""Bab 11: membuat data sintetis 400 mahasiswa."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
n = 400
ipk = np.clip(rng.normal(3.0, 0.45, n), 1.5, 4.0)
hadir = np.clip(rng.normal(82, 11, n), 40, 100)
sks = np.clip(rng.normal(0.85, 0.15, n), 0.2, 1.0)
kerja = rng.random(n) < 0.3
tunggak = rng.poisson(0.6, n)
z = (-1.9 - 2.6 * (ipk - 3.0) - 0.07 * (hadir - 82)
     - 3.0 * (sks - 0.85) + 0.5 * kerja
     + 0.55 * tunggak)
berisiko = rng.random(n) < 1 / (1 + np.exp(-z))
pd.DataFrame({
    "ipk": ipk.round(2), "hadir": hadir.round(0),
    "rasio_sks": sks.round(2),
    "kerja": kerja.astype(int),
    "tunggakan": tunggak,
    "berisiko": berisiko.astype(int),
}, index=pd.RangeIndex(2201001, 2201001 + n,
                       name="nim")
).to_csv("data/mahasiswa.csv")
print(berisiko.mean().round(3))
