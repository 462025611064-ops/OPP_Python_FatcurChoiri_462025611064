class bank:
    nama = ''
    umur = 18

    def cek_umur(self):
        print(f'halo {self.nama},umur anda sekarang adalah {self.umur}')

    def __init__(self,nama='',umur=18):
        if umur < 18:
            raise valueError('umur tidak boleh di bawah 18')
        self.nama = nama
        self.umur = umur
        print(f'objek berhasil dibuat')

    def __str__(self):
        return f'hasil dari me'