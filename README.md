# Prediksi Jumlah Penyewaan Sepeda

## Deskripsi
Aplikasi ini merupakan aplikasi prediksi jumlah penyewaan sepeda menggunakan algoritma Linear Regression dengan dataset Bike Sharing (day.csv).

Aplikasi dibangun menggunakan Streamlit dan model disimpan menggunakan Joblib.

## Teknologi
- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

## Fitur Aplikasi
- Input 5 atribut prediksi.
- Prediksi jumlah penyewaan sepeda.
- Validasi input.
- Informasi model.
- Menampilkan metrik evaluasi.

## Model
- Algoritma: Linear Regression
- Dataset: Bike Sharing Dataset
- Jumlah data: 731
- Fitur: season, yr, mnth, temp, hum
- MAE: 657.32
- RMSE: 932.81
- R2: 0.7830

## Cara Menjalankan

1. Clone repository:
   git clone URL_REPOSITORY

2. Masuk ke folder proyek:
   cd praktikum-10-6-bike-sharing

3. Instal library:
   pip install -r requirements.txt

4. Jalankan aplikasi:
   streamlit run app.py

## File Proyek
- app.py
- model_bike_sharing.pkl
- requirements.txt
- README.md
