import streamlit as st

def biaya_Sampah(jumlah):
    if jumlah == True:
        hasil = st.number_input(
            "Masukkan biaya sampah perbulan (Rp)",
            min_value=1000,
            max_value=200000,
            value=5000
         )
        return hasil
    else:
        return 0
