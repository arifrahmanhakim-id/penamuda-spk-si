"""Bab 4: bobot kriteria AHP langkah demi langkah."""
import numpy as np
from ahp import RI, matriks

np.set_printoptions(suppress=True, precision=4)
# urutan: harga, keamanan, kapasitas
A = matriks(3, {(0, 1): 1 / 3, (0, 2): 2,
                (1, 2): 5})
print(A)
cs = A.sum(axis=0)
N = A / cs
w = N.mean(axis=1)
print("jumlah kolom:", cs)
print("ternormalisasi:")
print(N)
print("bobot w     :", w)
Aw = A @ w
lam = (Aw / w).mean()
ci = (lam - 3) / 2
print("Aw          :", Aw)
print(f"lambda={lam:.4f}  CI={ci:.4f}  "
      f"CR={ci / RI[2]:.4f}")

# pembanding: vektor eigen dan rata-rata geometrik
nilai, vek = np.linalg.eig(A)
v = np.abs(vek[:, nilai.real.argmax()].real)
print("eigen       :", v / v.sum())
g = A.prod(axis=1) ** (1 / 3)
print("geometrik   :", g / g.sum())
