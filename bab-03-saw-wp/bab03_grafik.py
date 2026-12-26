"""Bab 3: skor SAW delapan pendaftar beasiswa."""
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
df = pd.read_csv("data/beasiswa.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.35, 0.30, 0.20, 0.15])
cost = np.array([False, True, False, False])
R = np.where(cost, X.min(axis=0) / X,
             X / X.max(axis=0))
V = pd.Series(R @ w, index=df.index).sort_values()
warna = ["#9A9AA0"] * 5 + ["#7B1E2B"] * 3

fig, ax = plt.subplots(figsize=(3.27, 2.0), dpi=200)
ax.barh(V.index, V, color=warna, height=.6)
for y, v in enumerate(V):
    ax.text(v + .005, y, f"{v:.4f}".replace(".", ","),
            va="center", fontsize=6.5)
ax.set_xlim(0.5, 0.86)
ax.xaxis.set_major_formatter(FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ",")))
ax.set_xlabel("Skor SAW")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g3-01-beasiswa.png")
print("gambar/g3-01-beasiswa.png")
