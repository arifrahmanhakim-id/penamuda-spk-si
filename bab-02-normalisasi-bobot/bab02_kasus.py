"""Bab 2: bobot subjektif vs objektif, SIM kampus."""
import numpy as np
import pandas as pd

alt = pd.read_csv("data/dataset_bersama.csv")
krit = pd.read_csv("data/bobot_bersama.csv")
X = alt[krit["kode"]].to_numpy(dtype=float)
cost = (krit["jenis"] == "cost").to_numpy()
m = len(X)

P = X / X.sum(axis=0)
E = -(P * np.log(P)).sum(axis=0) / np.log(m)
w_ent = (1 - E) / (1 - E).sum()

mn, mx = X.min(axis=0), X.max(axis=0)
R = np.where(cost, (mx - X) / (mx - mn),
             (X - mn) / (mx - mn))
sd = R.std(axis=0, ddof=1)
r = np.corrcoef(R, rowvar=False)
C = sd * (1 - r).sum(axis=0)
w_cr = C / C.sum()

W = pd.DataFrame({"subjektif": krit["bobot"],
                  "entropi": w_ent.round(4),
                  "CRITIC": w_cr.round(4)})
W.index = krit["kode"]
print(W)

hasil = pd.DataFrame(index=alt["kode"])
for nama in W.columns:
    V = R @ W[nama].to_numpy()
    hasil[nama] = pd.Series(V).rank(
        ascending=False).astype(int).to_numpy()
print("Peringkat (skor min-max berbobot):")
print(hasil)
