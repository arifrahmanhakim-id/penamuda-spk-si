"""Bab 11: entropi, gain, dan Naive Bayes manual."""
import numpy as np
import pandas as pd

d = pd.read_csv("data/latih.csv")
fitur = ["ipk", "hadir", "kerja"]


def entropi(y):
    p = y.value_counts(normalize=True)
    return float(-(p * np.log2(p)).sum())     # (11.1)


def gain(df, a):
    sisa = sum(len(s) / len(df) * entropi(s.berisiko)
               for _, s in df.groupby(a))
    return entropi(df.berisiko) - sisa   # (11.2)


print("H(S) =", round(entropi(d.berisiko), 4))
for a in fitur:
    print(f"gain({a}) = {gain(d, a):.4f}")
sedang = d[d.ipk == "sedang"]
print("cabang sedang:", {a: round(gain(sedang, a), 4)
                         for a in ["hadir", "kerja"]})

# Naive Bayes (11.3)-(11.4) dengan Laplace (11.5)
baru = {"ipk": "sedang", "hadir": "tinggi",
        "kerja": "ya"}
skor = {}
for c, s in d.groupby("berisiko"):
    p = len(s) / len(d)
    for a, v in baru.items():
        k = d[a].nunique()
        p *= ((s[a] == v).sum() + 1) / (len(s) + k)
    skor[c] = p
tot = sum(skor.values())
for c, p in skor.items():
    print(f"P({c} | baru) = {p / tot:.4f}")
