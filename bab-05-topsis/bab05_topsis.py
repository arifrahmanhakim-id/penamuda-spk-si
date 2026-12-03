"""Bab 5: TOPSIS langkah demi langkah (LMS)."""
import numpy as np
import pandas as pd

pd.set_option("display.width", 60)
df = pd.read_csv("data/lms.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.30, 0.30, 0.20, 0.20])
cost = np.array([True, False, False, True])

R = X / np.sqrt((X ** 2).sum(axis=0))     # (5.1)
Y = R * w                                 # (5.2)
ip = np.where(cost, Y.min(axis=0),
              Y.max(axis=0))              # (5.3)
im = np.where(cost, Y.max(axis=0),
              Y.min(axis=0))              # (5.4)
dp = np.sqrt(((Y - ip) ** 2).sum(axis=1))  # (5.5)
dm = np.sqrt(((Y - im) ** 2).sum(axis=1))  # (5.6)
V = dm / (dp + dm)                        # (5.7)

print(pd.DataFrame(Y, index=df.index,
                   columns=df.columns).round(4))
print("A+ :", ip.round(4))
print("A- :", im.round(4))
h = pd.DataFrame({"D+": dp, "D-": dm, "V": V},
                 index=df.index).round(4)
h["peringkat"] = h["V"].rank(
    ascending=False).astype(int)
print(h)
