"""Bab 7: fungsi bantu ELECTRE I."""
import numpy as np


def electre(X, w, cost):
    """C (7.1), D (7.2), ambang, dan E (7.5)."""
    G = np.where(cost, -X, X)
    m = len(X)
    rentang = G.max(axis=0) - G.min(axis=0)
    C = np.zeros((m, m))
    D = np.zeros((m, m))
    for a in range(m):
        for b in range(m):
            if a != b:
                C[a, b] = w[G[a] >= G[b]].sum()
                kalah = np.clip(G[b] - G[a], 0, None)
                D[a, b] = (kalah / rentang).max()
    luar = ~np.eye(m, dtype=bool)
    # ambang (7.3)-(7.4)
    c, d = C[luar].mean(), D[luar].mean()
    E = (C >= c) & (D <= d) & luar
    return C, D, c, d, E.astype(int)
