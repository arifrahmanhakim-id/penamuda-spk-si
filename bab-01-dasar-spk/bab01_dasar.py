"""Bab 1: matriks keputusan, bobot, dominasi, skor."""
import numpy as np
import pandas as pd

df = pd.read_csv("data/laptop.csv", index_col="kode")
X = df.to_numpy(dtype=float)
jenis = ["cost", "benefit", "benefit", "cost"]
s = np.array([5, 4, 3, 2])   # skor kepentingan

# (1.2) bobot dari skor kepentingan
w = s / s.sum()
print("Bobot w      :", np.round(w, 4))
print("Jumlah bobot :", w.sum())


def lebih_baik(a, b):
    """Selisih a - b, positif = a lebih baik."""
    d = a - b
    return np.where(np.array(jenis) == "cost",
                    -d, d)


# (1.3) dominasi
kode = list(df.index)
for i, a in enumerate(kode):
    for j, b in enumerate(kode):
        d = lebih_baik(X[i], X[j])
        if i != j and (d >= 0).all() \
                and (d > 0).any():
            print(f"{a} mendominasi {b}")

# (1.4) balik skala kriteria cost: 6 - x
Xb = np.where(np.array(jenis) == "cost",
              6 - X, X)
# (1.5) skor berbobot
V = Xb @ w
hasil = pd.DataFrame({"V": V.round(4)},
                     index=kode)
hasil["peringkat"] = hasil["V"].rank(
    ascending=False).astype(int)
print(hasil.sort_values("peringkat"))
