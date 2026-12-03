"""Bab 2: bobot ROC, Rank Sum, entropi, CRITIC."""
import numpy as np
import pandas as pd

np.set_printoptions(suppress=True)
df = pd.read_csv("data/isp.csv", index_col="kode")
X = df.to_numpy(dtype=float)
cost = np.array([True, False, False, True])
m, n = X.shape
k = np.arange(1, n + 1)

# (2.7) ROC dan (2.8) Rank Sum, peringkat 1..n
roc = np.array([(1 / k[i:]).sum() / n
                for i in range(n)])
rs = 2 * (n + 1 - k) / (n * (n + 1))
print("ROC      :", roc.round(4))
print("Rank Sum :", rs.round(4))

# (2.9)-(2.11) entropi
P = X / X.sum(axis=0)
E = -(P * np.log(P)).sum(axis=0) / np.log(m)
d = 1 - E
print("E        :", E.round(6))
print("d        :", d.round(6))
print("Entropi  :", (d / d.sum()).round(4))

# (2.12)-(2.13) CRITIC dengan data min-max
mn, mx = X.min(axis=0), X.max(axis=0)
R = np.where(cost, (mx - X) / (mx - mn),
             (X - mn) / (mx - mn))
sd = R.std(axis=0, ddof=1)
r = np.corrcoef(R, rowvar=False)
C = sd * (1 - r).sum(axis=0)
print("sigma    :", sd.round(4))
print("korelasi :")
print(r.round(4))
print("C        :", C.round(4))
print("CRITIC   :", (C / C.sum()).round(4))
