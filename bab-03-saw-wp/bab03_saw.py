"""Bab 3: Simple Additive Weighting (SAW)."""
import numpy as np
import pandas as pd

df = pd.read_csv("data/kurir.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.25, 0.25, 0.20])
cost = np.array([True, True, False, False])

# (3.1) normalisasi linear: x/max atau min/x
R = np.where(cost, X.min(axis=0) / X,
             X / X.max(axis=0))
print(pd.DataFrame(R, index=df.index,
                   columns=df.columns).round(4))

# (3.2) jumlah berbobot
V = R @ w
hasil = pd.DataFrame({"V": V.round(4)},
                     index=df.index)
hasil["peringkat"] = hasil["V"].rank(
    ascending=False).astype(int)
print(hasil.sort_values("peringkat"))
