"""Bab 4: sumbangan tiap kriteria pada ERP."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter
from ahp import matriks, prioritas

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5,
                     "xtick.labelsize": 7,
                     "ytick.labelsize": 7})
krit = ["biaya", "fungsi", "kemudahan", "dukungan"]
w, *_ = prioritas(matriks(4, {
    (0, 1): 1 / 3, (0, 2): 1, (0, 3): 2,
    (1, 2): 2, (1, 3): 4, (2, 3): 2}))
alt = [{(0, 1): 3, (0, 2): 5, (1, 2): 2},
       {(0, 1): 1 / 4, (0, 2): 1 / 2, (1, 2): 3},
       {(0, 1): 1 / 2, (0, 2): 3, (1, 2): 4},
       {(0, 1): 2, (0, 2): 1 / 2, (1, 2): 1 / 3}]
L = pd.DataFrame({k: prioritas(matriks(3, a))[0]
                  for k, a in zip(krit, alt)},
                 index=["E1", "E2", "E3"])
S = L * w  # sumbangan w_j * l_ij

fig, ax = plt.subplots(figsize=(3.27, 1.7), dpi=200)
kiri = 0
warna = ["#7B1E2B", "#B5545F", "#9A9AA0", "#D3D3D8"]
for k, c in zip(krit, warna):
    ax.barh(S.index, S[k], left=kiri, color=c,
            height=.55, label=k)
    kiri = kiri + S[k]
ax.invert_yaxis()
ax.xaxis.set_major_formatter(FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ",")))
ax.set_xlabel("Prioritas global")
ax.legend(ncol=4, fontsize=6, frameon=False,
          loc="lower center", bbox_to_anchor=(.5, 1))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g4-01-erp.png")
print("gambar/g4-01-erp.png")
