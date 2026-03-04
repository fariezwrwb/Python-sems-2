- Tugas Analisis 2
lawan harus berupa objek hero, bukan hanya nama, 
agar program bisa mengurangi HP lawan. Kalau Cuma nama 
(String), program ngga tau HP nya berapa dan ngga bisa 
diubah atau dikurangi. Kalau objek hero, program tau 
semua datanya dari Nama, Hp, Power, dll, jadi bisa 
diserang dan HP nya bisa berkurang

 - Tugas Analisis 3
Error apa yang muncul?
Walaupun saat membuat objek kita sudah mengirim nama "Eudora", error tetap muncul karena:
Atribut name, hp, dan attack_power dibuat di constructor (__init__) milik class Hero
Saat super() dihapus, constructor Hero tidak dijalankan
Akibatnya, object Mage tidak memiliki atribut name, hp, dan attack_power
Ketika method info() mencoba mengakses self.name, Python tidak menemukannya sehingga terjadi error

peran Fungsi Super()
Fungsi super() digunakan untuk:
Memanggil constructor milik class Induk (Hero)
Menghubungkan data dari class Anak (Mage) ke class Induk
Memastikan atribut dasar seperti name, hp, dan attack_power tetap dibuat
Dengan super(), class Mage bisa:
Menggunakan semua atribut dan method dari Hero
Menambahkan atribut baru seperti mana dan skill khusus

- Tugas Analisis 4
Nilai HP tetap muncul meskipun __hp itu private karena private bukan dikunci total namun hanya diganti namanya secara internal supaya tidak mudah diakses dari luar

Nilai HP akan menjadi -100, namun bisa berbahaya karena tidak adaa lagi validasi yang bisa membatassi nilainya

- Tugas Analisis 5
Jika class Hero dihapus, maka akan error karena class hero belum lengkap karena beum membuat method yang dijanjikan

Jika GameUnit dibuat object maka akan error karena gameunit adalah abstract

- Tugas Analisis 6
apakah program berjalan lancar? Ya
Keunutngan Polymorphism -> Bisa menambah karakter baru tanpa ubah sistem lama, tidak perlu edit bagian looping, tidak perlu tambah if else baru

Apa yang terjadi jika nama method diubah?
akan muncul error karena semua child class harus  punya method dengan nama yang sama persis dengan parent

- Projek Kelompok
Sistem Manajemen Barang Elektronik (OOP Python)
Program ini adalah simulasi sederhana sistem toko elektronik menggunakan konsep Object Oriented Programming (OOP) di Python.
Program ini bisa:
Menyimpan data barang elektronik
Mengatur dan mengecek stok
Menghitung harga total dengan pajak
Menampilkan struk transaksi
KONSEP OOP YANG DIGUNAKAN
Inheritance (Pewarisan)
Class Laptop dan Smartphone mewarisi class induk BarangElektronik.
Encapsulation
Atribut seperti __stok dan __harga_dasar dibuat private agar tidak bisa diakses atau diubah langsung dari luar class.
Abstraction
Class BarangElektronik menggunakan abstract method:
tampilkan_detail()
hitung_harga_total()
Artinya setiap class turunan wajib mengisi (mengimplementasikan) method tersebut.
Polymorphism
Method hitung_harga_total() memiliki cara perhitungan berbeda:
Laptop menggunakan pajak 10%
Smartphone menggunakan pajak 5%
STRUKTUR PROGRAM
Class BarangElektronik (Abstract Class)
Atribut:
nama
__stok
__harga_dasar
Method:
get_stok() → melihat stok
tambah_stok(jumlah) → menambah stok (tidak boleh negatif)
_get_harga_dasar() → mengambil harga dasar
tampilkan_detail() → abstract
hitung_harga_total(jumlah) → abstract
Class Laptop
Tambahan atribut:
processor
Perhitungan harga:
Total = (harga_dasar + 10% pajak) × jumlah
Class Smartphone
Tambahan atribut:
kamera
Perhitungan harga:
Total = (harga_dasar + 5% pajak) × jumlah
FUNGSI TRANSAKSI
Fungsi proses_transaksi(daftar_barang) berfungsi untuk:
Menampilkan detail barang
Menghitung total harga tiap barang
Menjumlahkan seluruh transaksi
Menampilkan total tagihan akhir
CONTOH PENGGUNAAN
Data awal:
Laptop "ROG Zephyrus" stok 10 harga 20.000.000
Smartphone "iPhone 13" stok 20 harga 15.000.000
Keranjang belanja:
2 Laptop
1 Smartphone
Program akan menampilkan detail pembelian, pajak masing-masing barang, dan total tagihan keseluruhan.
TUJUAN PROGRAM
Program ini dibuat untuk:
Memahami konsep OOP di Python\
Menerapkan abstract class
Melatih penggunaan encapsulation
Membuat simulasi transaksi sederhana berbasis object
Catatan:
Stok tidak bisa ditambah dengan angka negatif.
Harga dasar tidak bisa diakses langsung dari luar class.
Class abstract tidak bisa dibuat object secara langsung.