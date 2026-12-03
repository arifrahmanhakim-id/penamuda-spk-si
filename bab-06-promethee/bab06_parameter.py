"""Bab 6: pengaruh parameter fungsi preferensi."""
import numpy as np
import pandas as pd
from promethee import arus

df = pd.read_csv("data/vendor.csv", index_col="kode")
X = df.to_numpy(dtype=float)
w = np.array([0.40, 0.35, 0.25])
cost = np.array([True, False, False])
porto = ("biasa", 0, 0)
skenario = {
    "p=5": [("linear", 10, 40), ("v", 0, 5), porto],
    "p=10": [("linear", 10, 40), ("v", 0, 10), porto],
    "p=20": [("linear", 10, 40), ("v", 0, 20), porto],
    "biasa": [porto, porto, porto],
}
phi = pd.DataFrame({nama: arus(X, w, cost, f)[3]
                    for nama, f in skenario.items()},
                   index=df.index)
print("Arus bersih phi:")
print(phi.round(4))
print("Urutan PROMETHEE II:")
for nama in phi:
    urut = phi[nama].sort_values(ascending=False)
    print(f"  {nama:6}", " > ".join(urut.index))
