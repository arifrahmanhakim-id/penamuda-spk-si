"""Bab 8: VIKOR untuk payment gateway."""
import numpy as np
import pandas as pd
from vikor import kompromi, vikor

df = pd.read_csv("data/gateway.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.35, 0.25, 0.25, 0.15])
cost = np.array([True, True, False, False])

S, R, Q = vikor(X, w, cost)
h = pd.DataFrame({"S": S, "R": R, "Q": Q},
                 index=df.index).round(4)
print(h.sort_values("Q"))
c1, c2, pilih = kompromi(S, R, Q)
print(f"C1 (keunggulan) = {c1}, C2 (stabil) = {c2}")
print("Solusi kompromi:", list(df.index[pilih]))
