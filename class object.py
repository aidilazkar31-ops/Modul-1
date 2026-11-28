class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) sedang mengajar mata kuliah {mata_kuliah}."


# Instansiasi 2 object dosen
dosen1 = Dosen("Dr. Andi Wijaya", "11223344")
dosen2 = Dosen("Rina Kusuma, M.Kom.", "44332211")

# Memanggil method ajar_mata_kuliah()
print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Struktur Data dan Algoritma"))