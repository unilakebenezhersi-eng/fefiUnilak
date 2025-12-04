# main.py

from tampil import tampilkan_data
from data import tambah_mahasiswa

while True:
    print("\nSISTEM PENGELOLAAN NILAI MAHASISWA")
    print("1. Tampilkan Data Nilai")
    print("2. Tambah Mahasiswa")
    print("3. Keluar")
    
    pilih = input("Pilih menu: ")

    if pilih == "1":
        tampilkan_data()
    elif pilih == "2":
        nama = input("Masukkan nama mahasiswa: ")
        nilai = list(map(int, input("Masukkan nilai (pisahkan dengan spasi): ").split()))
        tambah_mahasiswa(nama, nilai)
    elif pilih == "3":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!")