"""Memeriksa folder antrean dan memilih konten yang boleh tayang. Alat ini TIDAK memposting.
Pakai: python3 antrean.py cek | ambil    (opsi uji: --folder X --waktu 2027-01-05T12:05)"""
import argparse, json, pathlib, datetime as dt
WIB = dt.timezone(dt.timedelta(hours=7)); PLATFORM = ["instagram", "facebook", "threads", "tiktok"]
BATAS_TELAT = dt.timedelta(hours=3)

def masalah(d, i, jadwal):
    m = []
    media = i.get("media", [])
    if not media: m.append("belum ada gambar atau video")
    m += [f"file {f} tidak ada" for f in media if not (d / f).is_file()]
    m += [f"{f} harus JPG atau MP4" for f in media if not f.lower().endswith((".jpg", ".mp4"))]
    for p in i.get("platform", []):
        if p not in PLATFORM: m.append(f"platform {p} tidak dikenal"); continue
        c = d / f"caption-{p}.txt"
        t = c.read_text().strip() if c.is_file() else ""
        if not t: m.append(f"caption {p} belum ada")
        elif "[NOMOR_WA]" in t: m.append(f"caption {p} belum berisi nomor WhatsApp")
    if not i.get("platform"): m.append("platform belum diisi")
    m += [f"syarat belum beres: {s}" for s in i.get("syarat_belum_beres", [])]
    if jadwal:
        if i.get("status") != "ok": m.append("belum disetujui pemilik")
        try: waktu(i)
        except Exception: m.append("tanggal tayang salah atau kosong")
    return m

def waktu(i): return dt.datetime.strptime(i["tayang"], "%Y-%m-%d %H:%M").replace(tzinfo=WIB)

def isi(akar, nama):
    for d in sorted(p for p in (akar / nama).iterdir() if p.is_dir()):
        try: yield d, json.loads((d / "info.json").read_text())
        except Exception as e: yield d, {"rusak": str(e)}

def main():
    a = argparse.ArgumentParser(); a.add_argument("perintah", choices=["cek", "ambil"])
    a.add_argument("--folder", default=pathlib.Path(__file__).resolve().parent.parent / "antrean", type=pathlib.Path)
    a.add_argument("--waktu"); a = a.parse_args()
    now = dt.datetime.fromisoformat(a.waktu).replace(tzinfo=WIB) if a.waktu else dt.datetime.now(WIB)
    terbit = {i.get("id") for _, i in isi(a.folder, "3-terbit")}
    if a.perintah == "cek":
        for n in ["1-cadangan", "2-dijadwalkan"]:
            L = list(isi(a.folder, n)); print(f"{n}: {len(L)} konten")
            for d, i in L:
                m = ["info.json rusak"] if "rusak" in i else masalah(d, i, n.startswith("2"))
                print(f"  {'SIAP ' if not m else 'TAHAN'} {d.name}" + (": " + "; ".join(m) if m else ""))
        return
    siap = []
    for d, i in isi(a.folder, "2-dijadwalkan"):
        m = ["info.json rusak"] if "rusak" in i else masalah(d, i, True)
        if not m and i["id"] in terbit: m = ["sudah pernah terbit"]
        if not m:
            w = waktu(i)
            if now < w: continue
            if now - w > BATAS_TELAT: m = ["terlewat lebih dari 3 jam, jadwalkan ulang"]
        if m: print(f"TAHAN {d.name}: {'; '.join(m)}")
        else: siap.append((waktu(i), d))
    siap.sort()
    print(f"TAYANG {siap[0][1]}" if siap else "TIDAK ADA yang tayang sekarang")
    for _, d in siap[1:]: print(f"TAHAN {d.name}: jadwalnya bentrok")
if __name__ == "__main__": main()
