"""Bab 2: empat cara normalisasi data ISP."""
import numpy as np
import pandas as pd

df = pd.read_csv("data/isp.csv", index_col="kode")
X = df.to_numpy(dtype=float)
cost = np.array([True, False, False, True])
mn, mx = X.min(axis=0), X.max(axis=0)

# (2.1)-(2.2) linear: x/max atau min/x
lin = np.where(cost, mn / X, X / mx)
# (2.3)-(2.4) min-max
mm = np.where(cost, (mx - X) / (mx - mn),
              (X - mn) / (mx - mn))
# (2.5) vektor
vek = X / np.sqrt((X ** 2).sum(axis=0))
# (2.6) jumlah
jml = X / X.sum(axis=0)

pd.set_option("display.width", 60)
for nama, R in [("Linear", lin), ("Min-max", mm),
                ("Vektor", vek), ("Jumlah", jml)]:
    print(f"--- {nama}")
    print(pd.DataFrame(R, index=df.index,
                       columns=df.columns).round(4))
