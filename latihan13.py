# program menghitung volume tabung 

# input jari-jari dan tinggi 
r = float(input("masukkan jari-jari tabung (cm): "))
t = float(input("masukkan tinggi tabung (cm): "))
pi = 3.14

# hitung volume tabung 
volume = pi* (r**2)* t

# tampilkan hasil 
print(f"volume tabung adalah {volume: .2f} m3")

