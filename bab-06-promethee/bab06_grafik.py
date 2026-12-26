"""Bab 6: arus bersih proyek TI dan anggaran."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter
from promethee import arus

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
df = pd.read_csv("data/proyek.csv", index_col="kode")
X = df.drop(columns="proyek").to_numpy(dtype=float)
w = np.array([0.30, 0.25, 0.15, 0.10, 0.20])
cost = np.array([False, True, True, True, False])
fungsi = [("biasa", 0, 0), ("linear", 50, 300),
          ("biasa", 0, 0), ("v", 0, 6),
          ("linear", 2, 20)]
net = arus(X, w, cost, fungsi)[3]
s = pd.Series(net, index=df["proyek"]).sort_values()
urut = s.sort_values(ascending=False).index
biaya = df.set_index("proyek")["biaya"][urut]
dana = (biaya.cumsum() <= 700)[s.index]
warna = ["#7B1E2B" if d else "#9A9AA0" for d in dana]

fig, ax = plt.subplots(figsize=(3.27, 1.8), dpi=200)
ax.barh(s.index, s, color=warna, height=.55)
ax.axvline(0, color="black", lw=.6)
ax.xaxis.set_major_formatter(FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ",")))
ax.set_xlabel("Arus bersih $\\phi$")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g6-01-proyek.png")
print("gambar/g6-01-proyek.png")
