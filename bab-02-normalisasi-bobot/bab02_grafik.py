"""Bab 2: grafik tiga himpunan bobot SIM kampus."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5,
                     "xtick.labelsize": 7,
                     "ytick.labelsize": 7,
                     "legend.fontsize": 7})
krit = pd.read_csv("data/bobot_bersama.csv")
alt = pd.read_csv("data/dataset_bersama.csv")
X = alt[krit["kode"]].to_numpy(dtype=float)
cost = (krit["jenis"] == "cost").to_numpy()
P = X / X.sum(axis=0)
E = -(P * np.log(P)).sum(axis=0) / np.log(len(X))
w_e = (1 - E) / (1 - E).sum()
mn, mx = X.min(axis=0), X.max(axis=0)
R = np.where(cost, (mx - X) / (mx - mn),
             (X - mn) / (mx - mn))
C = R.std(axis=0, ddof=1) * (
    1 - np.corrcoef(R, rowvar=False)).sum(axis=0)
w_c = C / C.sum()

x = np.arange(len(krit))
fig, ax = plt.subplots(figsize=(3.27, 1.9), dpi=200)
for i, (w, nama, warna) in enumerate([
        (krit["bobot"], "Subjektif", "#7B1E2B"),
        (w_e, "Entropi", "#9A9AA0"),
        (w_c, "CRITIC", "#D2D2D7")]):
    ax.bar(x + (i - 1) * .27, w, .27, label=nama,
           color=warna, edgecolor="#4A4A50", lw=.3)
ax.set_xticks(x, krit["kode"])
ax.set_ylabel("Bobot")
ax.yaxis.set_major_formatter(FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ",")))
ax.legend(frameon=False, ncol=3, loc="upper center",
          bbox_to_anchor=(.5, 1.18))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g2-01-bobot.png")
print("gambar/g2-01-bobot.png")
