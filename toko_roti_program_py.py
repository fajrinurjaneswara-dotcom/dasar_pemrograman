print("\n=== TOKO ROTI MANIS ===")

# Input data pelanggan
nama = input("Masukkan nama pelanggan : ")
tanggal = input("Masukkan tanggal beli   : ")

# Daftar roti
print("\n=== DAFTAR ROTI ===")
print("1. Roti Coklat      - Rp 8.000")
print("2. Roti Keju        - Rp 10.000")
print("3. Roti Sosis       - Rp 12.000")
print("4. Donat Gula       - Rp 5.000")
print("5. Croissant        - Rp 15.000")

pilihan = input("\nMasukkan nomor pilihan roti: ")

# Harga sesuai pilihan
if pilihan == "1":
    nama_roti = "Roti Coklat"
    harga = 8000
elif pilihan == "2":
    nama_roti = "Roti Keju"
    harga = 10000
elif pilihan == "3":
    nama_roti = "Roti Sosis"
    harga = 12000
elif pilihan == "4":
    nama_roti = "Donat Gula"
    harga = 5000
elif pilihan == "5":
    nama_roti = "Croissant"
    harga = 15000
else:
    print("Pilihan tidak ditemukan!")
    exit()

# Jumlah pembelian
jumlah = int(input("Masukkan jumlah pembelian: "))

# Hitung total harga
total = harga * jumlah

# ================= STRUK PEMBELIAN =================
print("\n\n================= STRUK PEMBELIAN =================")
print("             TOKO ROTI MANIS BAHAGIA")
print("----------------------------------------------------")
print(f"Nama Pembeli     : {nama}")
print(f"Tanggal Pembelian: {tanggal}")
print("----------------------------------------------------")
print(f"Nama Roti        : {nama_roti}")
print(f"Harga Satuan     : Rp {harga:,}")
print(f"Jumlah           : {jumlah}")
print("----------------------------------------------------")
print(f"TOTAL BAYAR      : Rp {total:,}")
print("====================================================")
print("             TERIMA KASIH SUDAH BELANJA!")
print("====================================================")