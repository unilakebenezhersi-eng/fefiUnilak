# data.py

mahasiswa = [
    {"nama": "Andi", "nilai": [80, 75, 90]},
    {"nama": "Budi", "nilai": [65, 70, 60]},
    {"nama": "Citra", "nilai": [90, 85, 88]}
]

def tambah_mahasiswa(nama, nilai):
    mahasiswa.append({"nama": nama, "nilai": nilai})
    print(f"Mahasiswa {nama} berhasil ditambahkan!")