
class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim
        self.nama = nama
        self._semester = semester
        self.__ipk = ipk

    # Getter Semester
    def get_semester(self):
        return self._semester

    # Setter Semester
    def set_semester(self, semester):
        self._semester = semester

    # Getter IPK
    def get_ipk(self):
        return self.__ipk

    # Setter IPK
    def set_ipk(self, ipk):
        self.__ipk = ipk


# Membuat dua objek mahasiswa
m1 = Mahasiswa("23001", "Budi", 2, 3.50)
m2 = Mahasiswa("23002", "Siti", 4, 3.75)

# Menampilkan data awal
print("=== DATA MAHASISWA AWAL ===")

print("\nMahasiswa 1")
print("NIM:", m1.nim)
print("Nama:", m1.nama)
print("Semester:", m1.get_semester())
print("IPK:", m1.get_ipk())

print("\nMahasiswa 2")
print("NIM:", m2.nim)
print("Nama:", m2.nama)
print("Semester:", m2.get_semester())
print("IPK:", m2.get_ipk())

# Mengubah semester dan IPK
m1.set_semester(3)
m1.set_ipk(3.85)

m2.set_semester(5)
m2.set_ipk(3.95)

# Menampilkan data setelah perubahan
print("\n=== DATA SETELAH DIUBAH ===")

print("\nMahasiswa 1")
print("NIM:", m1.nim)
print("Nama:", m1.nama)
print("Semester:", m1.get_semester())
print("IPK:", m1.get_ipk())

print("\nMahasiswa 2")
print("NIM:", m2.nim)
print("Nama:", m2.nama)
print("Semester:", m2.get_semester())
print("IPK:", m2.get_ipk())
