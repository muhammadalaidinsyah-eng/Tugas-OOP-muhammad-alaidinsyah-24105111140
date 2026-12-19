from abc import ABC, abstractmethod


# Parent class: menerapkan encapsulation melalui atribut private.
class Produk(ABC):
    def __init__(self, kode, nama, harga):
        self.__kode = kode
        self.__nama = nama
        self.__harga = harga

    @property
    def kode(self):
        return self.__kode

    @property
    def nama(self):
        return self.__nama

    @property
    def harga(self):
        return self.__harga

    @abstractmethod
    def tampilkan_info(self):
        pass


# Inheritance: ProdukMakanan mewarisi class Produk.
class ProdukMakanan(Produk):
    def tampilkan_info(self):
        return f"{self.nama} (Makanan) - Rp{self.harga:,}".replace(",", ".")


# Inheritance: ProdukMinuman mewarisi class Produk.
class ProdukMinuman(Produk):
    def tampilkan_info(self):
        return f"{self.nama} (Minuman) - Rp{self.harga:,}".replace(",", ".")


class Kasir:
    def __init__(self, nama_toko):
        self.nama_toko = nama_toko
        self.daftar_produk = [
            ProdukMakanan("P01", "Roti Bakar", 12000),
            ProdukMakanan("P02", "Nasi Goreng", 15000),
            ProdukMakanan("P03", "Kentang Goreng", 10000),
            ProdukMinuman("P04", "Air Mineral", 5000),
            ProdukMinuman("P05", "Es Teh", 6000),
            ProdukMinuman("P06", "Jus Jeruk", 10000),
        ]
        self.keranjang = []

    def tampilkan_produk(self):
        print("\n========== DAFTAR PRODUK ==========")
        for produk in self.daftar_produk:
            # Polymorphism: method yang sama memberi hasil sesuai jenis objek.
            print(f"{produk.kode} | {produk.tampilkan_info()}")

    def tambah_ke_keranjang(self, kode, jumlah):
        for produk in self.daftar_produk:
            if produk.kode.lower() == kode.lower():
                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0.")
                    return
                self.keranjang.append((produk, jumlah))
                print(f"{produk.nama} berhasil ditambahkan.")
                return
        print("Kode produk tidak ditemukan.")

    def hitung_total(self):
        return sum(produk.harga * jumlah for produk, jumlah in self.keranjang)

    def tampilkan_struk(self, uang_bayar):
        total = self.hitung_total()
        kembalian = uang_bayar - total

        print("\n" + "=" * 38)
        print(f"{self.nama_toko:^38}")
        print("                 STRUK PEMBELIAN")
        print("=" * 38)
        for produk, jumlah in self.keranjang:
            subtotal = produk.harga * jumlah
            print(f"{produk.nama:<19} {jumlah:>2} x Rp{produk.harga:>7,}".replace(",", "."))
            print(f"{'Subtotal':<19} Rp{subtotal:>14,}".replace(",", "."))
        print("-" * 38)
        print(f"{'Total':<19} Rp{total:>14,}".replace(",", "."))
        print(f"{'Bayar':<19} Rp{uang_bayar:>14,}".replace(",", "."))
        print(f"{'Kembalian':<19} Rp{kembalian:>14,}".replace(",", "."))
        print("=" * 38)
        print("       Terima kasih telah berbelanja!")
        print("=" * 38)


def main():
    kasir = Kasir("TOKO MAJU JAYA")

    while True:
        print("\n========== SISTEM KASIR ==========")
        print("1. Lihat daftar produk")
        print("2. Tambah produk ke keranjang")
        print("3. Lihat total belanja")
        print("4. Bayar dan cetak struk")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            kasir.tampilkan_produk()
        elif pilihan == "2":
            kasir.tampilkan_produk()
            kode = input("\nMasukkan kode produk: ")
            try:
                jumlah = int(input("Masukkan jumlah: "))
                kasir.tambah_ke_keranjang(kode, jumlah)
            except ValueError:
                print("Jumlah harus berupa angka.")
        elif pilihan == "3":
            total = kasir.hitung_total()
            print(f"Total belanja: Rp{total:,}".replace(",", "."))
        elif pilihan == "4":
            if not kasir.keranjang:
                print("Keranjang masih kosong.")
                continue
            total = kasir.hitung_total()
            print(f"Total yang harus dibayar: Rp{total:,}".replace(",", "."))
            try:
                bayar = int(input("Masukkan uang pembayaran: Rp"))
                if bayar < total:
                    print("Uang pembayaran tidak mencukupi.")
                else:
                    kasir.tampilkan_struk(bayar)
                    break
            except ValueError:
                print("Pembayaran harus berupa angka.")
        elif pilihan == "0":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    main()
