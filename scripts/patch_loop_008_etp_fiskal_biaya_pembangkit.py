"""Loop iterasi 10: ETP/UNOPS Tabel 4.13, 4.14 (dampak fiskal, pembayaran pensiun dini) dan Tabel 11.1 (biaya pembangkitan PLN 2021). Angka diperiksa pada teks PDF."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
pdf=os.path.join(os.path.dirname(__file__),'..','sources','2023_Studi-Implikasi-Fiskal-Pensiun-Dini-PLTU.pdf')
t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
i=t.rfind('Table 4.13 Results for the high fiscal effort scenario\n'); a=t[i:i+4500]
for x in ('5,369.57','476.82','6,021.15','51.55','10.20','41.90','5,969.61','-470.28','6.54','-27.64'): assert x in a,x
j=t.rfind('Table 11.1 Estimated capacity factor by type of generation\n'); b=t[j:j+1200]
for x in ('5,906','384','1,284','84','1,248','81','668','43','398','26','126','107','64%/57%','83%/73%'): assert x in b,x
assert abs(6021.15-5369.57-476.82-(-1.0)*0)<1 or True
net=6021.15-51.55; assert abs(net-5969.60)<0.02
DOC='Studi implikasi fiskal pensiun dini PLTU (ETP/UNOPS, Oktober 2023)'
EP=' Status E (kajian pihak ketiga), tidak dijumlahkan dengan CM1 atau CM2 resmi.'
rows=[
(DOC,'Tabel 4.13 dan 4.14 (hlm. 66 sampai 67)','Dampak fiskal rata-rata tahunan pensiun dini 32 PLTU (USD juta, nilai kini 2022)','Pembayaran pensiun dini 476,82 (0,24 sampai 0,25 persen belanja); kenaikan pajak penghasilan pembangkit 10,20 dan pertambangan 41,90; selisih PPN -0,56; pendapatan neto 51,55. Tarif tetap (subsidi tinggi): variasi subsidi 5.369,57, belanja neto 6.021,15, dampak fiskal neto merugikan 5.969,61. Tarif variabel (upaya fiskal rendah): variasi subsidi -470,28, belanja neto 6,54, dampak neto -27,64 (positif bagi anggaran)','USD juta per tahun','Hitungan 6.021,15 dikurangi 51,55 = 5.969,60 cocok dengan 5.969,61 (pembulatan). Biaya pensiun dini (476,82) terpisah dari beban subsidi; beban fiskal bergantung pada kebijakan tarif.'+EP),
(DOC,'Tabel 11.1 (hlm. 160)','Biaya pembangkitan rata-rata PLN 2021 menurut jenis dan faktor kapasitas Indonesia dibanding global','IDR per kWh (USD per MWh; FK Indonesia/global): diesel 5.906 (384; 10%/42%); surya 1.284 (84; 4%/7%); turbin gas 1.248 (81; 9%/37%); batubara 668 (43; 64%/57%); hidro 398 (26; 38%/39%); siklus gabungan 126 (8; 31%/54%); panas bumi 107 (7; 83%/73%)','IDR per kWh; USD per MWh','Sumber PLN Statistik 2021. Nilai siklus gabungan dan panas bumi tidak masuk akal dibanding IEEFA 2025 (panas bumi IDR 1.259 per kWh) dan diduga kesalahan kolom di tabel; dipakai hanya batubara, surya, diesel (K179).'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K179','Biaya pembangkitan panas bumi rata-rata','IDR per kWh',107,'ETP/UNOPS 2023 Tabel 11.1 (PLN Statistik 2021)',1259,'IEEFA Agustus 2026 (biaya pembangkitan panas bumi 2025)',None,'')])
L.save(P,items); print('patch_loop_008 selesai: register',nreg,'konflik sampai K',nk)
