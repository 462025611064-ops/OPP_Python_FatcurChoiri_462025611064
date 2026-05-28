class Karyawan :
    """
    kelas A (Grandparent Class)
    ini adalah puncak dari stuktur Diamond Problem.
    """
    def __init__(self, nama, id_karyawan, **kwargs):
        self.nama = nama
        self.id_karyawan = id_karyawan
        print(f"-> Inisialisasi Base Class Karyawan untuk: {self.nama}")

    def tampilkan_info(self):
        print(f"ID Karyawan: {self.id_karyawan}")
        print(f"Nama       : {self.nama}")

class Developer(Karyawan):
    """
    Kelas B (Perent Class 1)
    Mewarisi dari Karyawan.
    """
    def __init__(self,bahasa_pemrograman, **kwargs):
        super().__init__(**kwargs)
        self.bahasa_pemrograman = bahasa_pemrograman
        print(f"-> Inisialisasi Class Developer (Keahlian: {self.bahasa_pemrograman}")

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Keahlian  :Developer{self.bahasa_pemrograman}")

class Manager(Karyawan):
    """
    Kelas C (Parent Class 2)
    Mewarisi dari Karyawan.
    """
    def __init__(self, departemen, **kwargs):
        # super() di sini akan meneruskan ke Karyawan
        super().__init__(**kwargs)
        self.departemen = departemen
        print(f"-> Inisialisasi Class Manager (Departemen: {self.departemen})")

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Jabatan    : Manager {self.departemen}")

class TeamLead(Developer, Manager):
    """
    Kelas D (Child Class) - Kasus Multiple Inheritance
    TeamLead mewarisi dari Developer (B) dan Manager (C).
    Inilah yang membentuk Diamond Problem.
    """
    def __init__(self, nama, id_karyawan, bahasa_pemrograman, departemen, jumlah_anggota):
        # Menggunakan super() untuk menangani inisialisasi semua parent class secara otomatis
        # sesuai dengan urutan MRO (Method Resolution Order)
        super().__init__(
            nama=nama, 
            id_karyawan=id_karyawan, 
            bahasa_pemrograman=bahasa_pemrograman, 
            departemen=departemen
        )
        self.jumlah_anggota = jumlah_anggota
        print(f"-> Inisialisasi Class TeamLead (Mengelola {self.jumlah_anggota} orang)")

    def tampilkan_info(self):
        print("\n=== INFORMASI TEAM LEAD (DIAMOND PROBLEM) ===")
        super().tampilkan_info()
        print(f"Tim Size   : {self.jumlah_anggota} Anggota")
        print("=============================================\n")


# --- Testing Program ---
if __name__ == "__main__":
    # Membuat objek dari kelas TeamLead (Kelas D)
    # Ini akan memicu rantai inisialisasi ke atas (B, C, dan A)
    leader = TeamLead(
        nama="Budi Santoso", 
        id_karyawan="DEV-001", 
        bahasa_pemrograman="Python", 
        departemen="IT Infrastructure", 
        jumlah_anggota=5
    )

    # Menampilkan informasi lengkap
    leader.tampilkan_info()

    # Menampilkan Method Resolution Order (MRO)
    # Ini membuktikan bagaimana Python menyelesaikan urutan pewarisan
    print("Urutan MRO (Method Resolution Order) untuk TeamLead:")
    for i, cls in enumerate(TeamLead.__mro__, 1):
        print(f"{i}. {cls.__name__}")