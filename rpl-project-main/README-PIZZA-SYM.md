# Pizza Sym - Django

Proyek ini telah diubah dari halaman praktikum/absensi menjadi landing page toko pizza.

## Menjalankan secara lokal
1. Ekstrak ZIP.
2. Masuk ke folder `rpl-project-main`.
3. Buat dan aktifkan virtual environment (opsional tetapi disarankan).
4. Install dependensi: `pip install -r requirements.txt`
5. Jalankan migrasi: `python manage.py migrate`
6. Jalankan server: `python manage.py runserver`
7. Buka `http://127.0.0.1:8000/`.

## Fitur yang tersedia
- Halaman depan Pizza Sym.
- Hero slideshow tiga foto dengan efek zoom perlahan.
- Menu pizza dengan harga contoh.
- Keranjang belanja interaktif dan pengubah jumlah item.
- Formulir detail pemesan dan ringkasan pesanan demo.

## Catatan
Harga pada menu adalah contoh dan bisa diubah di `mahasiswa/templates/mahasiswa/index.html`.
Checkout saat ini hanya membuat ringkasan di browser. Belum ada penyimpanan pesanan ke database, pembayaran online, atau pengiriman otomatis ke WhatsApp.

## Login penjual
- Klik menu **Login Penjual** pada navigasi toko.
- Buat akun staf/penjual dari terminal dengan perintah `python manage.py createsuperuser`.
- Jalankan server lalu login melalui `/penjual/login/`.
- Setelah berhasil masuk, dashboard penjual tersedia di `/penjual/dashboard/`.
- Akun harus memiliki status staf (superuser otomatis memiliki akses). Panel admin tersedia di `/admin/`.

Catatan: dashboard ini sudah dilindungi autentikasi. Data transaksi belum disimpan ke database, sehingga belum ada laporan penjualan aktual.

## Tampilan login penjual
Halaman login penjual menggunakan foto kampanye pizza sebagai latar belakang, overlay merah marun, kartu login krem-putih, dan aksen emas. Foto dapat diganti melalui `mahasiswa/static/mahasiswa/img/login-pizza-bg.webp`.
