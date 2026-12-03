"""Bab 4: fungsi bantu AHP."""
import numpy as np

# indeks acak (RI) Saaty untuk n = 1..10
RI = [0, 0, 0.58, 0.90, 1.12, 1.24, 1.32,
      1.41, 1.45, 1.49]


def matriks(n, atas):
    """Isi segitiga atas; bawahnya kebalikan (4.1)."""
    A = np.ones((n, n))
    for (i, j), a in atas.items():
        A[i, j], A[j, i] = a, 1 / a
    return A


def prioritas(A):
    """Bobot (4.2), lambda maks (4.3), CI, CR."""
    A = np.asarray(A, dtype=float)
    n = len(A)
    w = (A / A.sum(axis=0)).mean(axis=1)
    lam = ((A @ w) / w).mean()
    ci = (lam - n) / (n - 1)
    cr = ci / RI[n - 1] if n > 2 else 0.0
    return w, lam, ci, cr
