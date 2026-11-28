class Mahasiswa:
  # 2b. Class attribute
  universitas = "STITEK Bontang"

  # 3a. Constructor (__init__) dengan default ipk=0.0
  def __init__(self, nama, nim, jurusan, ipk=0.0):
    # 2a. Instance attributes
    self.nama = nama
    self.nim = nim
    self.jurusan = jurusan
    self.ipk = ipk

  # 3b. Method perkenalan diri
  def perkenalan_diri(self):
    print(f"Halo, nama saya {self.nama} (NIM: {self.nim}).")
    print(f"Saya dari jurusan {self.jurusan} di {self.universitas}.")
    print(f"IPK saat ini: {self.ipk} | Predikat: {self.predikat_kelulusan()}")
    print("-" * 55)

  # 3c. Method untuk memperbarui nilai IPK
  def update_ipk(self, ipk_baru):
    if 0.0 <= ipk_baru <= 4.0:
      self.ipk = ipk_baru
      print(f"[INFO] IPK {self.nama} berhasil diperbarui menjadi {self.ipk}.")
    else:
      print("[ERROR] Nilai IPK harus berada di antara 0.0 hingga 4.0.")

  # 3d. Method untuk menentukan predikat kelulusan
  def predikat_kelulusan(self):
    if self.ipk >= 3.5:
      return "Cum Laude"
    elif self.ipk >= 3.0:
      return "Sangat Memuaskan"
    elif self.ipk >= 2.5:
      return "Memuaskan"
    elif self.ipk >= 2.0:
      return "Lulus"
    else:
      return "Tidak Lulus"


# ==========================================================
# 4. INSTANSIASI & DEMONSTRASI METHOD
# ==========================================================

# 4a. Membuat 3 object mahasiswa dengan data berbeda
# Objek 1 menggunakan default parameter IPK (0.0)
mhs1 = Mahasiswa("Andi Pratama", "202401001", "Teknik Informatika")
# Objek 2 dan 3 langsung mengisi nilai IPK
mhs2 = Mahasiswa("Siti Rahmawati", "202401002", "Sistem Informasi", 3.65)
mhs3 = Mahasiswa("Budi Santoso", "202401003", "Teknik Elektro", 2.80)

# 4b. Mendemonstrasikan semua method yang ada
print("=== DATA AWAL MAHASISWA ===")
mhs1.perkenalan_diri()
mhs2.perkenalan_diri()
mhs3.perkenalan_diri()

print("\n=== PEMBARUAN DATA IPK ===")
# Memperbarui IPK mhs1 (dari 0.0 menjadi 3.25) dan mhs3 (dari 2.80 menjadi 3.55)
mhs1.update_ipk(3.25)
mhs3.update_ipk(3.55)

print("\n=== DATA SETELAH UPDATE IPK ===")
mhs1.perkenalan_diri()
mhs2.perkenalan_diri()
mhs3.perkenalan_diri()