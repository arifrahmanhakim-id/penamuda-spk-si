"""Bab 12: peta korelasi Spearman antarmetode."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from metode import peringkat

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7})
alt = pd.read_csv("data/dataset_bersama.csv",
                  index_col="kode")
krit = pd.read_csv("data/bobot_bersama.csv")
X = alt[krit["kode"]].to_numpy(dtype=float)
w = krit["bobot"].to_numpy()
cost = (krit["jenis"] == "cost").to_numpy()
rho = pd.DataFrame(peringkat(X, w, cost)).corr(
    "spearman")

peta = LinearSegmentedColormap.from_list(
    "marun", ["#FFFFFF", "#7B1E2B"])
fig, ax = plt.subplots(figsize=(3.27, 2.9), dpi=200)
ax.imshow(rho, cmap=peta, vmin=0, vmax=1)
n = len(rho)
ax.set_xticks(range(n), rho.columns, rotation=60,
              ha="right")
ax.set_yticks(range(n), rho.columns)
for i in range(n):
    for j in range(n):
        v = rho.iloc[i, j]
        ax.text(j, i, f"{v:.2f}".replace(".", ","),
                ha="center", va="center",
                fontsize=5.5,
                color="white" if v > 0.6 else "black")
ax.grid(False)
fig.tight_layout()
fig.savefig("gambar/g12-01-korelasi.png")
print("gambar/g12-01-korelasi.png")
