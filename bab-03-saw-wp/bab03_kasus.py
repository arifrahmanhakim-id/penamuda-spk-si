"""Bab 3: seleksi beasiswa dengan SAW dan WP."""
import numpy as np
import pandas as pd

w = np.array([0.35, 0.30, 0.20, 0.15])
cost = np.array([False, True, False, False])
KUOTA = 3


def peringkat(df):
    X = df.to_numpy(dtype=float)
    R = np.where(cost, X.min(axis=0) / X,
                 X / X.max(axis=0))
    S = np.prod(X ** np.where(cost, -w, w), axis=1)
    h = pd.DataFrame({"SAW": (R @ w).round(4),
                      "WP": (S / S.sum()).round(4)},
                     index=df.index)
    for m in ["SAW", "WP"]:
        h["r" + m] = h[m].rank(
            ascending=False).astype(int)
    return h.sort_values("rSAW")


df = pd.read_csv("data/beasiswa.csv",
                 index_col="kode")
h = peringkat(df)
print(h)
print("Penerima:", list(h.index[:KUOTA]))

lolos = df[df["ipk"] >= 3.00]
print("Syarat IPK >= 3,00 -> gugur:",
      list(df.index.difference(lolos.index)))
h2 = peringkat(lolos)
print(h2)
print("Penerima:", list(h2.index[:KUOTA]))
