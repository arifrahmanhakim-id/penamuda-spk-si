# Kode Sumber — *Sistem Pendukung Keputusan untuk Sistem Informasi: Memahami Metode Lewat Hitungan Manual dan Python*

Pendamping buku **Sistem Pendukung Keputusan untuk Sistem Informasi: Memahami Metode Lewat Hitungan Manual dan Python** karya **Arif Rahman Hakim, dkk.**

Semua kode di buku tersedia di sini, sehingga Anda dapat **mereplikasi setiap
hitungan manual dengan Python tanpa mengetik ulang**. Kode diuji dengan
Python 3.12 dan matplotlib 3.11.2, numpy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, scipy 1.18.1, streamlit 1.67.0.

## Persiapan (sekali saja)

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Dua cara menjalankan

1. **Terminal.** Masuk ke folder bab, lalu jalankan skripnya:
   ```bash
   cd bab-05-topsis
   python bab05_topsis.py
   ```
2. **Jupyter Notebook.** Buka berkas `.ipynb` di folder bab (misalnya
   `bab-05-topsis/bab-05-topsis.ipynb`) lalu *Run All*.
3. **Aplikasi web (Bab 12).** Dari folder `bab-12-perbandingan`, jalankan
   `streamlit run bab12_app.py` lalu buka alamat yang tampil di peramban.

> Jalankan skrip atau notebook **dari dalam folder babnya** agar folder `data/`
> terbaca. Skrip `*_grafik.py` menyimpan gambarnya di folder `gambar/`.

## Isi per bab

| Folder | Bab | Berkas kode |
|---|---|---|
| `bab-01-dasar-spk/` | BAB 1 — Dasar Sistem Pendukung Keputusan | `bab01_dasar.py`, `bab01_kasus.py`, `bab01_grafik.py` |
| `bab-02-normalisasi-bobot/` | BAB 2 — Normalisasi dan Bobot Kriteria | `bab02_normalisasi.py`, `bab02_bobot.py`, `bab02_kasus.py`, `bab02_grafik.py` |
| `bab-03-saw-wp/` | BAB 3 — Penjumlahan dan Perkalian Berbobot | `bab03_saw.py`, `bab03_wp.py`, `bab03_kasus.py`, `bab03_grafik.py` |
| `bab-04-ahp/` | BAB 4 — Perbandingan Berpasangan AHP | `ahp.py`, `bab04_ahp.py`, `bab04_sintesis.py`, `bab04_kelompok.py`, `bab04_kasus.py`, `bab04_grafik.py` |
| `bab-05-topsis/` | BAB 5 — Jarak ke Solusi Ideal | `bab05_topsis.py`, `bab05_variasi.py`, `bab05_kasus.py`, `bab05_grafik.py` |
| `bab-06-promethee/` | BAB 6 — Peringkat dengan PROMETHEE | `promethee.py`, `bab06_promethee.py`, `bab06_parameter.py`, `bab06_kasus.py`, `bab06_grafik.py` |
| `bab-07-electre/` | BAB 7 — Eliminasi dengan ELECTRE | `electre.py`, `bab07_electre.py`, `bab07_ambang.py`, `bab07_kasus.py`, `bab07_grafik.py` |
| `bab-08-vikor/` | BAB 8 — Solusi Kompromi VIKOR | `vikor.py`, `bab08_vikor.py`, `bab08_topsis.py`, `bab08_kasus.py`, `bab08_grafik.py` |
| `bab-09-moora-waspas-edas/` | BAB 9 — MOORA, WASPAS, dan EDAS | `tigametode.py`, `bab09_tiga.py`, `bab09_lambda.py`, `bab09_kasus.py`, `bab09_grafik.py` |
| `bab-10-fuzzy/` | BAB 10 — Keputusan dengan Logika Fuzzy | `fuzzy.py`, `bab10_fahp.py`, `bab10_ftopsis.py`, `bab10_kasus.py`, `bab10_grafik.py` |
| `bab-11-berbasis-data/` | BAB 11 — Keputusan Berbasis Data | `bab11_manual.py`, `bab11_pohon.py`, `buat_data.py`, `bab11_kasus.py`, `bab11_grafik.py` |
| `bab-12-perbandingan/` | BAB 12 — Membandingkan Metode Keputusan | `promethee.py`, `vikor.py`, `tigametode.py`, `metode.py`, `bab12_banding.py`, `bab12_grafik.py`, `bab12_sensitivitas.py`, `bab12_app.py` |

## Dataset

