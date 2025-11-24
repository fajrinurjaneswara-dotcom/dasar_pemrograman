def deteksi_penyakit_jantung(gejala):
    gejala = [g.lower () for g in gejala]

    if'nyeri dada'in gejala and 'sesak nafas'in gejala and 'mudah lelah'in gejala:
        return 'kemungkinan : penyakit jantung koroner'
    elif'sesak nafas'in gejala and 'bengkak di kaki'in gejala and 'penurunan stamina'in gejala:
        return 'kemungkinan : gagal jantung'
    elif'detak jantung tidak normal'in gejala and 'terlalu cepat'in gejala and  'tidak teratur'in gejala:
        return 'kemungkinan : aritmia gangguan irama jantung'
    elif'katup jantung tidak berfungsi dengan baik'in gejala and 'tidak menutup dengan sempurna' in gejala and 'membuka dengan sempurna' in gejala:
        return 'kemungkinan : penyakit katup jantung'
    else :
        return 'gejala tidak dikenali.silakan konsultasi ke dokter.'

    
    
# Contoh penggunaan
if __name__ =='__main__':
    print("=== Sistem Deteksi Penyakit jantung ===")
    input_gejala = input("Masukkan gejala (pisahkan dengan koma): ")
    daftar_gejala = [g.strip() for g in input_gejala.split(',')]
    hasil = deteksi_penyakit_jantung(daftar_gejala)
    print("\nHasil Diagnosa:")
    print(hasil)
