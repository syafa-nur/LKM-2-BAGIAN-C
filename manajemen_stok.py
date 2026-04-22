# Class untuk manajemen stok gudang
class Barang:
    def __init__(self, nama, stok):
        self.nama = nama      # atribut 1
        self.stok = stok      # atribut 2

    # method untuk menambah stok
    def tambah_stok(self, jumlah):
        self.stok += jumlah
        return f"Stok {self.nama} bertambah {jumlah}. Total: {self.stok}"

    # method untuk mengurangi stok
    def kurangi_stok(self, jumlah):
        if jumlah > self.stok:
            return f"Stok {self.nama} tidak cukup!"
        else:
            self.stok -= jumlah
            return f"Stok {self.nama} berkurang {jumlah}. Sisa: {self.stok}"


# Membuat object (minimal 2)
barang1 = Barang("Beras", 50)
barang2 = Barang("Gula", 30)

# Output awal
print(f"{barang1.nama} memiliki stok awal: {barang1.stok}")
print(f"{barang2.nama} memiliki stok awal: {barang2.stok}")

# Proses tambah & kurangi stok
print(barang1.tambah_stok(20))
print(barang2.kurangi_stok(10))

# Output akhir
print(f"Stok akhir {barang1.nama}: {barang1.stok}")
print(f"Stok akhir {barang2.nama}: {barang2.stok}")