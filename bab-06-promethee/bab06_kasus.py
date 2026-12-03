"""Bab 6: prioritas proyek TI dengan PROMETHEE II."""
import numpy as np
import pandas as pd
from promethee import arus

df = pd.read_csv("data/proyek.csv", index_col="kode")
X = df.drop(columns="proyek").to_numpy(dtype=float)
w = np.array([0.30, 0.25, 0.15, 0.10, 0.20])
cost = np.array([False, True, True, True, False])
fungsi = [("biasa", 0, 0),       # manfaat 1-5
          ("linear", 50, 300),   # biaya (juta Rp)
          ("biasa", 0, 0),       # risiko 1-5
          ("v", 0, 6),           # durasi (bulan)
          ("linear", 2, 20)]     # pengguna (ribu)
ANGGARAN = 700

_, plus, minus, net = arus(X, w, cost, fungsi)
h = pd.DataFrame({"phi+": plus, "phi-": minus,
                  "phi": net, "biaya": df["biaya"]},
                 index=df.index).round(4)
h = h.sort_values("phi", ascending=False)
h["kumulatif"] = h["biaya"].cumsum()
h["didanai"] = h["kumulatif"] <= ANGGARAN
print(h)
