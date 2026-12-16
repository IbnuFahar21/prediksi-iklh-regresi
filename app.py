import streamlit as st


# Koefisien OLS dari eksperimen laporan (fitur 2021 -> IKLH 2022, n=381).
# Nilai presisi penuh digunakan agar hasil lebih dekat dengan komputasi laporan.
INTERCEPT = 11.436829311466337
COEF_IKA = 0.233708373429568
COEF_IKU = 0.354573669165890
COEF_IKL = 0.240290542032692


st.set_page_config(page_title="Prediksi IKLH | Kelompok 12", page_icon="🌿", layout="centered")
st.title("🌿 Estimasi IKLH dengan Regresi")
st.write(
    "Aplikasi demo untuk memperkirakan Indeks Kualitas Lingkungan Hidup (IKLH) "
    "dari tiga komponen: IKA, IKU, dan IKL. Model memakai persamaan OLS pada laporan Kelompok 12."
)

with st.sidebar:
    st.header("Tentang model")
    st.write("Metode: regresi linear berganda (OLS)")
    st.write("IKA = Indeks Kualitas Air")
    st.write("IKU = Indeks Kualitas Udara")
    st.write("IKL = Indeks Kualitas Lahan")
    st.write("Pelatihan: komponen 2021 → IKLH 2022 (381 wilayah)")
    st.write("Uji temporal: komponen 2023 → IKLH 2024 (491 wilayah)")
    st.caption(
        "Estimasi ini adalah hasil model akademik, bukan angka IKLH resmi. "
        "Kinerja untuk tahun lain belum divalidasi oleh pengujian laporan."
    )

st.subheader("Masukkan nilai komponen")
st.caption(
    "Masukkan nilai dengan skala yang sama seperti dataset (umumnya 0–100). "
    "Model memperkirakan IKLH pada tahun setelah tahun komponen yang dimasukkan."
)

with st.form("form_prediksi"):
    tahun_fitur = st.number_input(
        "Tahun nilai komponen", min_value=2000, max_value=2098, value=2023, step=1
    )
    kolom_ika, kolom_iku, kolom_ikl = st.columns(3)
    with kolom_ika:
        ika = st.number_input("IKA", min_value=0.0, max_value=100.0, value=50.0, step=0.1)
    with kolom_iku:
        iku = st.number_input("IKU", min_value=0.0, max_value=100.0, value=50.0, step=0.1)
    with kolom_ikl:
        ikl = st.number_input("IKL", min_value=0.0, max_value=100.0, value=50.0, step=0.1)
    hitung = st.form_submit_button("Hitung estimasi IKLH", type="primary", use_container_width=True)

if hitung:
    prediksi = INTERCEPT + COEF_IKA * ika + COEF_IKU * iku + COEF_IKL * ikl
    tahun_target = int(tahun_fitur) + 1

    st.subheader(f"Hasil estimasi IKLH tahun {tahun_target}")
    st.metric("Prediksi IKLH", f"{prediksi:.2f}")

    if not 0 <= prediksi <= 100:
        st.warning(
            "Hasil berada di luar rentang 0–100. Nilai ini tidak dipotong otomatis; "
            "periksa kembali skala input dan ingat bahwa regresi linear dapat menghasilkan nilai di luar rentang data."
        )

    st.markdown("**Rincian perhitungan**")
    st.code(
        f"IKLH = {INTERCEPT:.6f} + ({COEF_IKA:.6f} × {ika:.2f}) "
        f"+ ({COEF_IKU:.6f} × {iku:.2f}) + ({COEF_IKL:.6f} × {ikl:.2f})\n"
        f"IKLH = {prediksi:.4f}"
    )

with st.expander("Lihat persamaan dan evaluasi pada laporan"):
    st.latex(r"IKLH_{t+1}=11.436829+0.233708(IKA_t)+0.354574(IKU_t)+0.240291(IKL_t)")
    st.write("Koefisien pada persamaan di atas ditampilkan dengan pembulatan; aplikasi menghitung memakai presisi penuh.")
    st.markdown("**Hasil uji temporal 2023 → 2024 (491 wilayah):**")
    st.table(
        [
            {"Metrik": "MAE", "Nilai": "2.759 poin"},
            {"Metrik": "RMSE", "Nilai": "5.005 poin"},
            {"Metrik": "MAPE", "Nilai": "4.459%"},
            {"Metrik": "R²", "Nilai": "0.633"},
        ]
    )
    st.caption(
        "Metrik tersebut menggambarkan hasil pada data uji di laporan. "
        "Metrik tidak dihitung ulang dari input individual pada aplikasi."
    )

st.divider()
st.caption("Project Akhir EAS · Kelompok 12 · Demo model regresi IKLH")

