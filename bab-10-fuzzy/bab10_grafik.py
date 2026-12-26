"""Bab 10: bobot fuzzy solusi keamanan."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from fuzzy import fahp

plt.style.use("data/gaya.mplstyle")
plt.rcParams.update({"font.size": 7.5})
krit = ["perlindungan", "kinerja", "kelola", "biaya"]
w, _ = fahp(4, {(0, 1): 3, (0, 2): 4, (0, 3): 2,
                (1, 2): 2, (1, 3): 1 / 2,
                (2, 3): 1 / 3})
warna = ["#7B1E2B", "#B5545F", "#9A9AA0", "#5A5A60"]

fig, ax = plt.subplots(figsize=(3.27, 2.0), dpi=200)
for (lo, m, hi), k, c in zip(w, krit, warna):
    ax.plot([lo, m, hi], [0, 1, 0], color=c,
            lw=1.2, label=k)
    ax.fill([lo, m, hi], [0, 1, 0], color=c,
            alpha=.12)
koma = FuncFormatter(
    lambda v, _: f"{v:g}".replace(".", ","))
ax.xaxis.set_major_formatter(koma)
ax.yaxis.set_major_formatter(koma)
ax.set_xlabel("Bobot")
ax.set_ylabel("Derajat keanggotaan")
ax.legend(fontsize=6, frameon=False, ncol=4,
          loc="lower center",
          bbox_to_anchor=(0.5, 1.0))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gambar/g10-01-bobot.png")
print("gambar/g10-01-bobot.png")
