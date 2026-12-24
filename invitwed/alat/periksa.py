"""Pemeriksa mutu konten. python3 alat/periksa.py <folder konten> [--tanpa-dengar]
SALAH = wajib diperbaiki, PERHATIAN = harus dilihat orang atau agent. Lulus di sini BUKAN izin terbit."""
import sys,json,re,subprocess as sp,pathlib,difflib
A=pathlib.Path(__file__).resolve().parent;d=pathlib.Path(sys.argv[1]);dengar='--tanpa-dengar' not in sys.argv
S,P,L=[],[],[]
def run(*c): r=sp.run(c,capture_output=True,text=True,errors='ignore');return r.stdout+r.stderr
try: i=json.loads((d/'info.json').read_text())
except Exception as e: print('SALAH info.json tidak bisa dibaca:',e);sys.exit(1)
for f in('1-riset.md','2-produk.md','3-konten.md'):
    if not(d/f).is_file(): S.append(f'{f} belum ada')
KATA={'nikah':'NIKAH','khitanan':'KHITANAN','aqiqah':'AQIQAH','ultah':'ULTAH'}
if i.get('jenis') not in('ide','jualan','edukasi','obrolan'): S.append(f"jenis tidak dikenal: {i.get('jenis')}")
if i.get('acara') not in(*KATA,'umum'): S.append(f"acara tidak dikenal: {i.get('acara')}")
norm=lambda t:re.sub(r'[^a-z0-9 ]','',t.lower().replace('invitwed','infitwed').replace('whatsapp','wotsap'))
# ---- teks: klaim terlarang dan angka tanpa dasar
LARANG={r'wujudkan momen|momen impian|hari bahagia ?mu|solusi terbaik|bukan sekadar':'kalimat kosong',r'satu-satunya|nomor (satu|1)\b|no\.? ?1\b|paling murah|termurah|terbaik di|terpercaya':'klaim paling, tanpa bukti',
 r'garansi|dijamin|pasti (jadi|puas)':'janji jaminan yang tidak ada di profil',r'promo (berakhir|terakhir|hari ini)|hari terakhir|sisa \d+|slot (tinggal|terbatas)|diskon':'promo atau batas waktu yang belum dikonfirmasi',
 r'selamanya|seumur hidup|masa aktif':'masa aktif belum diketahui',r'testimoni|kata klien|klien kami bilang|bintang (5|lima)':'testimoni harus asli dan berizin',r'bebas lagu|lagu apa (saja|pun)':'batas pilihan lagu belum jelas',
 r'pilih temanya|lihat katalog|link (di )?bio|invitwed\.web\.id':'mengarah ke website, sedangkan link contoh masih 404',r'1[.,]?200|85 ?rb|30 ?rb|\bribuan\b|ratusan (klien|pasangan)':'angka klaim belum terverifikasi'}
def teks(nama,t):
    for p,a in LARANG.items():
        m=re.search(p,t,re.I)
        if m:S.append(f'{nama}: "{m[0]}" - {a}')
    sisa=re.sub(r'\[NOMOR_WA\]|\+?62[\d \-]{8,}|08[\d \-]{8,}|2 ?[x×] ?24|^\s*\d+\.','',t,flags=re.M)
    for m in re.findall(r'(?:rp ?)?\d[\d.,]*(?: ?(?:rb|ribu|persen|%))?',sisa,re.I): P.append(f'{nama}: angka "{m.strip()}" harus punya dasar di 2-produk.md')
BATAS={'instagram':(30,110,3,6),'facebook':(30,100,0,2),'threads':(5,50,0,1),'tiktok':(5,35,2,3)};cap={}
for p in i.get('platform',[]):
    f=d/f'caption-{p}.txt'
    if not f.is_file(): S.append(f'caption {p} belum ada');continue
    t=cap[p]=f.read_text().strip();teks(f'caption {p}',t);tag=re.findall(r'#\w+',t);k=len(re.sub(r'#\w+','',t).split());a,b,h1,h2=BATAS[p]
    if not a<=k<=b:P.append(f'caption {p}: {k} kata, sebaiknya {a}-{b}')
    if not h1<=len(tag)<=h2:P.append(f'caption {p}: {len(tag)} hashtag, sebaiknya {h1}-{h2}')
    wa=bool(re.search('whatsapp',t,re.I));kk=KATA.get(i.get('acara'))
    if i.get('jenis') in('ide','jualan') and p!='threads':
        if not wa:S.append(f'caption {p}: belum mengajak ke WhatsApp')
        if kk and kk not in t:S.append(f'caption {p}: kata kunci {kk} belum ada')
        lain=[x for x in KATA.values() if x!=kk and re.search(rf'\b{x}\b',t)]
        if kk and lain:S.append(f'caption {p}: kata kunci salah {lain}')
    if p=='threads' and not re.search(r'\?',t):P.append('caption threads: belum ada pertanyaan untuk dibalas')
    aj=sum(bool(re.search(x,t,re.I)) for x in(r'whatsapp',r'\bfollow\b|ikuti (kami|akun)',r'simpan (dulu|posting)',r'(tulis|jawab|cerita)\w* .{0,20}komentar|komen'))
    if aj>1:P.append(f'caption {p}: ada {aj} ajakan, cukup satu')
