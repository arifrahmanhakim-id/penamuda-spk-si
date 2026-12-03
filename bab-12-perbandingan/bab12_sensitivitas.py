"""Bab 12: berapa metode tetap memilih A5?"""
import numpy as np
import pandas as pd
from metode import peringkat

alt = pd.read_csv("data/dataset_bersama.csv",
                  index_col="kode")
krit = pd.read_csv("data/bobot_bersama.csv")
X = alt[krit["kode"]].to_numpy(dtype=float)
w = krit["bobot"].to_numpy()
cost = (krit["jenis"] == "cost").to_numpy()
faktor = [0.5, 0.75, 1.25, 1.5, 2.0]
juara = list(alt.index).index("A5")


def ubah(w, j, f):
    """Bobot C_j dikali f, sisanya (12.3)."""
    baru = w * (1 - w[j] * f) / (1 - w[j])
    baru[j] = w[j] * f
    return baru


kolom = [f"x{f}" for f in faktor]
hasil = pd.DataFrame(index=krit["kode"],
                     columns=kolom)
for j, kode in enumerate(krit["kode"]):
    for f in faktor:
        P = peringkat(X, ubah(w, j, f), cost)
        hasil.loc[kode, f"x{f}"] = sum(
            r[juara] == 1 for r in P.values())
print("Jumlah metode (dari 8) yang memilih A5:")
print(hasil)
