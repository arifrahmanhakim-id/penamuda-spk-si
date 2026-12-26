"""Bab 5: peringkat sebelum dan sesudah A7 masuk."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
alt = pd.read_csv("data/dataset_bersama.csv",
                  index_col="kode")
krit = pd.read_csv("data/bobot_bersama.csv")
w = krit["bobot"].to_numpy()
cost = (krit["jenis"] == "cost").to_numpy()


def topsis(X):
    R = X / np.sqrt((X ** 2).sum(axis=0))
    Y = R * w
    ip = np.where(cost, Y.min(axis=0), Y.max(axis=0))
    im = np.where(cost, Y.max(axis=0), Y.min(axis=0))
    dp = np.sqrt(((Y - ip) ** 2).sum(axis=1))
    dm = np.sqrt(((Y - im) ** 2).sum(axis=1))
    return dm / (dp + dm)


X = alt[krit["kode"]].to_numpy(dtype=float)
a7 = np.array([[400, 2, 2, 2, 4, 2]])
r1 = pd.Series(topsis(X)).rank(ascending=False)
r2 = pd.Series(topsis(np.vstack([X, a7]))[:6]).rank(
    ascending=False)

fig, ax = plt.subplots(figsize=(3.27, 1.9), dpi=200)
for i, kode in enumerate(alt.index):
    naik = r1[i] != r2[i]
    c = "#7B1E2B" if naik else "#6E6E76"
    ax.plot([0, 1], [r1[i], r2[i]], "-o", color=c,
            lw=1.4 if naik else 1, ms=3)
    ax.text(-0.05, r1[i], kode, ha="right",
            va="center", color=c)
    ax.text(1.05, r2[i], kode, ha="left",
            va="center", color=c)
ax.set_xticks([0, 1], ["Tanpa A7", "Dengan A7"])
ax.set_yticks(range(1, 7))
ax.set_ylabel("Peringkat")
ax.set_xlim(-0.3, 1.3)
ax.invert_yaxis()
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g5-01-pembalikan.png")
print("gambar/g5-01-pembalikan.png")
