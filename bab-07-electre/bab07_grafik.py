"""Bab 7: graf outranking kandidat staf TI."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from electre import electre

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
df = pd.read_csv("data/kandidat.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.25, 0.20, 0.15, 0.10])
cost = np.array([False, False, False, True, False])
E = electre(X, w, cost)[4]
lanjut = E.sum(axis=1) - E.sum(axis=0) >= 0

m = len(X)
sudut = np.pi / 2 - 2 * np.pi * np.arange(m) / m
xy = np.c_[np.cos(sudut), np.sin(sudut)]
fig, ax = plt.subplots(figsize=(3.0, 2.6), dpi=200)
for a in range(m):
    for b in range(m):
        if E[a, b]:
            panah = dict(arrowstyle="->", lw=.6,
                         color="#6E6E76",
                         shrinkA=9, shrinkB=9)
            ax.annotate("", xy=xy[b] * .86,
                        xytext=xy[a] * .86,
                        arrowprops=panah)
for i, kode in enumerate(df.index):
    c = "#7B1E2B" if lanjut[i] else "#6E6E76"
    ax.scatter(*xy[i] * .86, s=260, color=c, zorder=3)
    ax.text(*xy[i] * .86, kode, ha="center",
            va="center", color="white", zorder=4)
ax.set_aspect("equal")
ax.set_xlim(-1.06, 1.06)
ax.set_ylim(-0.98, 1.06)
ax.axis("off")
ax.grid(False)
fig.tight_layout()
fig.savefig("gambar/g7-01-graf.png")
print("gambar/g7-01-graf.png")
