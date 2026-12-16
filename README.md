# Demo Regresi IKLH — Kelompok 12

Aplikasi Streamlit sederhana untuk mencoba persamaan regresi OLS pada laporan. Pengguna memasukkan IKA, IKU, dan IKL untuk melihat estimasi IKLH tahun berikutnya.

## Menjalankan di komputer

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy gratis ke Streamlit Community Cloud

1. Unggah `app.py` dan `requirements.txt` ke sebuah repositori GitHub.
2. Buka https://share.streamlit.io dan masuk menggunakan GitHub.
3. Pilih **Create app**, kemudian pilih repositori, branch, dan `app.py`.
4. Tekan **Deploy**. Setelah selesai, buka tautan `*.streamlit.app` yang diberikan.

Notebook Colab tidak dipakai sebagai entry point hosting; `app.py` adalah aplikasi web yang dijalankan Streamlit.

## Catatan model

- Prediktor: IKA, IKU, dan IKL.
- Pelatihan sesuai laporan: komponen 2021 untuk target IKLH 2022 (381 wilayah).
- Uji temporal sesuai laporan: komponen 2023 untuk target IKLH 2024 (491 wilayah).
- Koefisien yang dipakai adalah koefisien OLS presisi penuh dari workbook proyek. Persamaan di laporan menampilkannya dalam pembulatan.
- Ini merupakan demo akademik, bukan layanan resmi penerbitan nilai IKLH. Pengujian laporan hanya mencakup periode yang tercantum di atas.
