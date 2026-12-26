"""Bab 8: S dan R lokasi pusat data."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter
from vikor import kompromi, vikor

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
df = pd.read_csv("data/lokasi.csv", index_col="kode")
X = df.drop(columns="lokasi").to_numpy(dtype=float)
w = np.array([0.25, 0.20, 0.25, 0.15, 0.15])
cost = np.array([True, True, True, False, False])
S, R, Q = vikor(X, w, cost)
pilih = kompromi(S, R, Q)[2]

fig, ax = plt.subplots(figsize=(3.27, 2.0), dpi=200)
for i, kode in enumerate(df.index):
    c = "#7B1E2B" if i in pilih else "#6E6E76"
    ax.scatter(S[i], R[i], s=30, color=c, zorder=3)
    ax.annotate(kode, (S[i], R[i]), xytext=(4, 3),
                textcoords="offset points", color=c)
ax.margins(0.12)
koma = FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ","))
ax.xaxis.set_major_formatter(koma)
ax.yaxis.set_major_formatter(koma)
ax.set_xlabel("S (kerugian total, kecil = baik)")
ax.set_ylabel("R (penyesalan maks.)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g8-01-sr.png")
print("gambar/g8-01-sr.png")
