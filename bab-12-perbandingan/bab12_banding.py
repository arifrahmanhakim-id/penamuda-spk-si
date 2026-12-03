"""Bab 12: delapan metode pada dataset bersama."""
import pandas as pd
from metode import peringkat

alt = pd.read_csv("data/dataset_bersama.csv",
                  index_col="kode")
krit = pd.read_csv("data/bobot_bersama.csv")
X = alt[krit["kode"]].to_numpy(dtype=float)
w = krit["bobot"].to_numpy()
cost = (krit["jenis"] == "cost").to_numpy()

M = pd.DataFrame(peringkat(X, w, cost),
                 index=alt.index)
rata2 = M.mean(axis=1).sort_values()    # (12.4)
T = M.loc[rata2.index].T.astype(object)
T.loc["rata2"] = rata2.map("{:.2f}".format)
print(T)

kor = pd.DataFrame({
    "rho": M.corr("spearman")["SAW"],    # (12.1)
    "tau": M.corr("kendall")["SAW"]})    # (12.2)
print("Korelasi terhadap SAW:")
print(kor.round(2))
