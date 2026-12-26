"""Bab 9: pengaruh lambda pada WASPAS."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter
from tigametode import waspas

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
df = pd.read_csv("data/proyekapp.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.30, 0.20, 0.20])
cost = np.array([True, False, False, True])

q1 = waspas(X, w, cost, lam=1)      # Q(1), SAW
q2 = waspas(X, w, cost, lam=0)      # Q(2), WP
a, b = 3, 4                         # M4 dan M5
lam_x = (q2[a] - q2[b]) / ((q1[b] - q2[b])
                           - (q1[a] - q2[a]))
print(f"M4 = M5 pada lambda = {lam_x:.4f}")

grid = np.linspace(0, 1, 11)
Q = np.array([waspas(X, w, cost, g) for g in grid])
juara = df.index[Q.argmax(axis=1)]
print(pd.Series(juara, index=grid.round(1),
                name="juara").to_string())

koma = FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ","))
fig, ax = plt.subplots(figsize=(3.27, 2.1), dpi=200)
for i, kode in enumerate(df.index):
    sorot = kode in ("M4", "M5")
    c = "#7B1E2B" if kode == "M5" else (
        "#2F2F33" if kode == "M4" else "#85858C")
    ax.plot(grid, Q[:, i], color=c,
            lw=1.4 if sorot else 0.9)
    if kode != "M2":                # M1 = M2 di 1
        ax.text(1.02, Q[-1, i], {"M1": "M1, M2"}.get(
            kode, kode), color=c, va="center")
ax.axvline(lam_x, color="#7B1E2B", ls=":", lw=0.9)
ax.set_xlabel("$\\lambda$")
ax.set_ylabel("Skor WASPAS $Q_i$")
ax.xaxis.set_major_formatter(koma)
ax.yaxis.set_major_formatter(koma)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g9-05-lambda.png")
