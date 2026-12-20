import streamlit as st
import pandas as pd
import joblib
import os

# Konfigurasi halaman
st.set_page_config(
    page_title="Prediksi Bike Sharing",
    page_icon="🚲",
    layout="centered"
)

# Judul aplikasi
st.title("🚲 Prediksi Jumlah Penyewaan Sepeda")
st.write(
    "Aplikasi ini menggunakan algoritma Linear Regression "
    "untuk memprediksi jumlah penyewaan sepeda berdasarkan "
    "kondisi lingkungan dan waktu."
)

st.divider()

# Memuat model menggunakan caching
@st.cache_resource
def load_model():
    model_path = "model_bike_sharing.pkl"

    if not os.path.exists(model_path):
        raise FileNotFoundError("File model tidak ditemukan!")

    return joblib.load(model_path)

# Memuat model
try:
    model = load_model()
    st.success("Model berhasil dimuat!")
except FileNotFoundError:
    st.error("File model tidak ditemukan. Pastikan model_bike_sharing.pkl tersedia.")
    st.stop()
except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()

# Form input
st.subheader("Masukkan Data Prediksi")

season = st.selectbox(
    "Musim",
    options=[1, 2, 3, 4],
    format_func=lambda x: {
        1: "Musim Semi",
        2: "Musim Panas",
        3: "Musim Gugur",
        4: "Musim Dingin"
    }[x]
)

yr = st.selectbox(
    "Tahun",
    options=[0, 1],
    format_func=lambda x: "2011" if x == 0 else "2012"
)

mnth = st.selectbox(
    "Bulan",
    options=list(range(1, 13)),
    format_func=lambda x: f"Bulan {x}"
)

temp = st.number_input(
    "Suhu (0–1)",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.01
)

hum = st.number_input(
    "Kelembapan (0–1)",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.01
)

# Tombol prediksi
if st.button("Prediksi Jumlah Penyewaan", use_container_width=True):

    # Validasi input
    if not (0 <= temp <= 1 and 0 <= hum <= 1):
        st.error("Suhu dan kelembapan harus berada pada rentang 0 sampai 1.")

    else:
        # Membuat DataFrame input
        input_data = pd.DataFrame([{
            "season": season,
            "yr": yr,
            "mnth": mnth,
            "temp": temp,
            "hum": hum
        }])

        # Melakukan prediksi
        try:
            hasil = model.predict(input_data)[0]

            if not pd.notna(hasil):
                raise ValueError("Hasil prediksi tidak valid.")

            hasil = max(0, round(float(hasil)))

            st.success("Prediksi berhasil dilakukan!")

            st.metric(
                label="Prediksi Jumlah Penyewaan Sepeda",
                value=f"{hasil:,} sepeda"
            )

        except Exception as e:
            st.error(f"Terjadi kegagalan prediksi: {e}")

# Informasi model
st.divider()
st.subheader("Informasi Model")

col1, col2 = st.columns(2)

with col1:
    st.write("**Algoritma**")
    st.write("Linear Regression")

    st.write("**Dataset**")
    st.write("Bike Sharing Dataset (day.csv)")

with col2:
    st.write("**Jumlah Data**")
    st.write("731 baris")

    st.write("**Jumlah Fitur**")
    st.write("5 atribut")

# Metrik evaluasi
st.subheader("Hasil Evaluasi Model")

metrics = pd.DataFrame({
    "Metrik": ["MAE", "RMSE", "R²"],
    "Nilai": [657.32, 932.81, 0.7830]
})

st.table(metrics)

st.caption(
    "Model dilatih menggunakan pembagian data "
    "80% training dan 20% testing."
)
