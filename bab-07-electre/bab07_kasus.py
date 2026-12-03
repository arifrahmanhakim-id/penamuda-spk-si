"""Bab 7: eliminasi kandidat staf TI."""
import numpy as np
import pandas as pd
from electre import electre

df = pd.read_csv("data/kandidat.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.25, 0.20, 0.15, 0.10])
cost = np.array([False, False, False, True, False])

C, D, c, d, E = electre(X, w, cost)
print(f"ambang c = {c:.4f}, d = {d:.4f}")
print(pd.DataFrame(E, index=df.index,
                   columns=df.index))
h = pd.DataFrame({"mengungguli": E.sum(axis=1),
                  "diungguli": E.sum(axis=0)},
                 index=df.index)
h["selisih"] = h["mengungguli"] - h["diungguli"]
h["status"] = np.where(h["selisih"] >= 0,
                       "lanjut", "gugur")
print(h.sort_values("selisih", ascending=False))
