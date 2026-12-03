"""Bab 6: PROMETHEE I dan II, pemilihan vendor."""
import numpy as np
import pandas as pd
from promethee import arus

df = pd.read_csv("data/vendor.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.40, 0.35, 0.25])
cost = np.array([True, False, False])
fungsi = [("linear", 10, 40),   # harga: q=10, p=40
          ("v", 0, 10),         # pengalaman: p=10
          ("biasa", 0, 0)]      # portofolio

pi, plus, minus, net = arus(X, w, cost, fungsi)
kode = list(df.index)
print("Indeks preferensi pi(a,b):")
print(pd.DataFrame(pi, index=kode,
                   columns=kode).round(4))
h = pd.DataFrame({"phi+": plus, "phi-": minus,
                  "phi": net}, index=kode).round(4)
print(h.sort_values("phi", ascending=False))

print("PROMETHEE I:")
m = len(kode)
for a in range(m):
    for b in range(a + 1, m):
        A, B = kode[a], kode[b]
        lebih = plus[a] >= plus[b]
        kurang = minus[a] <= minus[b]
        if lebih and kurang:
            print(f"  {A} mengungguli {B}")
        elif not lebih and not kurang:
            print(f"  {B} mengungguli {A}")
        else:
            print(f"  {A} dan {B} tak terbandingkan")
