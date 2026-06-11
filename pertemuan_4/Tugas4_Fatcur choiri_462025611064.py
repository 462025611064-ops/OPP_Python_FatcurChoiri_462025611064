class PaketInternet:
    def __init__(self,nama,kouta_gb, harga):
        self.nama     = nama
        self.kouta_gb = kouta_gb
        self.harga    = harga
        
    def __str__(self):
        return f"paket {self.nama}: {self.kouta_gb} GB| Harga: Rp{self.harga:,}"
    
    def __eq__(self, other):
        return self.kouta_gb == other.kouta_gb
        
    def __lt__(self, other):
        return self.kouta_gb < other.kouta_gb
    
    def __gt__(self, other):
        return self.kouta_gb > other.kouta_gb
    

paket_hemat = PaketInternet("unlimeted",100,60000)
paket_promo = PaketInternet("pro work",60,100000)
paket_sosmed= PaketInternet("sosmed seru",10,30000) 

print("pilih paker internet")
print(paket_hemat)
print(paket_promo)
print(paket_sosmed)

print("\n Perbandingan Kouta")

print(f"apakah kouta {paket_promo.nama} . {paket_hemat.nama}? {paket_promo > paket_hemat}")

print(f"apakah kouta {paket_hemat.nama}< {paket_promo.nama}? {paket_hemat < paket_promo}")

print(f"apakah kouta {paket_hemat.nama}sama dengan {paket_sosmed.nama}? {paket_hemat == paket_sosmed}")


if paket_promo > paket_hemat:
    print(f"\nsaran: pilih {paket_promo.nama} jika anda butuh koneksi lebih lama !")