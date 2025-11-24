def deteksi_penyakit(gejala):
    gejala = [g.lower() for g in gejala]

    if 'demam' in gejala and 'batuk' in gejala and 'sesak napas' in gejala:
        return 'Kemungkinan: COVID-19 atau infeksi saluran pernapasan akut'
    elif 'demam' in gejala and 'sakit kepala' in gejala and 'nyeri otot' in gejala:
        return 'Kemungkinan: Demam Berdarah Dengue (DBD)'
    elif 'mual' in gejala and 'muntah' in gejala and 'diare' in gejala:
        return 'Kemungkinan: Keracunan makanan atau infeksi saluran cerna'
    elif 'gatal' in gejala and 'ruam' in gejala:
        return 'Kemungkinan: Alergi kulit atau dermatitis'
    elif 'sakit tenggorokan' in gejala and 'batuk' in gejala:
        return 'Kemungkinan: Flu biasa atau radang tenggorokan'
    else:
        return 'Gejala tidak dikenali. Silakan konsultasi ke dokter.'

# Contoh penggunaan
if __name__ == '__main__':
    print("=== Sistem Deteksi Penyakit Sederhana ===")
    input_gejala = input("Masukkan gejala (pisahkan dengan koma): ")
    daftar_gejala = [g.strip() for g in input_gejala.split(',')]
    hasil = deteksi_penyakit(daftar_gejala)
    print("\nHasil Diagnosa:")
    print(hasil)