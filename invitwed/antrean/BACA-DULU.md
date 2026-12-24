# Cara kerja folder antrean

| Folder | Isinya |
|---|---|
| `1-cadangan` | Konten jadi yang belum punya tanggal |
| `2-dijadwalkan` | Konten yang sudah punya tanggal dan jam |
| `3-terbit` | Konten yang sudah tayang, tidak boleh dipakai lagi |
| `4-perlu-revisi` | Konten yang diminta diperbaiki |

Satu konten = satu folder: gambar JPG atau video MP4, empat caption, `info.json`, dan catatan kerja agent `1` sampai `4` (lihat `../aturan-tim.md`).

1. Pilih konten dari cadangan. Isi `tayang` dengan format `2027-01-05 12:00` (WIB).
2. Pindahkan ke `2-dijadwalkan` dengan nama `2027-01-05-1200-nama-konten`. Yang dibaca alat adalah `tayang` di `info.json`, bukan nama foldernya.
3. `status` hanya boleh diubah menjadi `ok` setelah pemilik menjawab OK.
4. `syarat_belum_beres` harus kosong, dan setiap syarat dihapus hanya setelah benar-benar dicek.
5. Setelah tayang, pindahkan ke `3-terbit` dan catat tautan postingnya.

Periksa isi: `python3 alat/antrean.py cek`. Lihat yang tayang sekarang: `python3 alat/antrean.py ambil`.
Alat ini baru memilih konten. Bagian yang memposting belum dibuat.
