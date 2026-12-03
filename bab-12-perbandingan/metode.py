"""Bab 12: delapan metode dengan satu antarmuka."""
import numpy as np
from scipy.stats import rankdata
from promethee import arus
from tigametode import edas, moora, waspas
from vikor import vikor


def saw(X, w, cost):
    R = np.where(cost, X.min(axis=0) / X,
                 X / X.max(axis=0))
    return R @ w


def wp(X, w, cost):
    S = np.prod(X ** np.where(cost, -w, w), axis=1)
    return S / S.sum()


def topsis(X, w, cost):
    Y = X / np.sqrt((X ** 2).sum(axis=0)) * w
    ip = np.where(cost, Y.min(axis=0), Y.max(axis=0))
    im = np.where(cost, Y.max(axis=0), Y.min(axis=0))
    dp = np.sqrt(((Y - ip) ** 2).sum(axis=1))
    dm = np.sqrt(((Y - im) ** 2).sum(axis=1))
    return dm / (dp + dm)


def promethee2(X, w, cost):
    fungsi = [("biasa", 0, 0)] * X.shape[1]
    return arus(X, w, cost, fungsi)[3]


def vikor_q(X, w, cost):
    return -vikor(X, w, cost)[2]   # Q kecil = baik


# semua skor: semakin besar semakin baik
METODE = {"SAW": saw, "WP": wp, "TOPSIS": topsis,
          "PROMETHEE": promethee2, "VIKOR": vikor_q,
          "MOORA": moora, "WASPAS": waspas,
          "EDAS": edas}


def peringkat(X, w, cost):
    """Peringkat semua metode; 1 = terbaik."""
    return {m: rankdata(-f(X, w, cost).round(6),
                        method="min").astype(int)
            for m, f in METODE.items()}
