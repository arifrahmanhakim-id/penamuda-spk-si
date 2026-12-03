"""Bab 4: sintesis hierarki penyimpanan awan."""
import pandas as pd
from ahp import matriks, prioritas

w, *_ = prioritas(matriks(3, {(0, 1): 1 / 3,
                              (0, 2): 2, (1, 2): 5}))
alt = {"harga": {(0, 1): 2, (0, 2): 4, (1, 2): 3},
       "keamanan": {(0, 1): 1 / 2, (0, 2): 1 / 4,
                    (1, 2): 1 / 2},
       "kapasitas": {(0, 1): 1 / 3, (0, 2): 1 / 2,
                     (1, 2): 2}}
L = pd.DataFrame(index=["S1", "S2", "S3"])
for k, atas in alt.items():
    lk, _, _, cr = prioritas(matriks(3, atas))
    L[k] = lk
    print(f"CR {k:9s}: {cr:.4f}")
L["global"] = L.to_numpy() @ w
print(L.round(4))
