#program toko roti 
menu_roti = {
    "Roti Tawar": 15.000,
    "Roti Manis": 20.000,
    "Crocodile": 25.000,
    "Donat": 18.000
}
# Fungsi untuk menghitung data pembelian 
def hitung_pembelian():
    total_pendapatan = 0
    laporan = []
    
    print("=== Input data pembelian ===")
    for nama_roti, harga in menu_roti.items():
        jumlah = int(input(f"Berapa {nama_roti} yang di beli? "))
        pendapatan_item = jumlah * harga
        total_pendapatan += pendapatan_item
        laporan.append(f"{nama_roti}: {jumlah} pcs - Rp{penjualan_item}")
    
    # Tampilkan laporan
    print("\n=== Laporan Pembelian ===")
    for item in laporan:
        print(item)
    print(f"Total Pendapatan: Rp{total_pendapatan}")
    print("Penjualan selesai!")
# Jalankan program
if __name__ == "__main__":
    hitung_penjualan()

