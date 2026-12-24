# Video khitanan, 24,5 detik
JANGAN DIPOSTING dengan suara ini. Suara Piper id_ID news_tts hanya sementara, data latihnya berlisensi CC BY-NC-SA.

Urutan, dijalankan dari folder ini:
1. `python3 buat-suara.py piper ../../alat/suara-sementara/id_ID-news_tts-medium.onnx`, atau `python3 buat-suara.py rekaman` jika `rekaman/<kunci>.wav` sudah ada. Pastikan semua "sisa" lebih dari 0
2. `python3 buat.py`
3. `HYPERFRAMES_NO_TELEMETRY=1 ../../alat/hyperframes/node_modules/.bin/hyperframes render . -o video-tanpa-sfx.mp4 -f 30 -q high`
4. `python3 buat-musik.py`, lalu `python3 buat-sfx.py` (hasil: `video.mp4`)
5. Salin `video.mp4` ke `antrean/1-cadangan/khitanan-nama-anak/`

Setelah suara diganti, cocokkan lagi waktu tiap kata di `buat.py` dan `buat-sfx.py` (angka setelah b, m, n, s, k, c, w).
