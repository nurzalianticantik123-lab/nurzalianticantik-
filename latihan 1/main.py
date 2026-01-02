from utils import nilai_terbesar, nilai_terkecil

# Input beberapa nilai
nilai = input("Masukkan Beberapa Nilai: ")

# Ubah input menjadi list integer
data_nilai = list(map(int, nilai.split()))

# Panggil fungsi dari utils
terbesar = nilai_terbesar(data_nilai)
terkecil = nilai_terkecil(data_nilai)

# Tampilkan hasil
print("Nilai Terbesar:", terbesar)
print("Nilai Terkecil:", terkecil)
