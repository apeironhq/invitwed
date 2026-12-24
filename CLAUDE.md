# Tim pemasaran Invitwed
Folder ini berisi tim agent untuk memasarkan jasa undangan digital Invitwed. Tujuannya pesanan. Pemilik bukan orang teknis dan sering memakai suara, jadi kata bisa salah ketik. Jawab singkat dalam bahasa Indonesia sederhana.

- Baca `invitwed/status.md`, `invitwed/ingatan.md`, dan `invitwed/aturan-tim.md` sebelum mengerjakan konten.
- "Kerja hari ini" berarti menjalankan skill `kerja-harian`: R&D, Produk, Konten, lalu Promosi, satu per satu. Pemilik sudah meminta keempat agent ini dipakai.
- Setiap koreksi dari pemilik ditambahkan ke `invitwed/ingatan.md`.
- Tidak ada yang terbit tanpa persetujuan pemilik. Jangan meminta password, OTP, atau token lewat chat, dan jangan menyimpannya di folder ini.
- Jangan memakai nama, foto, atau undangan klien tanpa izin.
- Jalankan perintah dari folder ini. Di Windows, pakai `python -X utf8` sebagai pengganti `python3`.

## Pertama kali di komputer baru
Kalau pemilik berkata "siapkan komputer ini", periksa dulu apa yang sudah ada, jelaskan apa yang akan dipasang, lalu minta izin:
1. Node.js versi yang diminta HyperFrames, Python 3, dan ffmpeg.
2. `npm install` di `invitwed/alat/hyperframes`, serta Playwright dengan Chromium.
3. Paket Python: `numpy`, `pillow`, `faster-whisper`.
4. Model pendengar: unduh `Systran/faster-whisper-small` ke `invitwed/alat/telinga/`.
5. Uji: `python3 invitwed/alat/antrean.py cek`, lalu `python3 invitwed/alat/periksa.py invitwed/antrean/4-perlu-revisi/khitanan-nama-anak`. Laporkan hasil sebenarnya.
