from abc import ABC, abstractmethod



class Pesanan(ABC):
    def __init__(self, id_pesanan, nama_pemesan, jumlah_pcs):
        self.__id_pesanan = id_pesanan         
        self.__nama_pemesan = nama_pemesan      
        self._jumlah_pcs = jumlah_pcs          
        self.status = "Pending"
        self.__total_terbayar = 0            

   
    def get_id(self):
        return self.__id_pesanan

    def get_nama(self):
        return self.__nama_pemesan

    def get_terbayar(self):
        return self.__total_terbayar

    def tambah_pembayaran(self, nominal):
        if nominal <= 0:
            return False, "Nominal harus lebih dari 0!"
        
        sisa = self.hitung_sisa_tagihan()
        if nominal > sisa:
            return False, f"Nominal kelebihan! Sisa tagihan: Rp {sisa:,.0f}"

        self.__total_terbayar += nominal
        if self.hitung_sisa_tagihan() == 0:
            self.status = "Lunas"
        else:
            self.status = "DP (Uang Muka)"
        return True, "Pembayaran berhasil dicatat."

    def hitung_sisa_tagihan(self):
        return self.hitung_total_harga() - self.__total_terbayar

    
    @abstractmethod
    def hitung_total_harga(self):
        pass



class BarangGudang:
    def __init__(self, kode, nama, stok_sistem):
        self.kode = kode
        self.nama = nama
        self.__stok_sistem = stok_sistem 

    def get_stok(self):
        return self.__stok_sistem

    def lakukan_audit(self, stok_fisik):
        selisih = stok_fisik - self.__stok_sistem
        self.__stok_sistem = stok_fisik  
        return selisih




class PesananManual(Pesanan):
    def __init__(self, id_pesanan, nama_pemesan, jumlah_pcs, jumlah_warna):
        super().__init__(id_pesanan, nama_pemesan, jumlah_pcs)
        self.jumlah_warna = jumlah_warna

    def hitung_total_harga(self):
        harga_per_pcs = 35000 + (self.jumlah_warna * 5000)
        return harga_per_pcs * self._jumlah_pcs



class PesananDigital(Pesanan):
    def __init__(self, id_pesanan, nama_pemesan, jumlah_pcs, ukuran_cetak):
        super().__init__(id_pesanan, nama_pemesan, jumlah_pcs)
        self.ukuran_cetak = ukuran_cetak

    def hitung_total_harga(self):
        biaya_cetak = 15000 if self.ukuran_cetak == "A4" else 25000
        harga_per_pcs = 35000 + biaya_cetak
        return harga_per_pcs * self._jumlah_pcs



def main():
  
    daftar_pesanan = []
    gudang = [
        BarangGudang("KN-01", "Kain Cotton Combed 30s Hitam", 50),
        BarangGudang("TN-01", "Tinta Plastisol Merah", 10),
        BarangGudang("pl-01", "kaos polo",10000)

    ]
        
        


    while True:
        print("\n==============================================")
        print("   SISTEM INTEGRASI KONVEKSI & AUDIT GUDANG   ")
        print("==============================================")
        print("[ PEMESANAN ]")
        print("  1. Tambah Pesanan Baru ")
        print("  2. Lihat Daftar Pesanan & Sisa Tagihan")
        print("  3. Input Pembayaran (DP / Pelunasan)")
        print("[ STOK GUDANG ]")
        print("  4. Lihat & Audit Stok Gudang (Stok Opname)")
        print("----------------------------------------------")
        print("  5. Keluar Program")
        print("==============================================")

        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            id_p = f"ORD-0{len(daftar_pesanan) + 1}"
            nama = input("Nama Pemesan : ")
            pcs = int(input("Jumlah (Pcs): "))
            tipe = input("Tipe Sablon (1: Manual, 2: Digital DTF): ")

            if tipe == "1":
                warna = int(input("Jumlah Warna Desain: "))
                pesanan = PesananManual(id_p, nama, pcs, warna)
            else:
                ukuran = input("Ukuran Area Cetak (A4/A3): ").upper()
                pesanan = PesananDigital(id_p, nama, pcs, ukuran)

            daftar_pesanan.append(pesanan)
            print(f"\n\ Pesanan {id_p} Berhasil Dibuat!")
            print(f"   Total Tagihan: Rp {pesanan.hitung_total_harga():,.0f}")

        
        elif pilihan == "2":
            print("\n--- DAFTAR PESANAN SIKLUS PRODUKSI ---")
            if not daftar_pesanan:
                print("Belum ada data pesanan.")
            for p in daftar_pesanan:
                print(f"[{p.get_id()}] {p.get_nama()} | Total: Rp {p.hitung_total_harga():,.0f} | Terbayar: Rp {p.get_terbayar():,.0f} | Sisa Tagihan: Rp {p.hitung_sisa_tagihan():,.0f} | Status: {p.status}")

       
        elif pilihan == "3":
            print("\n--- INPUT PEMBAYARAN PESANAN ---")
            if not daftar_pesanan:
                print("Belum ada data pesanan.")
                continue

            for i, p in enumerate(daftar_pesanan):
                print(f"{i+1}. [{p.get_id()}] {p.get_nama()} - Sisa: Rp {p.hitung_sisa_tagihan():,.0f} ({p.status})")

            pilihan_ord = int(input("Pilih nomor pesanan yang akan dibayar: ")) - 1
            pesanan_dipilih = daftar_pesanan[pilihan_ord]

            if pesanan_dipilih.hitung_sisa_tagihan() == 0:
                print("ℹ️ Pesanan ini sudah LUNAS.")
                continue

            nominal = float(input("Masukkan nominal pembayaran (Rp): "))
            sukses, pesan = pesanan_dipilih.tambah_pembayaran(nominal)

            if sukses:
                print(f"\n✅ {pesan}")
            else:
                print(f"\n❌ {pesan}")

        
        elif pilihan == "4":
            print("\n--- AUDIT STOK BARANG GUDANG ---")
            for i, item in enumerate(gudang):
                print(f"{i+1}. [{item.kode}] {item.nama} | Stok Sistem saat ini: {item.get_stok()}")
            
            pilihan_item = int(input("Pilih nomor barang yang ingin diaudit: ")) - 1
            stok_fisik = int(input("Masukkan Hasil Hitung Stok Fisik Nyata: "))
            
            item_dipilih = gudang[pilihan_item]
            selisih = item_dipilih.lakukan_audit(stok_fisik)
            
            print(f"\n✅ Audit Selesai!")
            print(f"   Selisih: {selisih} unit. Stok sistem berhasil disesuaikan menjadi {stok_fisik} unit.")

        
        elif pilihan == "5":
            print("\nTerima kasih! Program Konveksi & Audit selesai.")
            break
        else:
            print("\n Pilihan menu tidak valid!")

if __name__ == "__main__":
    main()