class AbsensiKantor:
    def __init__(self, nama, id_pegawai, pin_keamanan):
        self.nama = nama
        self.__id_pegawai = id_pegawai
        self.__pin_keamanan = pin_keamanan
        self.__status_kehadiran = "Belum Hadir"

    def get_nama(self):
        return self.nama
    
    def get_id_pegawai(self, pin_input):
        if pin_input == self.__pin_keamanan:
            return self.__id_pegawai
        else:
            return "Akses Ditolak: PIN Salah"
        
    def catat_kehadiran(self, pin_input, jam_datang):
        print(f"\n~~ Absensi: {self.nama} ~~")
        if pin_input == self. __pin_keamanan:
            self.__status_kehadiran = f"Hadir (jam: {jam_datang})"
            print(f"Berhasil :) Absensi dicatat untuk {self.nama}.")
        else:
            print("Gagal!!PIN yang Anda masukkan salah. Data tidak berubah")

    def cek_status(self):
        return f"Status saat ini: {self.__status_kehadiran}"
    
pegawai1 = AbsensiKantor("parle kurniawan prengky", "kuli", "68800")
print(f"Karyawan: {pegawai1.get_nama()}")

pegawai1.catat_kehadiran("70032", "07:00")
print(pegawai1.cek_status())

pegawai1.catat_kehadiran("68800", "08:00")
print(pegawai1.cek_status())

print(f"ID pegawai: {pegawai1.get_id_pegawai('68800')}")

pegawai2 = AbsensiKantor("abdul hafiz praketeu", "obe kamar mandi", "5621")
print(f"karyawan: {pegawai2.get_nama()}")

pegawai2.catat_kehadiran("2341","07:15")
print(pegawai2.cek_status())

pegawai3 = AbsensiKantor("nabilah nur rahmadhani", "menejer","0987")
print(f"karyawan: {pegawai3.get_nama()}")

pegawai3.catat_kehadiran("0987", "07:00")
print(pegawai3.cek_status())