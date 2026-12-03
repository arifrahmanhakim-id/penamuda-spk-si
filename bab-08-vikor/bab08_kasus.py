"""Bab 8: lokasi pusat data dengan VIKOR."""
import numpy as np
import pandas as pd
from vikor import kompromi, vikor

df = pd.read_csv("data/lokasi.csv", index_col="kode")
X = df.drop(columns="lokasi").to_numpy(dtype=float)
w = np.array([0.25, 0.20, 0.25, 0.15, 0.15])
cost = np.array([True, True, True, False, False])

S, R, Q = vikor(X, w, cost)
h = pd.DataFrame({"S": S, "R": R, "Q": Q},
                 index=df.index).round(4)
print(h.sort_values("Q"))
c1, c2, pilih = kompromi(S, R, Q)
print(f"C1 = {c1}, C2 = {c2}")
print("Himpunan kompromi:", list(df.index[pilih]))

print("Kepekaan terhadap v:")
for v in [0.0, 0.25, 0.5, 0.75, 1.0]:
    Qv = vikor(X, w, cost, v)[2]
    print(f"  v={v:.2f}: urutan",
          list(df.index[np.argsort(Qv)]))
