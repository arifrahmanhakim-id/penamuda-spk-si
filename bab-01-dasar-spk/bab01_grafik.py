"""Bab 1: grafik skor berbobot empat laptop."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5,
                     "xtick.labelsize": 7,
                     "ytick.labelsize": 7})
MARUN, ABU = "#7B1E2B", "#9A9AA0"

df = pd.read_csv("data/laptop.csv", index_col="kode")
X = df.to_numpy(dtype=float)
cost = np.array([True, False, False, True])
w = np.array([5, 4, 3, 2]) / 14
V = np.where(cost, 6 - X, X) @ w
urut = np.argsort(V)
nama = df.index[urut]
warna = [ABU] * 3 + [MARUN]

fig, ax = plt.subplots(figsize=(3.27, 1.6), dpi=200)
ax.barh(nama, V[urut], color=warna, height=.55)
for y, v in enumerate(V[urut]):
    ax.text(v + .03, y, f"{v:.4f}".replace(".", ","),
            va="center", fontsize=7)
ax.set_xlim(0, 4.2)
ax.xaxis.set_major_formatter(FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ",")))
ax.set_xlabel("Skor berbobot V (skala 1-5)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g1-01-skor.png")
print("gambar/g1-01-skor.png")
