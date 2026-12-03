"""Bab 1: studi kasus memilih aplikasi kasir."""
import numpy as np
import pandas as pd

df = pd.read_csv("data/kasir.csv", index_col="kode")


def skor_harga(h):
    """Tabel rentang harga (ribu Rp/bulan)."""
    batas = [100, 150, 200, 250]
    return 5 - sum(h >= b for b in batas)


S = pd.DataFrame(index=df.index)
S["harga"] = df["harga_ribu"].map(skor_harga)
S["fitur"] = df["fitur"]
S["mudah"] = df["mudah"]
S["dukungan"] = df["dukungan"]
S["qris"] = df["qris"].map({"ya": 5, "tidak": 1})
print("Matriks skor 1-5:")
print(S)

# saring alternatif yang didominasi
X = S.to_numpy()
kode = list(S.index)
buang = set()
for i, a in enumerate(kode):
    for j, b in enumerate(kode):
        d = X[i] - X[j]
        if i != j and (d >= 0).all() \
                and (d > 0).any():
            print(f"{a} mendominasi {b}")
            buang.add(b)

s = np.array([4, 5, 4, 2, 3])
w = s / s.sum()
print("Bobot:", np.round(w, 4))
V = pd.Series(X @ w, index=kode).round(4)
V = V.drop(sorted(buang))
print("Skor alternatif yang tersisa:")
print(V.sort_values(ascending=False))
