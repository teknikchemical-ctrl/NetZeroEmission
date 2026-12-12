"""Loop iterasi 15: PLTN dalam RUPTL (dua unit 250 MW, 2032 sampai 2033; Kanugraha 2025) sebagai opsi A_Kesiapan_Solusi baris 11 'Tidak ada'. Hitungan sederhana: 500 MW x faktor kapasitas x 8.760 jam x intensitas jaringan PLN 0,774."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
k=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','papers','2025_Kanugraha_RUPTL-dan-Investasi-PLTN.pdf'),'-'],capture_output=True,text=True).stdout
assert '500 MW' in k and '250 MW' in k and '2032' in k
pl=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','sources','2025_PLN_Laporan-Pengungkapan-Iklim-2024.pdf'),'-'],capture_output=True,text=True).stdout; assert '0,774' in pl or '0.774' in pl
cf=0.85; g=0.774
twh=0.5*cf*8760/1000; mt=twh*g; assert abs(twh-3.723)<0.001
f=lambda x,d=2:f'{x:,.{d}f}'.replace('.',',')
DOC='RUPTL dan investasi PLTN (Kanugraha 2025)'
rows=[(DOC,'Hitungan dari jadwal RUPTL (hlm. 2480), faktor kapasitas IEEFA Lampiran II, intensitas PLN 2024','Emisi pembangkitan yang digantikan PLTN dua unit 250 MW (500 MW)',f'2030: 0 (jendela operasi 2032 sampai 2033). Setelah beroperasi: 500 MW x 85 persen x 8.760 jam = {f(twh,3)} TWh per tahun x 0,774 tCO2e per MWh = {f(mt,2)} MtCO2 per tahun bila menggantikan rata-rata jaringan','MtCO2 per tahun','Status AC; faktor kapasitas 85,0 persen dibaca dari tabel gambar IEEFA Lampiran II (tidak ada pada teks PDF; sama dengan butir 347). Di luar horizon 2030; PLTN pertama masih rencana dan investasi USD 5 sampai 10 miliar dengan konstruksi 8 sampai 12 tahun, sehingga jadwal 2032 sampai 2033 berisiko. Hasil bergantung pada pembangkit yang digantikan (batubara lebih tinggi daripada rata-rata jaringan).')]
items=L.load(P); nreg=L.reg_append(items,rows); L.save(P,items); print('patch_loop_011 selesai: register',nreg,round(mt,2))
