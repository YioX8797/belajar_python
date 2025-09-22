# Contoh Dictionary

# Membuat dictionary
mahasiswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika"
}

# Akses nilai
print("Nama:", mahasiswa["nama"])
print("Umur:", mahasiswa["umur"])

# Ubah nilai
mahasiswa["umur"] = 21
print("Setelah umur diubah:", mahasiswa)

# Tambah key baru
mahasiswa["angkatan"] = 2022
print("Setelah tambah angkatan:", mahasiswa)