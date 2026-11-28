class Kendaraan:
    # Class attribute (berlaku untuk semua object dari class Kendaraan)
    bahan_bakar = "Bensin"

    # Constructor untuk inisialisasi instance attributes
    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"Kendaraan {self.merk} warna {self.warna} keluaran tahun {self.tahun}"


# Instansiasi 2 object kendaraan
mobil1 = Kendaraan("Toyota Avanza", "Hitam", 2022)
mobil2 = Kendaraan("Honda Civic", "Putih", 2024)

# 1. Mengakses instance attribute (harus melalui object, nilainya berbeda tiap object)
print("=== Akses Instance Attribute ===")
print(mobil1.info_kendaraan())
print(f"Merk mobil 2: {mobil2.merk}, Warna: {mobil2.warna}, Tahun: {mobil2.tahun}")

# 2. Mengakses class attribute (bisa diakses langsung lewat nama Class maupun lewat object)
print("\n=== Akses Class Attribute ===")
print(f"Akses via Class : {Kendaraan.bahan_bakar}")
print(f"Akses via mobil1: {mobil1.bahan_bakar}")
print(f"Akses via mobil2: {mobil2.bahan_bakar}")

# 3. Demonstrasi perubahan class attribute via Class (berdampak ke semua object)
Kendaraan.bahan_bakar = "Pertamax"
print("\n=== Setelah Class Attribute Diubah via Class ===")
print(f"Bahan bakar mobil 1: {mobil1.bahan_bakar}")
print(f"Bahan bakar mobil 2: {mobil2.bahan_bakar}")