v=list(cap.items())
for x in range(len(v)):
    for y in range(x+1,len(v)):
        r=difflib.SequenceMatcher(None,norm(v[x][1]),norm(v[y][1])).ratio()
        if r>.8:S.append(f'caption {v[x][0]} dan {v[y][0]} hampir sama ({r:.0%}), bahasanya harus berbeda')
# ---- gambar dan video
for m in i.get('media',[]):
    f=d/m
    if not f.is_file(): S.append(f'{m} tidak ada');continue
    q=json.loads(sp.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f],capture_output=True,text=True).stdout or '{}');st=q.get('streams',[])
    vs=next((s for s in st if s['codec_type']=='video'),None);au=next((s for s in st if s['codec_type']=='audio'),None)
    if not vs: S.append(f'{m}: rusak, tidak bisa dibuka');continue
    w,h=vs['width'],vs['height']
    if not m.lower().endswith('.mp4'):
        if(w,h)!=(1080,1350):S.append(f'{m}: ukuran {w}x{h}, harus 1080x1350')
        continue
    if(w,h)!=(1080,1920):S.append(f'{m}: ukuran {w}x{h}, harus 1080x1920')
    D=float(q['format']['duration']);a,b=(20,31) if i['jenis']=='jualan' else(9,16)
    (L if a<=D<=b else P).append(f'{m}: durasi {D:.1f} detik'+('' if a<=D<=b else f', sebaiknya {a}-{b}'))
    o=run('ffmpeg','-i',f,'-vf','freezedetect=n=0.0008:d=1.2,blackdetect=d=0.2:pix_th=0.05','-an','-f','null','-')
    aw=[float(x) for x in re.findall(r'freeze_start: ([\d.]+)',o)];lm=[float(x) for x in re.findall(r'freeze_duration: ([\d.]+)',o)]
    diam=[(x,lm[n] if n<len(lm) else D-x) for n,x in enumerate(aw)]  # diam sampai akhir tidak punya durasi
    for x,y in diam:(S if y>2.5 else P).append(f'{m}: gambar diam {y:.1f} detik mulai detik {x:.1f}')
    if not diam:L.append(f'{m}: tidak ada gambar diam lebih dari 1,2 detik')
    if 'black_start' in o:S.append(f'{m}: ada layar hitam')
    if not au:S.append(f'{m}: tidak ada suara');continue
    o=run('ffmpeg','-i',f,'-af','ebur128=peak=true','-vn','-f','null','-');I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
    (L if -18<=I<=-12.5 else S).append(f'{m}: volume {I} LUFS'+('' if -18<=I<=-12.5 else ', harus -18 sampai -12,5'))
    if pk>-0.5:S.append(f'{m}: suara hampir pecah, puncak {pk} dB')
    n=d/'naskah.json'
    if i['jenis']=='jualan' and not n.is_file():S.append('naskah.json belum ada (daftar kalimat suara)')
    if n.is_file():
        kal=json.loads(n.read_text())
        for k in kal:teks('naskah',k)
        if dengar and not(A/'telinga/model.bin').is_file():P.append('model pendengar belum terpasang, suara belum diperiksa')
        elif dengar:
            import numpy as np;from faster_whisper import WhisperModel
            pcm=sp.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout
            seg,_=WhisperModel(str(A/'telinga'),device='cpu',compute_type='int8').transcribe(np.frombuffer(pcm,np.float32),language='id',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
            W=[(x.start,x.word.strip()) for s in seg for x in s.words];T=[norm(x[1]).strip() for x in W]
            print('TERDENGAR:',' '.join(x[1] for x in W))
            pos=0
            for k in kal:
                kn=norm(k);nk=len(kn.split());best=(0,pos)
                for j in range(pos,min(len(T),pos+14)):
                    for u in range(max(1,nk-2),nk+3):
                        r=difflib.SequenceMatcher(None,kn.replace(' ',''),''.join(T[j:j+u])).ratio()
                        if r>best[0]:best=(r,j,u)
                if best[0]>=.6:pos=best[1]+best[2]
                t=W[best[1]][0] if best[1]<len(W) else -1
                (L if best[0]>=.8 else P if best[0]>=.6 else S).append(f'suara "{k}" cocok {best[0]:.0%}, detik {t:.1f}'+('' if best[0]>=.8 else ' - kurang jelas terdengar mesin, dengarkan ulang'))
for a,b in(('LULUS',L),('PERHATIAN',P),('SALAH',S)):
    for x in b:print(a,x)
print(f'\nHASIL: {len(S)} salah, {len(P)} perlu perhatian, {len(L)} lulus');sys.exit(bool(S))
