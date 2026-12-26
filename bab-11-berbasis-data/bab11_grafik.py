"""Bab 11: presisi dan recall per ambang."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter
from sklearn.metrics import (precision_score,
                             recall_score)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
df = pd.read_csv("data/mahasiswa.csv",
                 index_col="nim")
X, y = df.drop(columns="berisiko"), df["berisiko"]
Xl, Xu, yl, yu = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=1)
nb = GaussianNB().fit(Xl, yl)
peluang = nb.predict_proba(Xu)[:, 1]

ambang = np.arange(0.1, 0.91, 0.05)
pres = [precision_score(yu, peluang > t)
        for t in ambang]
rec = [recall_score(yu, peluang > t)
       for t in ambang]

fig, ax = plt.subplots(figsize=(3.27, 1.8), dpi=200)
ax.plot(ambang, rec, color="#7B1E2B", lw=1.4,
        label="recall")
ax.plot(ambang, pres, color="#9A9AA0", lw=1.4,
        label="presisi")
for t in (0.3, 0.5):
    ax.axvline(t, color="#5A5A60", lw=0.6, ls=":")
koma = FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ","))
ax.xaxis.set_major_formatter(koma)
ax.yaxis.set_major_formatter(koma)
ax.set_xlabel("Ambang peluang")
ax.legend(fontsize=6.5, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g11-01-ambang.png")
print("gambar/g11-01-ambang.png")
