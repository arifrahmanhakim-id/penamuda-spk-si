"""Bab 7: ELECTRE I untuk aplikasi helpdesk."""
import numpy as np
import pandas as pd
from electre import electre

df = pd.read_csv("data/helpdesk.csv",
                 index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.30, 0.20, 0.20])
cost = np.array([True, False, False, True])
k = list(df.index)

C, D, c, d, E = electre(X, w, cost)
print("Concordance C:")
print(pd.DataFrame(C, index=k, columns=k).round(2))
print("Discordance D:")
print(pd.DataFrame(D, index=k, columns=k).round(3))
print(f"ambang c = {c:.4f}, d = {d:.4f}")
print("Matriks agregat E:")
print(pd.DataFrame(E, index=k, columns=k))
inti = [k[j] for j in range(len(k))
        if E[:, j].sum() == 0]
print("Tidak diungguli siapa pun:", inti)
