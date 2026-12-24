# Potongan HTML untuk konten bergaya surat "Kepada Yth."
A='../../aset/'
B,K,M,P='#4B132B','#F16464','#FCEDEF','#FAF8F7'
# perangko digambar sesuai tamunya, 256x328
GB={
'kabar':(K,f'<path d="M44 84h168a18 18 0 0 1 18 18v108a18 18 0 0 1-18 18h-92l-46 44v-44H44a18 18 0 0 1-18-18V102a18 18 0 0 1 18-18z" fill="{P}"/><path d="M128 202c-52-34-46-74-20-74 11 0 18 8 20 15 2-7 9-15 20-15 26 0 32 40-20 74z" fill="{B}"/>'),
'tanya':(B,f'<text x="128" y="262" text-anchor="middle" font-size="290" font-weight="700" fill="{K}">?</text>'),
'makan':(K,f'<circle cx="128" cy="164" r="66" fill="{P}"/><circle cx="128" cy="164" r="42" fill="{M}"/><g fill="none" stroke="{B}" stroke-width="11" stroke-linecap="round"><path d="M34 84v42q0 14 0 14v106M20 84v34q0 14 14 14t14-14V84M222 140v106"/></g><ellipse cx="222" cy="110" rx="16" ry="30" fill="{B}"/>'),
'rumah':(K,f'<path d="M34 164l94-86 94 86z" fill="{B}"/><path d="M56 164h144v96H56z" fill="{P}"/><path d="M108 196h40v64h-40z" fill="{B}"/><path d="M0 260h256v68H0z" fill="{M}"/>')}
def perangko(j,st=''):
    bg,g=GB[j]
    return f'<div class="perangko" style="{st}"><svg viewBox="0 0 256 328" preserveAspectRatio="xMidYMid slice"><path d="M0 0h256v328H0z" fill="{bg}"/>{g}</svg></div>'
def cap(t='NIKAH',st=''):
    gel=''.join(f'<path d="M150 {52+i*24}q18-14 36 0t36 0t36 0t36 0"/>' for i in range(5))
    return f'<svg class="cap" style="{st}" viewBox="0 0 300 200" fill="none" stroke="currentColor" stroke-width="4"><circle cx="86" cy="100" r="78"/><circle cx="86" cy="100" r="58"/>{gel}<text x="86" y="110" text-anchor="middle" fill="currentColor" stroke="none" font-size="{30 if len(t)<6 else 20}" font-weight="700">{t}</text></svg>'
def logo(putih,st=''):
    return f'<img src="{A}invitwed-logo-utama.webp" class="{"putih" if putih else ""}" style="{st}">'
def hal(isi,css='',kls=''):
    return f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="../../alat/gaya.css"><link rel="stylesheet" href="../../alat/amplop.css"><style>{css}</style><body class="{kls}">{isi}</body>'
