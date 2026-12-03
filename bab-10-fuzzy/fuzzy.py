"""Bab 10: fungsi bantu bilangan fuzzy segitiga."""
import numpy as np

# skala linguistik penilaian (Tabel 10.1)
SKALA = {"B": (0, 1, 3), "AB": (1, 3, 5),
         "C": (3, 5, 7), "BK": (5, 7, 9),
         "SB": (7, 9, 10)}


def tfn_saaty(a):
    """Angka Saaty -> bilangan fuzzy (Tabel 10.2)."""
    if a < 1:
        lo, m, hi = tfn_saaty(round(1 / a))
        return (1 / hi, 1 / m, 1 / lo)
    if a == 1:
        return (1, 1, 1)
    return (a - 1, a, min(a + 1, 9))


def pusat(a):
    """Defuzzifikasi titik berat (10.3)."""
    return np.asarray(a, dtype=float).mean(axis=-1)


def jarak(a, b):
    """Jarak verteks dua bilangan fuzzy (10.4)."""
    d = np.asarray(a, dtype=float) - b
    return np.sqrt((d ** 2).mean(axis=-1))


def fahp(n, atas):
    """Bobot fuzzy AHP Buckley (10.5)-(10.7)."""
    A = np.ones((n, n, 3))
    for (i, j), a in atas.items():
        A[i, j] = tfn_saaty(a)
        A[j, i] = tfn_saaty(1 / a)
    r = A.prod(axis=1) ** (1 / n)        # (10.5)
    w = r / r.sum(axis=0)[::-1]          # (10.6)
    c = pusat(w)
    return w, c / c.sum()                # (10.7)


def ftopsis(nilai, w):
    """Fuzzy TOPSIS Chen (10.8)-(10.11)."""
    R = nilai / nilai[..., 2].max(axis=0)[:, None]
    V = R * w                            # (10.9)
    dp = jarak(V, 1).sum(axis=1)         # (10.10)
    dm = jarak(V, 0).sum(axis=1)
    return dp, dm, dm / (dp + dm)        # (10.11)
