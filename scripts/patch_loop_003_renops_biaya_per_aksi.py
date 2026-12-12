"""Loop iterasi 4: Renops Tabel 145 (luas 2025-2030, CM1 dan LCCP) dan Tabel 146 (kebutuhan pendanaan 2025-2030) menjadi biaya per hektare per aksi.
Hitungan: Rp triliun dibagi luas LCCP 2025-2030 (000 ha), kurs 16.400 (kurs sama dengan K149). Basis LCCP adalah asumsi (A): Tabel 146 menyatakan kebutuhan untuk skenario LCCP.
Tiap angka sumber diperiksa pada teks PDF (pdftotext)."""
import sys,os,re,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
pdf=os.path.join(os.path.dirname(__file__),'..','sources','2022_KLHK_Renops-FOLU-Net-Sink-2030.pdf')
txt=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
i=txt.rfind('Tabel 145. Target Aksi Mitigasi'); j=txt.find('Tabel 146. Tabel Kebutuhan',i); k=txt.find('RPJMN',j)
T145=txt[i:j]; T146=txt[j:k+40]
def row(t,label):
    m=re.search(r'^\s*'+re.escape(label)+r'\s+(.*)$',t,re.M); assert m,label; return m.group(1).split()
# Tabel 146: kolom 2020-2024, 2025-2030, total
c146={a:[float(x.replace(',','.')) for x in row(T146,a)[:3]] for a in ('Def mineral','Def gambut','Deg mineral','Deg gambut','HT','PHL','PCK rotasi','PCK non rotasi','Tata air','Restorasi gambut','Total')}
num=lambda s:float(s.replace('.',''))
def a145(label):  # enam kolom: CM1 3 periode, LCCP 3 periode
    v=row(T145,label); return [num(x) for x in v[:6]]
a={'Def mineral':a145('Penurunan Deforestasi mineral'),'Def gambut':a145('Penurunan Deforestasi gambut'),'HT':a145('PBPH HT4'),'PHL':a145('PHL3'),
   'PCK non rotasi':a145('RHL tanpa rotasi5'),'PCK rotasi':a145('RHL dengan rotasi5'),'Tata air':a145('Pengelolaan tata air gambut'),'Restorasi gambut':a145('Restorasi gambut')}
deg=row(T145,'Penurunan Degradasi hutan konsesi2'); degL=[num(x) for x in deg[-3:]]
# periksa jumlah Tabel 146
tot=sum(c146[x][1] for x in c146 if x!='Total'); assert abs(tot-c146['Total'][1])<0.02,(tot,c146['Total'])
KURS=16400
def usd(act): return c146[act][1]*1e12/(a[act][5]*1e3)/KURS
out={x:usd(x) for x in a}
degall=(c146['Deg mineral'][1]+c146['Deg gambut'][1])*1e12/(degL[2]*1e3)/KURS
f=lambda x,d=0:f'{x:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.')
RN='FOLU Net Sink 2030 operational plan (KLHK)'
EP=' Status A untuk basis penyebut: kebutuhan Tabel 146 dianggap untuk luas skenario LCCP (Tabel 145 kolom 2025 sampai 2030); kurs Rp16.400 per USD sama dengan K149. Renops hlm. 154: standar biaya peta jalan NDC (KLHK 2019), total biaya daur hidup Rp204,02 triliun untuk 2020 sampai 2030 (Rp18,55 triliun per tahun); jadi angka ini biaya daur hidup per aksi, bukan anggaran sekali.'
rows=[
(RN,'Tabel 146 (hlm. 153 sampai 154)','Biaya daur hidup per aksi menurut Renops (disebut kebutuhan pendanaan), 2025 sampai 2030 (Rp triliun)',f'Deforestasi mineral 36,75; deforestasi gambut 5,05; degradasi mineral 14,79; degradasi gambut 1,24; hutan tanaman 41,76; PHL 0,49; rehabilitasi rotasi 3,73; non rotasi 1,76; tata air 0,03; restorasi gambut 4,78; total 110,39 (2020 sampai 2024: 93,63; total 204,02; RPJMN 2020 sampai 2024: 19,61)','Rp triliun','Sasaran skenario LCCP; kesenjangan dana disebut Rp74 triliun (Rp14,8 triliun per tahun). Jumlah baris dicek: 110,39.'),
(RN,'Tabel 145 (hlm. 152)','Target luas aksi LCCP dan CM1, 2025 sampai 2030 (000 ha)',f'LCCP/CM1: deforestasi mineral 1.019/2.136; deforestasi gambut 65/20; degradasi konsesi 578/NA; PHL 2.207/3.058; hutan tanaman tambahan 1.920/1.920; RHL tanpa rotasi 753/623; RHL rotasi 836/1.038; tata air gambut 946/864; restorasi gambut 728/419; integrasi ternak 812/NA','000 ha','Hutan tanaman tambahan; total kumulatif HT 11,227 juta ha pada 2030.'),
(RN,'Hitungan dari Tabel 145 dan 146','Biaya pendanaan per hektare per aksi LCCP, 2025 sampai 2030',f'USD per ha: deforestasi mineral {f(out["Def mineral"])}; deforestasi gambut {f(out["Def gambut"])}; hutan tanaman {f(out["HT"])}; PHL {f(out["PHL"])}; rehabilitasi rotasi {f(out["PCK rotasi"])}; non rotasi {f(out["PCK non rotasi"])}; tata air gambut {f(out["Tata air"],1)}; restorasi gambut {f(out["Restorasi gambut"])}; degradasi (mineral dan gambut, luas konsesi 578) {f(degall)}','USD per ha',EP+' Restorasi gambut 400 cocok dengan K149.'),
]
nreg=L.reg_append(items:=L.load(P),rows)
nk=L.kon_append(items,[('K173','Biaya pendanaan restorasi gambut menurut basis luas','USD per ha',round(out['Restorasi gambut'],2),'Renops Tabel 146 (Rp4,78 triliun) per luas LCCP 2025 sampai 2030 728.000 ha',round(c146['Restorasi gambut'][2]*1e12/1307e3/1e0/KURS,2),'Renops Tabel 146 total 2020 sampai 2030 (Rp9,54 triliun) per 1.307.000 ha (periode tidak sejajar)',None,'')])
L.save(P,items); print('patch_loop_003 selesai: register',nreg,'konflik sampai K',nk); print({k:round(v) for k,v in out.items()},round(degall))
