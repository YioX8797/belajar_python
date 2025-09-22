# Contoh kombinasi List & Dictionary

# List berisi dictionary
produk = [
    {"nama_barang": "Buku", "harga": 15000, "jumlah": 2},
    {"nama_barang": "Pulpen", "harga": 5000, "jumlah": 5}
]

# Cetak semua produk
for item in produk:
    print(f"{item['nama_barang']} - Harga: {item['harga']} - Jumlah: {item['jumlah']}")