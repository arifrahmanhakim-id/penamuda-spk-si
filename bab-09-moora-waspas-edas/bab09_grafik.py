"""Bab 9: peringkat aplikasi belanja per metode."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tigametode import edas, moora, waspas

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
df = pd.read_csv("data/belanja.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.25, 0.20, 0.20, 0.10, 0.25])
cost = np.array([False, False, True, True, True])
metode = {"MOORA": moora, "WASPAS": waspas,
          "EDAS": edas}
P = pd.DataFrame({n: pd.Series(f(X, w, cost)).rank(
    ascending=False) for n, f in metode.items()})
P.index = df.index

fig, ax = plt.subplots(figsize=(3.27, 1.9), dpi=200)
x = np.arange(3)
for kode, baris in P.iterrows():
    beda = baris.nunique() > 1
    c = "#7B1E2B" if beda else "#6E6E76"
    ax.plot(x, baris, "-o", color=c, ms=3,
            lw=1.3 if beda else .9)
    ax.text(2.1, baris.iloc[-1], kode, va="center",
            color=c)
ax.set_xticks(x, list(metode))
ax.set_yticks(range(1, 7))
ax.set_ylabel("Peringkat")
ax.set_xlim(-0.2, 2.4)
ax.invert_yaxis()
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g9-01-belanja.png")
print("gambar/g9-01-belanja.png")
