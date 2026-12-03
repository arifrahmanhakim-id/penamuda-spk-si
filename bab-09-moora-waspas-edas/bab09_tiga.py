"""Bab 9: tiga metode, aplikasi manajemen proyek."""
import numpy as np
import pandas as pd
from tigametode import edas, moora, waspas

df = pd.read_csv("data/proyekapp.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.30, 0.20, 0.20])
cost = np.array([True, False, False, True])

h = pd.DataFrame({"MOORA": moora(X, w, cost),
                  "WASPAS": waspas(X, w, cost),
                  "EDAS": edas(X, w, cost)},
                 index=df.index).round(4)
for m in ["MOORA", "WASPAS", "EDAS"]:
    h["r" + m[0]] = h[m].rank(
        ascending=False).astype(int)
print(h)
