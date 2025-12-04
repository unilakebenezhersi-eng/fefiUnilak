# tampil.py

from hitung import rata_rata, grade
from data import mahasiswa

def tampilkan_data():
    print("\nDaftar Nilai Mahasiswa")
    print("-" * 40)
    for m in mahasiswa:
        akhir = rata_rata(m["nilai"])
        g = grade(akhir)
        print(f"{m['nama']} | Rata-rata: {akhir:.2f} | Grade: {g}")