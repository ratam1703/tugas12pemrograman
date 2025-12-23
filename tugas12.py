def produk_ada(id_produk):
    # Contoh data produk yang ada di sistem
    daftar_produk = ["P001", "P002", "P003"]
    return id_produk in daftar_produk


def simpan_transaksi(id_produk, jumlah, harga, total):
    # Simulasi penyimpanan data
    print("Transaksi disimpan ke database")
    print(f"ID Produk   : {id_produk}")
    print(f"Jumlah Beli : {jumlah}")
    print(f"Harga       : {harga}")
    print(f"Total       : {total}")


# Input data transaksi
id_produk = input("Masukkan ID Produk: ")
jumlah_beli = int(input("Masukkan jumlah beli: "))
harga_satuan = int(input("Masukkan harga satuan: "))

# Validasi data (fail safely)
if not produk_ada(id_produk):
    print("Error: Produk tidak ditemukan")
elif jumlah_beli <= 0:
    print("Error: Jumlah beli harus lebih dari 0")
elif harga_satuan < 0:
    print("Error: Harga tidak boleh negatif")
else:
    total = jumlah_beli * harga_satuan
    simpan_transaksi(id_produk, jumlah_beli, harga_satuan, total)
    print("Transaksi berhasil")
