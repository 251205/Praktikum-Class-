# ----------------------------
# Class: LoginKasir
# ----------------------------
class LoginKasir:
    def __init__(self, username: str, password: str, nama: str, kode: str):
        self.username = username
        self.password = password
        self.nama = nama
        self.kode = kode

    def cekLogin(self):
        pass

# ----------------------------
# Class: HitungPembayaran
# ----------------------------
class HitungPembayaran:
    def __init__(self, nama: str, id: str, nomor: str, tanggal: str, jumlahBarang: int, totalHarga: float):
        self.nama = nama
        self.id = id
        self.nomor = nomor
        self.tanggal = tanggal
        self.jumlahBarang = jumlahBarang
        self.totalHarga = totalHarga

    def setPembayaran(self):
        pass

    def getPembayaran(self):
        pass

    def hitungTotalHarga(self):
        pass

    def cetakPembayaran(self):
        pass

# ----------------------------
# Class: PembayaranTunai
# ----------------------------
class PembayaranTunai:
    def __init__(self):
        pass

    def hitungTotalHarga(self):
        pass

# ----------------------------
# Class: PembayaranByCard
# ----------------------------
class PembayaranByCard:
    def __init__(self):
        pass

    def hitungTotalHarga(self):
        pass

# ----------------------------
# Class: CetakStruk
# ----------------------------
class CetakStruk:
    def __init__(self):
        pass

    def cetakStruk(self):
        pass

# ----------------------------
# Class: TabelPembayaran
# ----------------------------
class TabelPembayaran:
    def __init__(self, id: str, nama: str, jumlah: int, harga: float, tanggal: str):
        self.id = id
        self.nama = nama
        self.jumlah = jumlah
        self.harga = harga
        self.tanggal = tanggal

    def setTabel(self):
        pass

    def getTabel(self):
        pass

    def getTotalHarga(self):
        pass

# ----------------------------
# Class: TabelPembayaranByCard
# ----------------------------
class TabelPembayaranByCard:
    def __init__(self, idCard: str, nama: str, jumlah: int, harga: float, tanggal: str):
        self.idCard = idCard
        self.nama = nama
        self.jumlah = jumlah
        self.harga = harga
        self.tanggal = tanggal

    def setTabel(self):
        pass

    def getTabel(self):
        pass

    def getTotalHarga(self):
        pass

# ----------------------------
# Class: TombolStruk
# ----------------------------
class TombolStruk:
    def __init__(self, noStruk: str, waktu: str, totalHarga: float):
        self.noStruk = noStruk
        self.waktu = waktu
        self.totalHarga = totalHarga

# ----------------------------
# Class: KoneksiDatabase
# ----------------------------
class KoneksiDatabase:
    def __init__(self, host: str, username: str, password: str, dbName: str):
        self.host = host
        self.username = username
        self.password = password
        self.dbName = dbName

    def setKoneksi(self):
        pass

    def getKoneksi(self):
        pass

    def simpan(self):
        pass

    def update(self):
        pass

    def delete(self):
        pass

    def select(self):
        pass

# ----------------------------
# Main Program (buat semua objek)
# ----------------------------
def main():
    login = LoginKasir("kasir1", "1234", "Budi", "KSR01")
    pembayaran = HitungPembayaran("Budi", "001", "0812", "2025-09-17", 5, 0.0)
    tunai = PembayaranTunai()
    card = PembayaranByCard()
    struk = CetakStruk()
    tabel = TabelPembayaran("001", "Budi", 3, 10000, "2025-09-17")
    tabelCard = TabelPembayaranByCard("C001", "Budi", 2, 50000, "2025-09-17")
    tombol = TombolStruk("STR123", "10:00", 150000)
    koneksi = KoneksiDatabase("localhost", "root", "", "db_kasir")

if __name__ == "__main__":
    main()
