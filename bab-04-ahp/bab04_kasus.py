"""Bab 4: memilih aplikasi ERP dengan AHP."""
import pandas as pd
from ahp import matriks, prioritas

krit = ["biaya", "fungsi", "kemudahan", "dukungan"]
isian = {(0, 1): 1 / 3, (0, 2): 4, (0, 3): 2,
         (1, 2): 2, (1, 3): 4, (2, 3): 2}
w, lam, ci, cr = prioritas(matriks(4, isian))
print(f"Isian awal: CR = {cr:.4f} ->",
      "DITOLAK" if cr > 0.10 else "diterima")
isian[(0, 2)] = 1  # biaya vs kemudahan direvisi
w, lam, ci, cr = prioritas(matriks(4, isian))
print(f"Revisi    : CR = {cr:.4f} ->",
      "DITOLAK" if cr > 0.10 else "diterima")
print(pd.Series(w, index=krit).round(4))

alt = [{(0, 1): 3, (0, 2): 5, (1, 2): 2},
       {(0, 1): 1 / 4, (0, 2): 1 / 2, (1, 2): 3},
       {(0, 1): 1 / 2, (0, 2): 3, (1, 2): 4},
       {(0, 1): 2, (0, 2): 1 / 2, (1, 2): 1 / 3}]
L = pd.DataFrame({k: prioritas(matriks(3, a))[0]
                  for k, a in zip(krit, alt)},
                 index=["E1", "E2", "E3"])
L["global"] = L[krit].to_numpy() @ w
print(L.round(4).sort_values("global",
                             ascending=False))
