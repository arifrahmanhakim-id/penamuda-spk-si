"""Bab 6: fungsi bantu PROMETHEE."""
import numpy as np


def pref(d, jenis, q=0, p=0):
    """Fungsi preferensi (6.2)-(6.4)."""
    if jenis == "biasa":
        return (d > 0).astype(float)
    if jenis == "v":
        return np.clip(d / p, 0, 1)
    if jenis == "linear":
        return np.clip((d - q) / (p - q), 0, 1)
    raise ValueError(jenis)


def arus(X, w, cost, fungsi):
    """Indeks (6.5) dan arus (6.6)-(6.8)."""
    m = len(X)
    pi = np.zeros((m, m))
    for j, (jenis, q, p) in enumerate(fungsi):
        g = -X[:, j] if cost[j] else X[:, j]
        d = g[:, None] - g[None, :]      # (6.1)
        pi += w[j] * pref(d, jenis, q, p)
    plus = pi.sum(axis=1) / (m - 1)
    minus = pi.sum(axis=0) / (m - 1)
    return pi, plus, minus, plus - minus
