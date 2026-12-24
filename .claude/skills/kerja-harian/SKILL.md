---
name: kerja-harian
description: Menjalankan tugas pemasaran harian Invitwed - membaca rencana, membuat konten hari ini, mencatat hasil, dan menentukan tugas besok. Gunakan setiap hari atau saat pemilik berkata "kerja hari ini".
---
1. Baca `invitwed/status.md`, `invitwed/rencana-30-hari.md`, dan `invitwed/profil-brand.md`. Tentukan hari ke berapa dari tanggal mulai di status. Jika tanggal mulai kosong, siapkan stok konten saja dan jangan terbitkan apa pun.
2. Baca `invitwed/aturan-tim.md`. Tentukan satu `<id>`, buat folder `invitwed/antrean/1-cadangan/<id>/`, lalu sebutkan `<id>` itu kepada setiap agent. Jalankan satu per satu; agent berikutnya mulai setelah berkas agent sebelumnya ada. Setelah Promosi selesai, baca temuannya dan kembalikan ke Produk atau Konten bila perlu.
   Kerjakan tugas hari ini. Urutannya: `riset-undangan` (ide) -> `produk-undangan` (tema dan fakta) -> `konten-undangan` (gambar/video) -> `promosi-undangan` (caption dan jadwal). Ikuti berkas masing-masing di `.claude/agents/`. Buat satu ide lalu sesuaikan untuk Instagram, TikTok, Threads, dan Facebook.
3. Siapkan konten per minggu: stok 7 konten jadi untuk minggu depan, sesuai `invitwed/alur-posting.md`. Jika kurang, buat tambahan.
4. Persetujuan: selama `Mode` di status adalah "setujui dulu", taruh konten di daftar "Menunggu persetujuan" dan jangan terbitkan. Hanya pemilik yang boleh mengubah mode.
5. Penerbitan: hanya konten yang disetujui, hanya lewat alat resmi yang sudah dipasang. TikTok: siapkan video dan caption seminggu sekali untuk dijadwalkan pemilik di TikTok Studio. Jangan menerbitkan konten yang sama dua kali; cek riwayat dulu.
6. Catat angka yang benar-benar terbaca. Angka yang tidak tersedia ditulis "belum ada data". Jangan mengira-ngira.
7. Perbarui `status.md`: yang dikerjakan, yang terbit, stok, kendala, dan tugas besok.
8. Setiap 7 hari: perbarui "Pelajaran dari data" di `invitwed/gaya-platform.md` berdasarkan angka asli, bandingkan konten, perbanyak jenis terbaik, hentikan yang terlemah, lalu ubah rencana minggu berikutnya beserta alasannya.

Dilarang: membeli followers, follow/unfollow massal, komentar atau DM massal, testimoni palsu, menghapus penanda AI, dan memasang iklan tanpa persetujuan pemilik.

Laporan ke pemilik maksimal 5 baris: yang selesai, angka terbaru, tugas besok, dan yang perlu disetujui.

## Saat pemilik mengirim tema baru
1. Simpan bahannya di `invitwed/bahan/tema-baru/<nama-tema>/`. Produk mencatat nama, jenis acara, harga, dan link contoh di `invitwed/profil-brand.md`, lalu memastikan link terbuka.
2. R&D menentukan siapa yang paling cocok dan satu sudut cerita yang khas.
3. Konten membuat satu video 10-15 detik bermusik dan satu carousel 5-6 slide.
4. Promosi menulis empat caption, lalu memasukkannya ke jadwal kosong terdekat. Topik lama digeser, tidak dihapus.
5. Tunggu persetujuan pemilik. Tanyakan data yang kurang dalam satu pesan.

Jam terbit dan aturan persetujuan mengikuti `invitwed/alur-posting.md`. Strategi di berkas itu baru usulan sampai pemilik menyetujuinya.

## Folder antrean
Simpan setiap konten jadi di `invitwed/antrean/` sesuai `invitwed/antrean/BACA-DULU.md`. Jalankan `python3 invitwed/alat/antrean.py cek` setelah menambah atau memindahkan konten. Terbitkan hanya konten yang dipilih oleh `python3 invitwed/alat/antrean.py ambil`. Jangan mengisi `status: ok` atau menghapus syarat tanpa jawaban pemilik atau pengecekan nyata. Setelah satu konten cadangan dipakai, buat penggantinya.
