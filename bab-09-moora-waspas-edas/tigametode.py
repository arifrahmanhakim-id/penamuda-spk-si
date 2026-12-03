"""Bab 9: fungsi bantu MOORA, WASPAS, EDAS."""
import numpy as np


def moora(X, w, cost):
    """Normalisasi vektor (9.1), skor y (9.2)."""
    R = X / np.sqrt((X ** 2).sum(axis=0))
    Y = R * w
    return np.where(cost, -Y, Y).sum(axis=1)


def waspas(X, w, cost, lam=0.5):
    """Q1 (9.4), Q2 (9.5), dan Q (9.6)."""
    R = np.where(cost, X.min(axis=0) / X,
                 X / X.max(axis=0))       # (9.3)
    q1 = R @ w
    q2 = np.prod(R ** w, axis=1)
    return lam * q1 + (1 - lam) * q2


def edas(X, w, cost):
    """EDAS: rumus (9.7) sampai (9.10)."""
    av = X.mean(axis=0)
    beda = np.where(cost, av - X, X - av) / av
    pda = np.clip(beda, 0, None)
    nda = np.clip(-beda, 0, None)
    sp, sn = pda @ w, nda @ w
    return (sp / sp.max() + 1 - sn / sn.max()) / 2
