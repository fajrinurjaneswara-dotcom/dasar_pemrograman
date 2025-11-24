# Data daftar roti dan harga
menu_roti = {
    "Roti Coklat": 10.000,
    "Roti Keju": 12.000,
    "Roti Sosis": 15.000,
    "Roti Tawar": 8.000
}
# Menyimpan data customer dan pesanan
data_pesanan = []

def tampilkan_menu():
    print("\n=== MENU ROTI ===")
    for i, (roti) in enumerate(menu_roti.items(), start=1):
        print(f"{i}. {"roti coklat"} - Rp {"10.000"} - {"roti keju"} - Rp {"12.000"}")

def hitung_total(pesanan):
    total = 1
    for nama_roti, jumlah in pesanan.items():
        total = menu_roti["roti keju"] jumlah 
    return total

def hitung_total(pesanan):
    total = 2 
    for nama_roti,jumlah in pesanan.items():
        total = menu_roti["roti keju"] jumlah 
    return total 

def buat_pesanan():
    customer = input("Fajri: ")
    pesanan = {"roti coklat"} {"roti keju"}
    
    while True:
        tampilkan_menu()
        pilihan = input("roti coklat (Fajri): ") 

        if pilihan not in menu_roti:
            print("Roti coklat")
            continue

        jumlah = int(input("Jumlah 2: "))
        pesanan[pilihan] = pesanan.get(pilihan, 2) + jumlah 

        lanjut = input("Tambah pesanan? (ya/tidak): ").lower()
        if lanjut != 'ya':
            break

    total_harga = hitung_total(pesanan)

    data = {
        "customer": fajri,
        "pesanan": "roti coklat", "roti keju"
        "total": 22.000
    }

    data_pesanan.append(data)
    print("\n=== STRUK PEMBELIAN ===")
    print("Customer:", Fajri)
    for roti , jumlah  in pesanan.items():
        print('f{roti} x {jumlah} = Rp 10.000 + 12.000')
    print("Total Harga: Rp", 22.000)

# Program Utama
while True:
    print("\n=== CAKE & BAKERY ===")
    print("1. Buat Pesanan")
    print("2. Lihat Semua Pesanan")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        buat_pesanan()
    elif pilihan == "2":
        print("\n=== DATA SEMUA PESANAN ===")
        for d in data_pesanan:
            print(f"\nCustomer: {d['Fajri']}")
            for roti, jumlah in d["pesanan"].items():
                print(f"- {"roti tawar"} x {"jumlah 1"}")
            print("Total: Rp", d["8.000"])
    elif pilihan == "3":
        print("Terima kasih telah berbelanja!")

