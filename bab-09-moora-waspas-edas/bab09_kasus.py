"""Bab 9: menilai enam aplikasi belanja."""
import numpy as np
import pandas as pd
from tigametode import edas, moora, waspas

df = pd.read_csv("data/belanja.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.25, 0.20, 0.20, 0.10, 0.25])
cost = np.array([False, False, True, True, True])

r = pd.DataFrame(index=df.index)
for nama, f in [("MOORA", moora), ("WASPAS", waspas),
                ("EDAS", edas)]:
    r[nama] = pd.Series(f(X, w, cost),
                        index=df.index).rank(
        ascending=False).astype(int)
r["rata2"] = r.mean(axis=1).round(2)
print(r.sort_values("rata2"))
