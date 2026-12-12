"""Loop iterasi 25: Riau (Paradigma 2025) RO 7 (Tabel 41 dan 42) dan RO 9 (Tabel 45)."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','papers','KajianGapAnalysisRencanaKerjaFOLUNetSinkProvinsiRiaudiLanskapSemenanjungKamparKerumutan.pdf'),'-'],capture_output=True,text=True).stdout
i=t.rfind('Tabel 41. Tutupan Hutan Alam'); a=t[i:i+3600]
for x in ('321,11','694,72','722,35','336,24','2.424,11','19.243,32','784,36','1.122,30','2.584,04','34.585,63','23.049,30','103.480,89','942,93','4.671,15','27.360,63','143.859,97','27.365,71','143.883,99'): assert x in a,x
k1=[321.11,694.72,722.35]; r1=[336.24,2424.11,19243.32]
kk=[784.36,2584.04,23049.30,942.93]; kr=[1122.30,34585.63,103480.89,4671.15]
assert abs(sum(kk)-27360.63)<0.01 and abs(sum(kr)-143859.97)<0.01
assert abs(32.33+10.79+447.05+9.41+96.94+302.06+1963.60+6783.02-9645.2)<0.01
f=lambda x:f'{x:,.2f}'.replace(',','_').replace('.',',').replace('_','.')
DOC='Gap analysis rencana kerja FOLU Net Sink Riau, Semenanjung Kampar dan Kerumutan (Nursamsu dkk. 2024, Paradigma)'
EP=' Status P (kajian LSM atas data SIGAP KLHK), bukan angka resmi nasional.'
rows=[
(DOC,'Tabel 41 dan 42 (hlm. 75 sampai 76)','RO 7 (rehabilitasi lahan kritis): tutupan pada arahan dan lahan kritis di PIAPS dan PBPH (ha)',f'Tutupan arahan RO 7: Kampar hutan sekunder 321,11, alang-alang 694,72, tutupan lain 722,35 (jumlah {f(sum(k1))}); Kerumutan 336,24; 2.424,11; 19.243,32 (jumlah {f(sum(r1))}). Lahan kritis di luar arahan: Kampar 27.360,63 (PIAPS di luar lahan kritis 23.049,30; PBPH irisan lahan kritis 2.584,04; PIAPS irisan 784,36; kawasan hutan di luar PIAPS dan PBPH 942,93); Kerumutan 143.859,97 (PIAPS di luar lahan kritis 103.480,89; PBPH irisan 34.585,63; kawasan hutan 4.671,15; PIAPS irisan 1.122,30). Potensi penambahan RO 7: 27.365,71 dan 143.883,99','ha','Jumlah tabel dicek. Potensi penambahan RO 7 (171.249,70 ha) adalah hampir 70 persen dari seluruh rekomendasi tambahan Tabel 52 (253.221,44 ha).'+EP),
(DOC,'Tabel 45 (hlm. 82)','RO 9 (hutan tanaman dan penggunaan lain): hutan sekunder pada arahan, Kampar (ha)','Jumlah hutan sekunder Kampar 9.645,2 (PBPH-RE 32,33; HKm 10,79; HD 447,05; KK 9,41; HGU 96,94; KH produksi 302,06; di luar pemangku 1.963,60; PBPH-HT 6.783,02). Kolom tutupan lain pada baris PBPH-HT dan jumlah tidak konsisten (189,747.50 dan 122,477.77 tercetak dengan pemisah campuran; jumlah kolom 39.277,17 sama dengan jumlah tujuh baris lain 39.037,42 ditambah 239,75, bukan 189.747,50)','ha','Hanya kolom hutan sekunder yang jumlahnya cocok; kolom tutupan lain tidak dipakai karena salah cetak (K186).'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K186','Tutupan lain pada arahan RO 9 Semenanjung Kampar (PBPH-HT)','ha',189747.5,'Riau Tabel 45 baris PBPH-HT (tercetak 189,747.50)',239.75,'Riau Tabel 45 baris jumlah 39.277,17 dikurangi jumlah tujuh baris lain 39.037,42 = 239,75 (hitungan AC; angka tercetak 189,747.50 tidak mungkin)',None,'')])
L.save(P,items); print('patch_loop_020 selesai: register',nreg,'konflik sampai K',nk)
