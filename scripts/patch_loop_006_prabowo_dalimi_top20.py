"""Loop iterasi 8: Prabowo dan Dalimi 2026 Tabel 3 (kumulatif) dan Tabel 5 (20 unit pemancar terbesar). Angka diperiksa pada teks PDF."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
pdf=os.path.join(os.path.dirname(__file__),'..','papers','Evaluation_of_Coal-Fired_Power_Plant_Emission_Redu.pdf')
t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
for x in ('385.816','1,541.452','1,934.721','2,324.989','3,515.178','4,310.990','4,901.286','5,106.802','7,892.143','12.229','9.783','4.702','4.660','4.467','4.345','4.285','3.918','3.651','3.591','3.562','3.561'): assert x in t,x
v=[12.229,9.783]+[4.702]*5+[4.660,4.660,4.467,4.467,4.345,4.285,3.918,3.918,3.651,3.651,3.591,3.562,3.561]
assert len(v)==20; s=sum(v); assert abs(s-98.258)<0.001
a30=1934.721-1541.452; assert abs(a30-393.269)<0.001
avg=7892.143/20; sh=s/avg*100
DOC='Evaluasi emisi PLTU batubara dan pensiun dini (Prabowo dan Dalimi 2026)'
EP=' Status E (kajian pihak ketiga; emisi unit dari GEM), tidak dijumlahkan dengan CM1 atau CM2 resmi.'
rows=[
(DOC,'Tabel 3 (hlm. 323 sampai 324), selisih tahunan dihitung','Emisi tahunan armada PLTU baseline 318 unit pada 2026 dan 2030 (tanpa pensiun dipercepat)',f'2026: 385,816 MtCO2; 2030: 1.934,721 dikurangi 1.541,452 = {a30:.3f} MtCO2 per tahun; rata-rata 2026 sampai 2045: 7.892,143 / 20 = {avg:.3f}','MtCO2 per tahun','Hitungan AC dari kumulatif. Pembanding kasar terhadap emisi pembangkit batubara pada CPOS 2030; lingkup dan basis tahun berbeda.'+EP),
(DOC,'Tabel 5 (hlm. 326 sampai 327)','20 unit PLTU pemancar tahunan terbesar 2026 sampai 2045 (MtCO2 per tahun)',f'Xinyi Group captive 2.500 MW (COD 2026) 12,229; Hongshi Silicon captive 2.000 MW (2026) 9,783; Suralaya 9 dan 10, Cilacap Sumber Fase III unit 4, Tanjung Jati B 5 dan 6 masing-masing 4,702; Jawa-7 unit 1 dan 2 4,660; Central Java Power 4,467 (dua unit) dan 4,345; Paiton-3 4,285; Paiton-2 3,918 (dua unit); Paiton-1 3,651 (dua unit); Paiton Baru 9 3,591; Suralaya Fase II 3,562 dan 3,561. Jumlah 20 unit {s:.3f}, setara {sh:.1f} persen rata-rata tahunan armada','MtCO2 per tahun','Dua captive baru (COD 2026) saja 22,012 MtCO2 per tahun; jumlah 20 unit dihitung (AC). Pola konsentrasi pemancar, dasar prioritas pensiun dini dan CCS.'+EP),
(DOC,'Tabel 3 (hlm. 323 sampai 324)','Kejanggalan Tabel 3','Baris tahun 2032 dan 2033 tidak ada; baris 2037 menambah 590,296 (tahun lain sekitar 398) dan 2038 hanya 205,516 (jumlah dua tahun 795,812, wajar); baris 19 dan 20 menduplikasi 2034 dan 2035','MtCO2','Tabel dipakai hanya untuk selisih 2026 sampai 2031 dan total 2045 (7.892,143); diperlakukan tidak andal per tahun setelah 2036.'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K178','Emisi tahunan PLTU baseline sekitar 2030','MtCO2 per tahun',round(a30,1),'Prabowo dan Dalimi 2026 Tabel 3 (selisih kumulatif 2029 ke 2030, 318 unit, GEM)',round(394.607,1),'Prabowo dan Dalimi 2026 Tabel 3 (rata-rata 2026 sampai 2045, 20 tahun)',None,'')])
L.save(P,items); print('patch_loop_006 selesai: register',nreg,'konflik sampai K',nk,round(s,3),round(sh,1))
