> Sudah direvisi. Yang berlaku ada di `5-koordinator.md`.

# Keputusan produk: video hari 1, "Lagu apa yang mau menyambut tamu di undanganmu?"
Dicek 24 Des 2026. Dasar: `riset/2026-12-24-lagu-pembuka-undangan.md` (pilihan utama nomor 1) dan https://invitwed.web.id.

**Status: BOLEH DIBUAT, BELUM BOLEH TERBIT.** Syarat terbit ada di bagian 5.

## 1. Yang ditampilkan
- **Fitur: Musik latar**, dengan lagu pilihan klien. Acara: pernikahan. Kata kunci: NIKAH.
- **Gambar utama:** `aset/undangan-digital-invitwed-musik.webp`. Filenya sama persis dengan yang tampil di beranda website.
- **Bukan promosi tema.** Tidak satu pun dari 24 nama di katalog menyebut gaya pemutar musik. Jangan menulis nama tema, "tema baru", atau "pilih tema ini".
- **Gambar cadangan:** `aset/undangan-digital-invitwed-cinematic.webp` (tidak memuat orang). Pakai kalau pemilik tidak mengizinkan gambar utama; teks dan durasi tetap.

## 2. Naskah final (6 adegan x 2,4 detik = 14,4 detik)
| Detik | Teks di layar | Latar | Gambar |
|---|---|---|---|
| 0-2,4 | Lagu apa yang mau menyambut tamu di undanganmu? | Burgundy #4B132B | HP gaya pemutar musik. Teks langsung tampil, tanpa animasi masuk |
| 2,4-4,8 | Hangat / "Akad" / Payung Teduh | Gading #FAF8F7 | HP yang sama, posisi lain |
| 4,8-7,2 | Islami / "Sepanjang Hidup" / Maher Zain | Merah muda #FCEDEF | HP yang sama, posisi lain |
| 7,2-9,6 | Romantis / "A Thousand Years" / Christina Perri | Burgundy | HP yang sama, posisi lain |
| 9,6-12 | Berubah pikiran? Ganti lagunya gratis. | Gading | Bagian bawah HP, tombol "Buka Undangan" terlihat |
| 12-14,4 | Mau pakai lagu pilihanmu? Chat admin, ketik NIKAH | Burgundy | Logo Invitwed, tanpa alamat website |

**Perubahan dari naskah R&D:** adegan 5 dan 6 diganti dengan fakta dari website, supaya ada satu alasan memesan. Saran "dengarkan bagian awalnya dulu, lalu pilih berdua" dipindah ke caption.

## 3. Pemeriksaan fakta
| Fakta | Hasil | Bukti |
|---|---|---|
| Ada musik latar | Benar, di setiap undangan tanpa biaya tambahan per fitur | Bagian Fitur: "Setiap undangan sudah membawa fitur berikut" |
| Klien bisa memilih lagu | Benar | Fitur: "Lagu pilihan diputar saat undangan dibuka". FAQ: "lagu pilihan" termasuk data yang disiapkan klien |
| Ganti lagu gratis | Benar | FAQ: "Revisi teks, foto, lagu, maupun detail acara gratis" |
| Bebas lagu apa saja | Tidak ada dasarnya | Website tidak menjelaskan batas pilihannya |
| Judul dan penyanyi | Sesuai pengetahuan umum saya, belum dicek ke sumber | Artikel rujukan R&D dan katalog musik tidak bisa dibuka dari sini |
| Suasana hangat, islami, romantis | Pengelompokan kita sendiri | Boleh dipakai sebagai saran, bukan sebagai data |
| Pasangan "Anissa & Hamzah" | Belum diketahui: klien, model, atau buatan AI | Tidak ada keterangan di file maupun website |

**Jangan ditulis di video atau caption:**
- "Bebas lagu apa saja", "paling populer", "musik langsung berbunyi"
- Harga, diskon, akhir promo, atau 1.200+ undangan
- Perbandingan dengan pesaing, angka tontonan Wekita atau Indoinvite
- Nama aplikasi musik, atau kesan bahwa penyanyinya bekerja sama
- Ajakan membuka katalog atau contoh tema

## 4. Petunjuk untuk Konten
- Folder kerja: `konten/2026-12-24-video-lagu/`, ukuran 1080x1920.
- Lebar asli gambar hanya 520px. Tampilkan HP paling lebar sekitar 760px, seperti di video kenalan. Bedakan adegan lewat posisi, bukan perbesaran, supaya tidak buram.
- Judul lagu ditulis di luar HP. Jangan mengubah tulisan di layar undangan.
- Judul 92-112px, label minimal 36px. Teks dijauhkan 250px dari atas, 400px dari bawah, dan 120px dari kanan. Satu jenis gerakan saja.
- Logo di kiri, 84px dari tepi kiri. Khusus video, turunkan ke sekitar 260px dari atas karena jarak 84px masuk area yang tertutup tombol aplikasi.
- Musik: `alat/buat-musik.py` selalu menghasilkan lagu yang sama dengan video kenalan. Salin skripnya ke folder konten, lalu ubah nada di salinannya. Jangan memakai rekaman ketiga lagu di atas.
- Buat dua file: `video.mp4` dengan musik untuk Instagram, Facebook, dan Threads, serta `video-tiktok.mp4` tanpa suara karena pemilik memilih musik saat upload.

## 5. Syarat sebelum terbit
Salin ke `syarat_belum_beres` di `info.json`:
1. Nomor WhatsApp admin tersedia. Hari ini nomor di website masih kosong
2. Pemilik memastikan ketiga lagu boleh dan bisa dipasang di undangan klien. Kalau tidak, hapus judulnya dan pakai suasana saja
3. Pemilik memastikan asal dan izin foto "Anissa & Hamzah". Kalau buatan AI, ganti ke gambar cadangan
4. Pemilik memastikan gaya pemutar musik bisa dipesan setelah katalog diganti
5. Ejaan judul dan penyanyi dicek di aplikasi musik
6. Musik disetujui pemilik
7. Fitur musik dan revisi dicek lagi di website pada hari terbit

## 6. Website dibanding `profil-brand.md`, 24 Des 2026
| Hal | Hasil |
|---|---|
| Tema dan harga | Tetap: 24 tema (5 Premium, 19 Basic), Basic Rp59.000, Premium Rp129.000 |
| Promo | Hitung mundur di website berakhir 26 Des 2026, 23.59 WIB. Pemilik belum mengonfirmasi |
| Fitur musik | Profil hanya menulis "musik latar". Website menyebut lagu pilihan dan revisi lagu gratis |
| Link contoh tema | 24 dari 24 masih 404 |
| Tombol WhatsApp | Belum memuat nomor tujuan |
| Halaman portofolio | Terbuka, tetapi daftar undangan kliennya tidak bisa saya periksa |

Catatan kecil untuk pemilik: tanggal di gambar, 20 Februari 2027, jatuh di perkiraan Ramadan menurut riset kita. Sebaiknya diganti saat gambar diperbarui.
