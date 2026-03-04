from abc import ABC, abstractmethod


class BarangElektronik(ABC):
    def __init__(self, nama, stok, harga_dasar):
        self.nama = nama
        self.__stok = stok
        self.__harga_dasar = harga_dasar

  
    def get_stok(self):
        return self.__stok

  
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal menambahkan stok {self.nama}: stok tidak boleh negatif!")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    def _get_harga_dasar(self):
        return self.__harga_dasar

    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass



class Laptop(BarangElektronik):
    def __init__(self, nama, stok, harga_dasar, processor):
        super().__init__(nama, stok, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        print(f"Laptop: {self.nama} | Processor: {self.processor} | "
              f"Stok: {self.get_stok()}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = 0.10 * harga
        total = (harga + pajak) * jumlah
        print(f"Harga dasar: Rp {harga:,.0f} | Pajak(10%): Rp {pajak:,.0f}")
        print(f"Beli {jumlah} unit Laptop: Rp {total:,.0f}")
        return total


class Smartphone(BarangElektronik):
    def __init__(self, nama, stok, harga_dasar, kamera):
        super().__init__(nama, stok, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        print(f"Smartphone: {self.nama} | Kamera: {self.kamera} | "
              f"Stok: {self.get_stok()}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = 0.05 * harga
        total = (harga + pajak) * jumlah
        print(f"Harga dasar: Rp {harga:,.0f} | Pajak(5%): Rp {pajak:,.0f}")
        print(f"Beli {jumlah} unit Smartphone: Rp {total:,.0f}")
        return total



def proses_transaksi(daftar_barang):
    print("\n--- STRUK TRANSAKSI ---")
    total = 0

    for barang, jumlah in daftar_barang:
        barang.tampilkan_detail()
        total += barang.hitung_harga_total(jumlah)
        print()

    print("-------------------------")
    print(f"TOTAL TAGIHAN: Rp {total:,.0f}")
    print("-------------------------")



if __name__ == "__main__":
    print("--- SETUP DATA ---")

   
    laptop = Laptop("ROG Zephyrus", 10, 20000000, "Intel i7")
    hp = Smartphone("iPhone 13", 20, 15000000, "12MP")

    
    laptop.tambah_stok(-5)

 
    keranjang = [
        (laptop, 2),
        (hp, 1)
    ]

    proses_transaksi(keranjang)