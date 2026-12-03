"""Bab 12: aplikasi web SPK dengan Streamlit."""
import pandas as pd
import streamlit as st
from metode import METODE, peringkat

st.title("SPK Pemilihan SIM Kampus")
alt = pd.read_csv("data/dataset_bersama.csv",
                  index_col="kode")
krit = pd.read_csv("data/bobot_bersama.csv")
berkas = st.file_uploader("Data alternatif (CSV)",
                          type="csv")
if berkas is not None:
    alt = pd.read_csv(berkas, index_col="kode")

st.subheader("Bobot kriteria")
kolom = st.columns(len(krit))
bobot = [k.number_input(r.kode, 0.0, 1.0,
                        float(r.bobot), 0.05)
         for k, r in zip(kolom, krit.itertuples())]
w = pd.Series(bobot) / sum(bobot)
pilih = st.multiselect("Metode", list(METODE),
                       ["SAW", "TOPSIS", "VIKOR"])

X = alt[krit["kode"]].to_numpy(dtype=float)
cost = (krit["jenis"] == "cost").to_numpy()
P = pd.DataFrame(peringkat(X, w.to_numpy(), cost),
                 index=alt["alternatif"])[pilih]
P["rata-rata"] = P.mean(axis=1).round(2)
st.subheader("Peringkat (1 = terbaik)")
st.dataframe(P.sort_values("rata-rata"))
st.caption("Rata-rata peringkat: makin pendek "
           "makin baik")
st.bar_chart(P["rata-rata"].sort_values())
