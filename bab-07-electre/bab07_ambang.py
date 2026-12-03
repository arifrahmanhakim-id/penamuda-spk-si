"""Bab 7: pengaruh ambang c dan d."""
import numpy as np
import pandas as pd
from electre import electre

df = pd.read_csv("data/helpdesk.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.30, 0.20, 0.20])
cost = np.array([True, False, False, True])
k = list(df.index)
C, D, c_rata, d_rata, _ = electre(X, w, cost)
luar = ~np.eye(len(k), dtype=bool)

ambang = [(c_rata, d_rata), (0.5, 0.5),
          (0.6, 0.4), (0.7, 0.3), (0.8, 0.2)]
for c, d in ambang:
    E = (C >= c) & (D <= d) & luar      # (7.5)
    panah = [f"{k[a]}>{k[b]}"
             for a, b in zip(*np.nonzero(E))]
    sisa = [k[j] for j in range(len(k))
            if not E[:, j].any()]
    print(f"c={c:.2f} d={d:.2f} panah={E.sum()}"
          f" sisa={sisa}")
    print("   ", " ".join(panah))
