# Bukti Kerja 0.1.0
Satu aplikasi web offline-first untuk membedakan klaim, pengamatan, dan kelayakan bukti. Bukan proyek PoC sebelumnya. Tidak menjalankan AI, tidak melacak pengguna, dan tidak menyinkronkan data.
## Mulai
- Langsung: buka BUKTI-KERJA.html di browser modern. Sebagian browser dapat membatasi penyimpanan untuk URL file lokal; unduh cadangan.
- PWA: dari folder ini jalankan `python3 -m http.server 8931 --bind 127.0.0.1`, buka http://127.0.0.1:8931/. Setelah sekali terbuka dan service worker siap, bisa dimuat ulang offline. Untuk perangkat lain, sajikan folder statis melalui HTTPS milik Anda; gunakan opsi tambah ke layar utama/instal jika browser menyediakan. Tidak ada deployment atau paket App Store/native.
- Mulai kosong, atau tekan Muat contoh fiktif untuk mencoba. Browser profile/origin menentukan lokasi simpan. Aktifkan satu tab penulis saja dan simpan cadangan.
## Yang membedakan
Ganti revisi, lingkungan atau ekspektasi: status tidak ikut terbawa; bukti historis tetap. Bukti negatif pada target mengungguli bukti cocok. Label cocok bukan review independen atau persetujuan rilis. Ringkasan eksternal hanya nomor/lingkungan/status; backup JSON lengkap tetap privat. Impor tidak menimpa klaim yang memiliki ID sama. 
## Uji
- `node --test core.test.js`
- Dengan server sudah aktif, Playwright tersedia pada Node dan Chromium di /usr/bin/chromium: `node browser.test.js`.
## Batas
Tidak membuka locator eksternal, tidak menjamin bukti autentik, tidak mengelola izin, tidak menyediakan multiuser/cloud sync. Tidak ada publikasi, push, distribusi native atau akses materi akun lain.
