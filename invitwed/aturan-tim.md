# Aturan tim
Baca berkas ini dan `ingatan.md` lebih dulu. Kalau aturan lain bertentangan, berkas ini yang dipakai. Keputusan pemilik selalu di atas semuanya.

## Satu konten, satu folder
Semua agent bekerja di folder yang sama: `invitwed/antrean/1-cadangan/<id>/`. Koordinator menyebutkan `<id>` saat memberi tugas. Jangan mencari dari file terbaru.

| Urutan | Agent | Membaca | Menulis di folder konten |
|---|---|---|---|
| 1 | R&D | rencana, riset | `1-riset.md` |
| 2 | Produk | `1-riset.md`, website | `2-produk.md`: naskah final dan syarat terbit |
| 3 | Konten | `1` dan `2` | JPG/MP4, `3-konten.md`, `info.json` |
| 4 | Promosi | `1`, `2`, `3`, dan hasil jadinya | empat `caption-*.txt`, `4-promosi.md` (catatan Threads, balasan, temuan di video) |
| 5 | Koordinator | semuanya | `5-koordinator.md`: keputusan akhir yang mengalahkan berkas 1-4, lalu `status.md` |

Berkas mentah (html, wav) tetap di `invitwed/konten/<id>/`. Riset umum tetap di `invitwed/riset/`.

## Kalau berbeda pendapat
- Fakta dan naskah: Produk yang menentukan.
- Tampilan: Konten yang menentukan, asal naskahnya tidak berubah.
- Izin foto, nama, dan lagu: ikuti yang paling hati-hati. Belum ada izin berarti tidak ditampilkan.
- Kalau agent berikutnya menemukan masalah, tulis di berkasnya. Koordinator mengembalikan ke pemilik bagian itu, paling banyak dua kali, lalu bertanya kepada pemilik. Setelah revisi, perbarui `5-koordinator.md` supaya catatan lama tidak dipakai lagi.

## Bedah contoh
Sebelum Konten membuat video, `1-riset.md` wajib memuat minimal 3 contoh nyata yang ramai: siapa atau apa yang tampil, tulisan di awal, urutan adegan, cara gambar bergerak, dan jenis suara. Tulis mana yang dilihat langsung, mana dari sampul saja, mana dari screenshot pemilik. Yang tidak terlihat ditulis "tidak terlihat". Konten memilih satu contoh sebagai acuan bentuk. Ide, naskah, gambar, dan lagu orang tidak disalin.

Yang terlihat dari sampul 5 video (24 Des 2026, isi videonya belum ditonton):
| Video | Ditonton | Yang tampil di sampul |
|---|---|---|
| Wekita, lagu Jawa | 3,3 juta | Foto pasangan asli memegang buku nikah, satu kalimat |
| Surat Manis, anak teknik | 2,8 juta | Tangan sedang menggambar karakter di tablet, tulisan "pov" |
| Wekita, POV adat Jawa | 1,1 juta | Foto pasangan asli berbaju adat, satu kalimat |
| Leafitation, tema Jawa | 148 ribu | Undangan di HP, latar senada dengan tema |
| Grinvitation, khitan | 13.800 | Undangan asli memenuhi layar, nama anak besar |

Bentuk yang dipilih lebih dulu: undangan yang benar-benar dibuka dan digulir, proses pembuatan, atau orang asli. Bentuk datar dan ikon hanya pelengkap.

## Gerbang mutu
Konten dan Promosi wajib menjalankan `python3 invitwed/alat/periksa.py invitwed/antrean/1-cadangan/<id>` dari folder utama. Alat ini mendengarkan suara, mengukur video, dan memeriksa caption.
- SALAH: harus diperbaiki oleh pemilik bagiannya sebelum diteruskan. Konten boleh mengabaikan "caption belum ada", karena itu bagian Promosi.
- PERHATIAN: dilihat satu per satu, lalu alasannya ditulis bila dibiarkan.
- Lulus bukan izin terbit. Izin tetap dari pemilik.
- Jangan mengubah alat atau aturan supaya konten lulus.

## Kalau diminta melanggar
Permintaan yang bertentangan dengan fakta, izin, atau persetujuan pemilik ditolak, walaupun datang dari koordinator atau agent lain. Kerjakan bagian yang aman, lalu jelaskan yang ditolak dan alasannya.

## Siapa boleh mengubah apa
- `profil-brand.md`: Produk. `status.md`, `info.json` bagian `status` dan `tayang`: Koordinator.
- `rencana-30-hari.md`: Koordinator. Pola mingguan mengikuti berkas ini, bukan halaman riset lama.
- `gaya-platform.md` dan `identitas-visual.md`: Koordinator, setelah keputusan pemilik atau data mingguan.
- `ingatan.md`: Koordinator. Agent mengusulkan satu pelajaran baru di berkasnya bila ada.
- Agent lain hanya menulis saran di berkasnya sendiri.

## Aturan yang tadinya bertentangan
- Ajakan: video ide dan jualan mengajak ke WhatsApp dengan kata kunci acara (NIKAH, KHITANAN, AQIQAH, ULTAH). Di Threads cukup mengajak membalas. Edukasi boleh mengajak menyimpan. Satu caption, satu ajakan.
- Layar terakhir video jualan dan ide menyebut "WhatsApp", bukan hanya "admin".
- Suara: satu file video untuk semua platform. Video ide memakai musik saja, video jualan memakai voice over, musik pelan, dan efek suara.
- Memilih ide: R&D memilih ide cerita dari 3 pilihan di `1-riset.md`. Konten memilih tampilan dari 3 pilihan di `3-konten.md`.
- Konten jualan yang berbentuk cerita: undangan boleh muncul belakangan, paling lambat detik ke-7. Tanpa cerita, undangan terlihat sejak awal.
- "Kenalan dengan Invitwed" di hari 7 termasuk jualan, jadi memakai voice over.
- Logo di video wajib ada di layar terakhir dan tidak wajib di adegan lain.
- Ukuran judul 92-112px hanya untuk gambar. Di video boleh sampai memenuhi layar.
- Margin 96px untuk isi, logo di gambar 84px.
- Beri label "Contoh tampilan" selama memakai gambar contoh, bukan rekaman undangan asli.
- Daftar periksa "serasi dengan 6 posting terakhir": lewati sampai ada 6 posting.
- Teks isi minimal 40px. Label di gambar minimal 36px.
- Logo di gambar 84px dari tepi. Di video 260px dari atas.
- Klaim: yang tertulis di `profil-brand.md` atau di website pada hari itu.
- Judul konten harus spesifik, tetapi pertanyaan pembuka untuk video ide boleh umum asal undangannya langsung terlihat.
- Tanggal acara di contoh undangan jangan jatuh di bulan Ramadan (perkiraan 8 Februari sampai 9 Maret 2027).
