"""Bab 10: fuzzy TOPSIS aplikasi absensi."""
import numpy as np
import pandas as pd
from fuzzy import SKALA, fahp, ftopsis

krit = ["biaya", "fitur", "kemudahan"]
df = pd.read_csv("data/penilaian_absensi.csv")
w, _ = fahp(3, {(0, 1): 1 / 3, (0, 2): 1 / 2,
                (1, 2): 2})
alt = sorted(df["aplikasi"].unique())
# (10.8) rata-rata penilaian para penilai
nilai = np.array([[np.mean(
    [SKALA[v] for v in df[df["aplikasi"] == a][k]],
    axis=0) for k in krit] for a in alt])
print("nilai gabungan A1 (baris = kriteria):")
print(nilai[0])
dp, dm, cc = ftopsis(nilai, w)
h = pd.DataFrame({"d+": dp, "d-": dm, "CC": cc},
                 index=alt).round(4)
h["peringkat"] = h["CC"].rank(
    ascending=False).astype(int)
print(h)
