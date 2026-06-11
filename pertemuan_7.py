
class AlatPembayaran:

    def proses_bayar(self, total_harga):
        # Biarkan kosong atau cetak error/warning ringan
        print("Sistem Error: Metode pembayaran belum dipilih secara spesifik.")

class KartuKredit(AlatPembayaran):

    def proses_bayar(self, total_harga):
        # Kartu kredit biasanya ada biaya penanganan/admin flat
        biaya_admin = 5000
        total_akhir = total_harga + biaya_admin

        print("=== Transaksi Kartu Kredit ===")
        print(f"Nominal Belanja : Rp {total_harga:,}")
        print(f"Biaya Admin     : Rp {biaya_admin:,}")
        print(f"Total Tagihan   : Rp {total_akhir:,}")
        print("Status          : Sukses Dibayar!\n")

class EWallet(AlatPembayaran):

    def proses_bayar(self, total_harga):
        # E-wallet biasanya ada cashback atau diskon persentase
        diskon = int(total_harga * 0.1)  # Diskon 10%
        total_akhir = total_harga - diskon

        print("=== Transaksi E-Wallet ===")
        print(f"Nominal Belanja : Rp {total_harga:,}")
        print(f"Diskon Promo    : Rp {diskon:,}")
        print(f"Saldo Terpotong : Rp {total_akhir:,}")
        print("Status          : Berhasil (Saldo Berkurang)\n")


class QrisQR:

    # Kelas ini sengaja gak pakai (AlatPembayaran) tapi punya nama fungsi yang sama
    def proses_bayar(self, total_harga):
        print("=== Transaksi QRIS ===")
        print(f"Silahkan scan barcode senilai: Rp {total_harga:,}")
        print("Status          : Menunggu pembayaran...\n")


def konfirmasi_pembayaran(media_bayar, nominal):
    # Fungsi ini gak peduli tipenya apa, yang penting punya fungsi 'proses_bayar'
    media_bayar.proses_bayar(nominal)

if __name__ == "__main__":
    print("--- TESTING SISTEM KASIR MULTI-PLATFORM ---\n")
    kartu_mandiri = KartuKredit()
    gopay = EWallet()
    dana_qris = QrisQR()
    
    konfirmasi_pembayaran(kartu_mandiri, 250000)
    konfirmasi_pembayaran(gopay, 75000)
    konfirmasi_pembayaran(dana_qris, 50000)