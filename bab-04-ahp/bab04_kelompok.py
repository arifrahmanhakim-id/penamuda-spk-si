"""Bab 4: menggabungkan penilaian tiga penilai."""
import numpy as np
from ahp import matriks, prioritas

np.set_printoptions(suppress=True, precision=4)
# urutan: harga, keamanan, kapasitas
isian = {
    "TI": {(0, 1): 1 / 3, (0, 2): 2, (1, 2): 5},
    "keuangan": {(0, 1): 3, (0, 2): 4, (1, 2): 2},
    "pengguna": {(0, 1): 1 / 2, (0, 2): 1 / 3,
                 (1, 2): 1},
}
M = [matriks(3, a) for a in isian.values()]
for nama, A in zip(isian, M):
    w, _, _, cr = prioritas(A)
    print(f"{nama:9} w={w}  CR={cr:.4f}")

G = np.prod(M, axis=0) ** (1 / len(M))   # (4.8)
print("gabungan geometrik:")
print(G)
w, lam, ci, cr = prioritas(G)
print(f"gabungan  w={w}  CR={cr:.4f}")

H = np.mean(M, axis=0)          # rata-rata hitung
print("rata-rata hitung: a12 =", H[0, 1].round(4),
      " 1/a21 =", (1 / H[1, 0]).round(4))
