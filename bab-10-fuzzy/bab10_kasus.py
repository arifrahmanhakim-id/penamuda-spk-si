"""Bab 10: memilih solusi keamanan siber."""
import numpy as np
import pandas as pd
from fuzzy import SKALA, fahp, ftopsis

krit = ["perlindungan", "kinerja", "kelola", "biaya"]
df = pd.read_csv("data/penilaian_keamanan.csv")
w, w_tegas = fahp(4, {(0, 1): 3, (0, 2): 4,
                      (0, 3): 2, (1, 2): 2,
                      (1, 3): 1 / 2, (2, 3): 1 / 3})
print("bobot tegas:", w_tegas.round(4))
alt = sorted(df["solusi"].unique())
nilai = np.array([[np.mean(
    [SKALA[v] for v in df[df["solusi"] == a][k]],
    axis=0) for k in krit] for a in alt])
dp, dm, cc = ftopsis(nilai, w)
h = pd.DataFrame({"d+": dp, "d-": dm, "CC": cc},
                 index=alt).round(4)
h["peringkat"] = h["CC"].rank(
    ascending=False).astype(int)
print(h.sort_values("peringkat"))

# kesepakatan penilai: rentang nilai tegas
tegas = df.replace({k: {s: np.mean(v)
                        for s, v in SKALA.items()}
                    for k in krit})
rentang = tegas.groupby("solusi")[krit].agg(
    lambda s: s.max() - s.min())
print("Rentang antarpenilai:")
print(rentang.round(2))