Folder `dataset/` berisi salinan semua data buku dalam format CSV, diberi awalan
nomor bab. Sebagian besar data sengaja dibuat kecil agar dapat dihitung dengan tangan;
`dataset_bersama.csv` (6 SIM kampus × 6 kriteria) dipakai bersama oleh beberapa bab.

| Berkas | Asal | Keterangan |
|---|---|---|
| `bab-01_kasir.csv` | `bab-01-dasar-spk/` | 5 baris; kolom: kode,harga_ribu,fitur,mudah,dukungan,qris |
| `bab-01_laptop.csv` | `bab-01-dasar-spk/` | 4 baris; kolom: kode,harga,performa,baterai,berat |
| `bab-02_bobot_bersama.csv` | `bab-02-normalisasi-bobot/` | 6 baris; kolom: kode,kriteria,jenis,satuan,bobot |
| `bab-02_dataset_bersama.csv` | `bab-02-normalisasi-bobot/` | 6 baris; kolom: kode,alternatif,C1,C2,C3,C4,C5,C6 |
| `bab-02_isp.csv` | `bab-02-normalisasi-bobot/` | 4 baris; kolom: kode,biaya,kecepatan,uptime,respons |
| `bab-03_beasiswa.csv` | `bab-03-saw-wp/` | 8 baris; kolom: kode,ipk,penghasilan,tanggungan,prestasi |
| `bab-03_kurir.csv` | `bab-03-saw-wp/` | 4 baris; kolom: kode,ongkir,lama,sukses,rating |
| `bab-05_bobot_bersama.csv` | `bab-05-topsis/` | 6 baris; kolom: kode,kriteria,jenis,satuan,bobot |
| `bab-05_dataset_bersama.csv` | `bab-05-topsis/` | 6 baris; kolom: kode,alternatif,C1,C2,C3,C4,C5,C6 |
| `bab-05_lms.csv` | `bab-05-topsis/` | 4 baris; kolom: kode,biaya,fitur,kemudahan,muat |
| `bab-06_proyek.csv` | `bab-06-promethee/` | 5 baris; kolom: kode,proyek,manfaat,biaya,risiko,durasi,pengguna |
| `bab-06_vendor.csv` | `bab-06-promethee/` | 4 baris; kolom: kode,harga,pengalaman,portofolio |
| `bab-07_helpdesk.csv` | `bab-07-electre/` | 5 baris; kolom: kode,biaya,fitur,kemudahan,respons |
| `bab-07_kandidat.csv` | `bab-07-electre/` | 7 baris; kolom: kode,teknis,wawancara,pengalaman,gaji,sertifikat |
| `bab-08_gateway.csv` | `bab-08-vikor/` | 4 baris; kolom: kode,biaya,pencairan,uptime,kanal |
| `bab-08_lokasi.csv` | `bab-08-vikor/` | 5 baris; kolom: kode,lokasi,sewa,latensi,risiko,tier,isp |
| `bab-09_belanja.csv` | `bab-09-moora-waspas-edas/` | 6 baris; kolom: kode,rating,positif,muat,ukuran,keluhan |
| `bab-09_proyekapp.csv` | `bab-09-moora-waspas-edas/` | 5 baris; kolom: kode,biaya,fitur,integrasi,belajar |
| `bab-10_penilaian_absensi.csv` | `bab-10-fuzzy/` | 6 baris; kolom: penilai,aplikasi,biaya,fitur,kemudahan |
| `bab-10_penilaian_keamanan.csv` | `bab-10-fuzzy/` | 12 baris; kolom: penilai,solusi,perlindungan,kinerja,kelola,biaya |
| `bab-11_latih.csv` | `bab-11-berbasis-data/` | 12 baris; kolom: id,ipk,hadir,kerja,berisiko |
| `bab-11_mahasiswa.csv` | `bab-11-berbasis-data/` | 400 baris; kolom: nim,ipk,hadir,rasio_sks,kerja,tunggakan,berisiko |
| `bab-11_uji.csv` | `bab-11-berbasis-data/` | 8 baris; kolom: id,ipk,hadir,kerja,berisiko |
| `bab-12_bobot_bersama.csv` | `bab-12-perbandingan/` | 6 baris; kolom: kode,kriteria,jenis,satuan,bobot |
| `bab-12_dataset_bersama.csv` | `bab-12-perbandingan/` | 6 baris; kolom: kode,alternatif,C1,C2,C3,C4,C5,C6 |

## Lisensi

Kode boleh digunakan, diubah, dan dibagikan untuk keperluan belajar dan mengajar
dengan menyebutkan sumbernya.
