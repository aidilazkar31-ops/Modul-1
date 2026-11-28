class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor dengan default ipk=0.0
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def perkenalan_diri(self):
        return (
            f"Halo, nama saya {self.nama} (NIM: {self.nim}), "
            f"jurusan {self.jurusan} di {Mahasiswa.universitas}, "
            f"dengan IPK saat ini {self.ipk:.2f}."
        )

    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            ipk_lama = self.ipk
            self.ipk = ipk_baru
            return f"IPK {self.nama} diperbarui: {ipk_lama:.2f} -> {self.ipk:.2f}"
        return f"IPK tidak valid ({ipk_baru}). Masukkan nilai antara 0.00 sampai 4.00."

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
            return "Belum Memenuhi Syarat Kelulusan"


# Instansiasi 3 object mahasiswa dengan data berbeda
mhs1 = Mahasiswa("Ahmad Fauzi", "23101101", "Teknik Informatika", 3.75)
mhs2 = Mahasiswa("Nadia Putri", "23101102", "Teknik Informatika", 3.15)
mhs3 = Mahasiswa("Reza Pratama", "23101103", "Teknik Informatika")  # ipk default 0.0

daftar_mahasiswa = [mhs1, mhs2, mhs3]

print("=== Demonstrasi Method perkenalan_diri() dan predikat_kelulusan() ===")
for mhs in daftar_mahasiswa:
    print(mhs.perkenalan_diri())
    print(f"Predikat Kelulusan: {mhs.predikat_kelulusan()}\n")

print("=== Demonstrasi update_ipk() ===")
print(mhs3.update_ipk(2.65))
print(f"Status terbaru {mhs3.nama}: IPK {mhs3.ipk:.2f} | Predikat: {mhs3.predikat_kelulusan()}")

print(mhs2.update_ipk(3.55))
print(f"Status terbaru {mhs2.nama}: IPK {mhs2.ipk:.2f} | Predikat: {mhs2.predikat_kelulusan()}")