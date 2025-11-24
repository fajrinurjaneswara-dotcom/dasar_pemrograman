pendapatan = input("masukan pendapatan: ")
biaya = input("masukan biaya: ")
jumlah_karyawan = input("masukan jumlah_karyawan: ") 
if int(pendapatan) > int (biaya) and int (jumlah_karyawan) < 100 :
	print("perusahaan menghasilkan laba dan jumlah karyawan kurang dari 100.")
elif int(pendapatan) > int (biaya) or int (jumlah_karyawan) < 100:
	print("perusahaan menghasilkan laba atau jumlah karyawan kurang dari 100.")
else:
	print("perusahaan tidak menghasilkan laba dan jumlah karyawan 100 atau lebih.")

