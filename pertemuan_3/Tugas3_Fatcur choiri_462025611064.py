class Karyawan:
    def __init__(self,nama,posisi,gaji_pokok):
        self.nama = nama
        self.posisi = posisi
        self.gaji_pokok = gaji_pokok



    def tampilkan_profil(self):
        print(f"Nama   :{self.nama}")
        print(f"posisi :{self.posisi}")
        print(f"Gaji   :Rp{self.gaji_pokok:,}")

    def hitung_bonus(self, persentase):
        bonus = self.gaji_pokok * (persentase / 100)
        total_gaji = self.gaji_pokok + bonus
        return total_gaji
     
    @staticmethod
    def validasi_nik(nik):
        if nik.isdigit() and len(nik) == 12:
            return True
        else:
            return False
    
karyawan1=Karyawan("choiri", "staff", 10000000)
karyawan1.tampilkan_profil()
print(f"total gaji: {karyawan1.hitung_bonus(10)}")

print(f"validasi_nik: {Karyawan.validasi_nik('462025611064')}")

karyawan2=Karyawan("fatcur", "menejer",15000000)
karyawan2.tampilkan_profil()
print(f"total gaji: {karyawan2.hitung_bonus(20)}")
print(f"validasi_nik:{Karyawan.validasi_nik('pagi 45')}")