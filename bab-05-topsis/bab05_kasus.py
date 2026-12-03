"""Bab 5: TOPSIS SIM kampus dan penawaran susulan."""
import numpy as np
import pandas as pd

alt = pd.read_csv("data/dataset_bersama.csv",
                  index_col="kode")
krit = pd.read_csv("data/bobot_bersama.csv")
w = krit["bobot"].to_numpy()
cost = (krit["jenis"] == "cost").to_numpy()


def topsis(X):
    R = X / np.sqrt((X ** 2).sum(axis=0))
    Y = R * w
    ip = np.where(cost, Y.min(axis=0), Y.max(axis=0))
    im = np.where(cost, Y.max(axis=0), Y.min(axis=0))
    dp = np.sqrt(((Y - ip) ** 2).sum(axis=1))
    dm = np.sqrt(((Y - im) ** 2).sum(axis=1))
    return dm / (dp + dm)


X = alt[krit["kode"]].to_numpy(dtype=float)
h = pd.DataFrame({"V_awal": topsis(X)},
                 index=alt.index)
# penawaran susulan A7 (SIM Gemilang)
a7 = np.array([[400, 2, 2, 2, 4, 2]])
V7 = topsis(np.vstack([X, a7]))
h["V_plus_A7"] = V7[:6]
h = h.round(4)
for k in ["V_awal", "V_plus_A7"]:
    h["r_" + k[2:]] = h[k].rank(
        ascending=False).astype(int)
print(h.sort_values("V_awal", ascending=False))
print(f"V A7 = {V7[6]:.4f}")
