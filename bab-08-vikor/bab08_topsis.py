"""Bab 8: VIKOR dan TOPSIS pada data gateway."""
import numpy as np
import pandas as pd
from vikor import vikor

df = pd.read_csv("data/gateway.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.35, 0.25, 0.25, 0.15])
cost = np.array([True, True, False, False])

# TOPSIS (Bab 5): normalisasi vektor, jarak Euclid
Y = X / np.sqrt((X ** 2).sum(axis=0)) * w
ip = np.where(cost, Y.min(axis=0), Y.max(axis=0))
im = np.where(cost, Y.max(axis=0), Y.min(axis=0))
dp = np.sqrt(((Y - ip) ** 2).sum(axis=1))
dm = np.sqrt(((Y - im) ** 2).sum(axis=1))

S, R, Q = vikor(X, w, cost)
h = pd.DataFrame({"D+": dp, "D-": dm,
                  "V": dm / (dp + dm), "Q": Q},
                 index=df.index).round(4)
h["r_TOPSIS"] = h["V"].rank(
    ascending=False).astype(int)
h["r_VIKOR"] = h["Q"].rank().astype(int)
print(h)
