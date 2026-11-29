import streamlit as st

st.title("KassierVyo")
st.write("Aplikasi Kasir Sederhana")

produk = {
    "Air Mineral": 5000,
    "Roti": 8000,
    "Susu": 7000,
    "Mie Instan": 4000,
    "Ice Cream": 6000
}

def hitung_total(harga, jumlah, diskon):
    total = harga * jumlah
    potongan = total * diskon / 100
    bayar = total - potongan
    return total, potongan, bayar

st.header("Pembelian Barang")

barang = st.selectbox("Pilih Barang", produk.keys())
harga = produk[barang]

jumlah = st.number_input("Jumlah Barang", 1, 100, 1)

pelanggan = st.radio("Jenis Pelanggan", ["Biasa", "Member"])

promo = st.checkbox("Promo Tambahan 5%")

if pelanggan == "Member":
    diskon = 10
else:
    diskon = 0

if promo:
    diskon = diskon + 5

subtotal, potongan, bayar = hitung_total(harga, jumlah, diskon)

st.header("Hasil Pembelian")

st.write("Nama Barang:", barang)
st.write("Harga:", harga)
st.write("Jumlah:", jumlah)
st.write("Subtotal:", subtotal)
st.write("Diskon:", potongan)

st.metric("Total Pembayaran", f"Rp{bayar:,.0f}")

st.write("Terima kasih sudah berbelanja.")