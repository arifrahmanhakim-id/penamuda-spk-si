"""Bab 8: fungsi bantu VIKOR."""
import numpy as np


def vikor(X, w, cost, v=0.5):
    """S (8.2), R (8.3), dan Q (8.4)."""
    f_baik = np.where(cost, X.min(axis=0),
                      X.max(axis=0))          # (8.1)
    f_buruk = np.where(cost, X.max(axis=0),
                       X.min(axis=0))
    N = w * (f_baik - X) / (f_baik - f_buruk)
    S, R = N.sum(axis=1), N.max(axis=1)
    Q = (v * (S - S.min()) / (S.max() - S.min())
         + (1 - v) * (R - R.min())
         / (R.max() - R.min()))
    return S, R, Q


def kompromi(S, R, Q):
    """Syarat C1 dan C2 serta himpunan kompromi."""
    urut = np.argsort(Q)
    dq = 1 / (len(Q) - 1)
    c1 = Q[urut[1]] - Q[urut[0]] >= dq
    c2 = urut[0] in (S.argmin(), R.argmin())
    if not c1:     # C1 gagal: semua selisih < DQ
        return c1, c2, [i for i in urut
                        if Q[i] - Q[urut[0]] < dq]
    if not c2:     # hanya C2 yang gagal
        return c1, c2, list(urut[:2])
    return c1, c2, [urut[0]]
