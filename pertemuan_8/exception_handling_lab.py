class SaldoMinimalError(Exception):
    """Exception yang dipicu ketika penarikan melebihi saldo yang tersedia."""

    def __init__(self, message="Saldo tidak mencukupi untuk melakukan penarikan."):
        self.message = message
        super().__init__(self.message)

class ATMTabungan:
    def __init__(self, nama_pemilik, saldo_awal):
        self.nama_pemilik = nama_pemilik
        self.saldo = saldo_awal

    def tarik_tunai(self, jumlah):
        print(f"\n--- Mencoba menarik dana sebesar Rp {jumlah:,} ---")

        if jumlah > self.saldo:
            raise SaldoMinimalError(f"Maaf, saldo Anda saat ini Rp {self.saldo:,}. Tidak cukup untuk menarik Rp {jumlah:,}.")
        
        self.saldo -= jumlah
        print(f"Penarikan berhasil! Penarikan sebesar Rp {jumlah:,} sukses.")
        print(f"Sisa saldo Anda: Rp {self.saldo:,}")

if __name__ == "__main__":
    akun_saya = ATMTabungan(nama_pemilik="bigbos", saldo_awal=2000000)

    try:
        akun_saya.tarik_tunai(50000)  # Mencoba menarik lebih dari saldo
    except SaldoMinimalError as error:
        print(f"Terjadi kesalahan: {error}")
    finally:
        print("Transaksi selesai. Terima kasih telah menggunakan layanan kami.")

        print("-"*50)
    try:
        akun_saya.tarik_tunai(1500000)  # Mencoba menarik lebih dari saldo
    except SaldoMinimalError as error:
        print(f"Terjadi kesalahan: {error}")
    finally:
        print("Transaksi selesai. Terima kasih telah menggunakan layanan kami.")

    try:
        akun_saya.tarik_tunai(500000)  # Mencoba menarik lebih dari saldo
    except SaldoMinimalError as error:
        print(f"Terjadi kesalahan: {error}")
    finally:
        print("Transaksi selesai. Terima kasih telah menggunakan layanan kami.")
