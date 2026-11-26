import streamlit as st

from pemanggilan import biaya_Sampah

st.title("🏠Estimasi Pembayaran Kos Perbulan")
st.write("Selamat datang di Aplikasi estimasi biaya kos perbulan")

nama_penghuni = st.text_input("Masukkan nama penghuni kos")
sewa_kos = st.number_input("Masukkan biaya sewa kos perbulan (Rp)", min_value=500000, max_value=5000000, value=500000)
biaya_listrik = st.slider("Masukkan biaya listrik perbulan (Rp)", min_value=50000, max_value=100000, value=50000)
biaya_sampah = st.checkbox("Apakah ada tambahan biaya sampah?")

nominal_sampah = biaya_Sampah(biaya_sampah)

if st.button("Hitung"):
    akhir = sewa_kos + biaya_listrik + nominal_sampah
    st.success(f"Total biaya kos perbulan untuk {nama_penghuni} adalah Rp {akhir:,}")

grafik = {"komponen": ["sewa_kos", "biaya_listrik", "biaya_sampah"],
          "biaya": [sewa_kos, biaya_listrik, nominal_sampah]
}
st.line_chart(grafik, x="komponen", y="biaya")