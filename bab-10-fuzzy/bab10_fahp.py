"""Bab 10: bobot fuzzy AHP aplikasi absensi."""
import numpy as np
from fuzzy import fahp, pusat

np.set_printoptions(suppress=True, precision=4)
# urutan: biaya, fitur, kemudahan
w, w_tegas = fahp(3, {(0, 1): 1 / 3, (0, 2): 1 / 2,
                      (1, 2): 2})
print("bobot fuzzy (l, m, u):")
print(w)
print("titik berat :", pusat(w))
print("bobot tegas :", w_tegas)
