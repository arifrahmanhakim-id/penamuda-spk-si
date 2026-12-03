"""Bab 3: Weighted Product (WP)."""
import numpy as np
import pandas as pd

df = pd.read_csv("data/kurir.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.25, 0.25, 0.20])
cost = np.array([True, True, False, False])

# (3.3) pangkat: -w untuk cost, +w untuk benefit
e = np.where(cost, -w, w)
F = X ** e
print(pd.DataFrame(F, index=df.index,
                   columns=df.columns).round(4))
S = F.prod(axis=1)
# (3.4) vektor V
V = S / S.sum()
hasil = pd.DataFrame({"S": S.round(4),
                      "V": V.round(4)},
                     index=df.index)
hasil["peringkat"] = hasil["V"].rank(
    ascending=False).astype(int)
print(hasil.sort_values("peringkat"))
