"""Bab 5: variasi jarak dan normalisasi TOPSIS."""
import numpy as np
import pandas as pd

df = pd.read_csv("data/lms.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.30, 0.20, 0.20])
cost = np.array([True, False, False, True])


def topsis(R, p=2):
    """p=2: Euclidean (5.5); p=1: Manhattan (5.8)."""
    Y = R * w
    ip = np.where(cost, Y.min(axis=0), Y.max(axis=0))
    im = np.where(cost, Y.max(axis=0), Y.min(axis=0))
    dp = (np.abs(Y - ip) ** p).sum(axis=1) ** (1 / p)
    dm = (np.abs(Y - im) ** p).sum(axis=1) ** (1 / p)
    return dm / (dp + dm)


vektor = X / np.sqrt((X ** 2).sum(axis=0))
rentang = X.max(axis=0) - X.min(axis=0)
minmax = (X - X.min(axis=0)) / rentang

h = pd.DataFrame({
    "vektor+E": topsis(vektor),
    "vektor+M": topsis(vektor, p=1),
    "minmax+E": topsis(minmax)}, index=df.index)
print(h.round(4))
print("Peringkat:")
print(h.rank(ascending=False).astype(int))
