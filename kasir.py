import streamlit as st

# data barang
barang = [
    {"nama": "Indomie Goreng", "harga": 3500},
    {"nama": "Teh Botol", "harga": 6000},
    {"nama": "Roti Coklat", "harga": 8000},
    {"nama": "Kopi Susu", "harga": 12000},
    {"nama": "Keripik Kentang", "harga": 10000},
    {"nama": "Sabun Cair", "harga": 5000},
    {"nama": "Shampoo", "harga": 12000},
    {"nama": "Minyak", "harga": 19000},
    {"nama": "Tepung Terigu", "harga": 8000},
    {"nama": "Kecap", "harga": 8000},
]

# fungsi buat Menghitung
def hitung(harga, jumlah, diskon):
    subtotal = harga * jumlah
    potongan = subtotal * diskon / 100
    total = subtotal - potongan
    return subtotal, potongan, total

st.title("🧾Kasir Sederhana - Toko Dina")
st.write("Menghitung belanja + diskon")

# inputnya
nama = st.text_input("Nama Pembeli", "Tya")

pilihan = []
for b in barang:
    pilihan.append(b["nama"])

barang_pilih = st.multiselect("Pilih Menu", pilihan)
jumlah_per_barang = {} 
for item in barang_pilih:
    jumlah_per_barang[item] = st.number_input(f"Jumlah {item}", min_value=1, step=1, key=item)
diskon = st.slider("Diskon (%)", 0, 50, 10)

member = st.checkbox("Member?")
metode = st.radio("Metode Pembayaran", ["Tunai", "QRIS", "Transfer"])

# cari harganya
harga = 0
harga = sum(b["harga"] for b in barang if b["nama"] in barang_pilih)

# cek member
if member:
    diskon = diskon + 5
    st.write("member dapet tambahan diskon 5%")
else:
    st.write("bukan member")

if diskon > 50:
    diskon = 50

subtotal, potongan, total = hitung(harga, 1,diskon)

st.write("---")
st.write("Struk untuk", nama)
for item in barang_pilih:
    harga_satuan = [b["harga"] for b in barang if b["nama"] == item][0]
    qty = jumlah_per_barang[item]
    st.write(f"{item} x {qty} = {harga_satuan * qty}")
st.write("Harga :", harga)
st.write("Subtotal :", subtotal)
st.write("Potongan :", potongan)
st.write("Bayar pake :", metode)

st.metric("Total yang Harus Dibayar", f"Rp {total:,.0f}", f"-Rp {potongan:,.0f}")
if metode == "Transfer":
    st.write("Transfer ke BCA 095-0709-8809 a.n Addina Muthia")
elif metode == "QRIS":
    st.write("Scan QRIS ini ya, kode: TOKODINA512")
    st.image("qristokodina.jpeg", width=250)
else:
    st.write("Bayar tunai di kasir ya")

st.bar_chart({"Subtotal": [subtotal], "Total Setelah Diskon": [total]})

if total >= 50000:
    st.success("Belanja diatas 50.000, terimakasih sudah borong!🎉")
else:
    st.warning("belanja dibawah 50.000, ayo belanja lagi agar dapat diskon!")
