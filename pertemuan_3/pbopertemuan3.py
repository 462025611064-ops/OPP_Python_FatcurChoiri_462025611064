class restoran :
    pesanan :''
    nama :''

    @staticmethod
    def ruangan():
        print(f"restoran memiliki menu yang lengkap")
    def pesanan(self):
        print(f"pelanggan memesan {self.pesanan} atas nama{self.nama}")
    def tempat(self, lokasi):
        print(f"pelanggan atas nama{self.nama} berada di{lokasi}")

restoran = restoran()
restoran.pesanan = 'nasi goreng mawut'
restoran.nama = 'fatimah'
restoran.tempat = 'lantai 1'
restoran.ruangan()

