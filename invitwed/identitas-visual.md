# Identitas visual Invitwed
Contoh acuan: `konten/2026-12-23-contoh-identitas/`

Gagasan: **undangannya yang jadi bintang.** Gambar utama adalah undangan Invitwed yang tampil di layar HP, seperti di beranda website, bukan gambar umum bertema pernikahan.

**Sumber gambar, urut prioritas:** foto dan video dari pemilik, lalu `aset/undangan-digital-invitwed-*.webp` (gambar utama beranda). Jangan memakai gambar katalog lama karena akan diganti pemilik.

## Ide dulu, baru gambar (paling penting)
Pemilik menilai konten lama kurang kreatif dan kurang rapi (24 Des 2026). Penyebabnya: semua memakai pola judul di atas, HP di bawah, daftar fitur di samping.
- Tulis idenya dalam satu kalimat. Harus ada orang, situasi, atau kejutan yang dikenali penonton. "Menampilkan fitur X" bukan ide.
- Tes: apakah orang akan menandai teman atau berkata "ini aku banget"? Jika tidak, cari ide lain.
- Buat 3 ide berbeda, pilih satu, dan tulis alasannya di `3-konten.md`.
- Pola judul + HP + daftar fitur paling banyak 1 dari 7 konten.
- Usulan ciri khas (menunggu pendapat pemilik): surat "Kepada Yth." dengan amplop, garis tepi, dan perangko. Contoh: `konten/kepada-yth*/`, alat: `alat/amplop.css`, `alat/amplop.py`. Jangan dipakai lebih dari 2 dari 7 konten.
- Kerapian: margin 96px di semua sisi, letak logo sama di satu seri, pemenggalan baris diatur sendiri, HP tidak terpotong tanpa alasan. Jajarkan semua slide dan lihat sekaligus sebelum selesai.

## Yang selalu sama
- Logo di kiri atas, jarak 84px dari tepi (di video 260px dari atas), lebar 250px. Putih di latar burgundy, warna asli di latar terang
- Font Ubuntu saja. Judul 700, rata kiri, 92-112px. Isi 400/500, minimal 40px. Label gambar minimal 36px
- Latar warna polos sampai tepi, paling banyak dua bidang warna brand
- Satu gagasan dan satu gambar utama per slide
- Judul memakai kalimat biasa dan menyebut hal yang spesifik

## Warna
**Burgundy #4B132B adalah warna utama**, diambil dari tulisan di logo.
| Pemakaian | Warna | Porsi di feed |
|---|---|---|
| Latar utama | Burgundy #4B132B, tulisan putih | Sekitar setengah |
| Latar pendamping | Putih gading #FAF8F7 dan merah muda #FCEDEF, tulisan gelap #17121A | Sisanya |
| Penekanan kecil | Koral #F16464, seperti di logo | Sedikit, bukan latar penuh |

Tidak menambah warna lain. Warna lain hanya datang dari undangan di layar HP.

## Yang boleh berubah
Letak dan potongan gambar, jumlah gambar, ukuran judul dalam batas di atas, dan bentuk peragaan. Pilih sesuai isi, jangan mengulang susunan yang sama dua hari berturut-turut.

## Video
- Bahan utama: video dari pemilik dan rekaman layar undangan asli
- Potongan langsung antar adegan, satu jenis gerakan per video
- Warna, font, dan logo sama dengan gambar

## Dilarang
- Foto pasangan, tangan, bunga, atau cincin buatan AI
- Gradasi ungu, cahaya neon, efek kaca, partikel, bentuk abstrak pengisi
- Emoji atau ikon umum sebagai hiasan gambar
- Tulisan sambung untuk judul, efek bayangan pada teks, semua huruf kapital
- Kotak-kotak ikon berjajar tanpa alasan
- Kalimat kosong: "wujudkan momen impianmu", "abadikan hari bahagia", "solusi terbaik", "bukan sekadar undangan"

## Periksa sebelum terbit
1. Kalau logonya ditutup, apakah masih terasa Invitwed? Jika tidak, ulangi
2. Apakah gambarnya berasal dari produk asli?
3. Apakah judulnya bisa dipakai kompetitor mana pun? Jika ya, buat lebih spesifik
4. Adakah teks terpotong, tertutup, salah eja, atau terlalu kecil?
5. Apakah serasi dengan 6 posting terakhir?

## Suara video (keputusan pemilik)
- Video perkenalan: musik saja. Video promosi: voice over dan musik pelan, dengan teks di layar (keputusan pemilik, 24 Des 2026). Suara harus milik pemilik atau berizin komersial
- Pesan disampaikan lewat teks singkat di layar dan tampilan undangan. Video tetap harus dimengerti tanpa suara
- Potongan gambar mengikuti ketukan musik
- Semua platform memakai satu video dengan musik buatan sendiri atau musik berizin komersial. Simpan sumbernya di folder konten
- Efek suara: video promosi memakainya, video perkenalan secukupnya. Satu bunyi untuk satu gerakan, jangan memakai bunyi yang sama terus. Suara orang harus tetap paling jelas. Contoh dan alat: `konten/promo-voice/buat-sfx.py`
