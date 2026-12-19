# Sistem Kasir Sederhana (OOP Python)

Program kasir berbasis terminal yang dibuat untuk memenuhi tugas Object Oriented Programming (OOP).

## Fitur
- Menampilkan daftar produk.
- Menambahkan produk dan jumlahnya ke keranjang.
- Menghitung total belanja.
- Menerima pembayaran.
- Menghitung kembalian dan mencetak struk.

## Teknologi
- Python 3
- Tidak memerlukan library tambahan.

## Cara Menjalankan
1. Pastikan Python 3 sudah terpasang.
2. Buka terminal pada folder project.
3. Jalankan perintah:

   ```bash
   python main.py
   ```

## Penerapan Konsep OOP

1. **Class dan Object**  
   `Produk`, `ProdukMakanan`, `ProdukMinuman`, dan `Kasir` merupakan class. Objek produk dan objek kasir dibuat dari class tersebut.

2. **Attribute dan Method**  
   Attribute menyimpan data seperti kode, nama, harga, dan daftar produk. Method contohnya `tampilkan_produk()`, `tambah_ke_keranjang()`, dan `hitung_total()`.

3. **Encapsulation**  
   Data kode, nama, dan harga pada class `Produk` disimpan sebagai atribut private (`__kode`, `__nama`, `__harga`) dan diakses melalui property.

4. **Inheritance**  
   `ProdukMakanan` dan `ProdukMinuman` mewarisi class `Produk`.

5. **Polymorphism**  
   Kedua class turunan memiliki method `tampilkan_info()` dengan nama yang sama, tetapi menghasilkan informasi jenis produk yang berbeda. Method tersebut dipanggil melalui objek pada daftar produk.

## Struktur Folder

```text
Tugas-OOP-Sistem-Kasir-Python/
├── main.py
├── README.md
└── screenshot_program.png
```

## Screenshot
Screenshot contoh hasil program terdapat pada file `screenshot_program.png`.
