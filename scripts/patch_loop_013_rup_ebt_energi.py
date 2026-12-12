"""Loop iterasi 17: energi dan emisi tergantikan oleh tambahan EBT RUPTL 2025 sampai 2034 (surya 17,1; hidro 11,7; angin 7,2 GW; Kanugraha butir 898) dengan faktor kapasitas IEEFA Lampiran II (surya 20,5; angin darat 28,0; hidro 55,0 persen; dibaca dari tabel gambar, tidak ada pada teks PDF) dan intensitas jaringan PLN 0,774."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
k=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','papers','2025_Kanugraha_RUPTL-dan-Investasi-PLTN.pdf'),'-'],capture_output=True,text=True).stdout
for x in ('69,5','42,6','17,1','11,7','7,2'): assert x in k,x
cap={'surya':(17.1,0.205),'hidro':(11.7,0.55),'angin':(7.2,0.28)}
twh={n:c*cf*8.76 for n,(c,cf) in cap.items()}; tot=sum(twh.values()); mt=tot*0.774
f=lambda x,d=1:f'{x:,.{d}f}'.replace('.',',')
DOC='RUPTL dan investasi PLTN (Kanugraha 2025)'
rows=[(DOC,'Hitungan dari butir 898 (RUPTL 2025 sampai 2034), IEEFA Lampiran II (CF), PLN 2024 (0,774)','Energi dan emisi tergantikan oleh tambahan surya, hidro, dan angin RUPTL 2025 sampai 2034',f'Surya 17,1 GW x 20,5 persen = {f(twh["surya"])} TWh; hidro 11,7 GW x 55,0 persen = {f(twh["hidro"])} TWh; angin 7,2 GW x 28,0 persen = {f(twh["angin"])} TWh; jumlah {f(tot)} TWh per tahun x 0,774 tCO2e per MWh = {f(mt)} MtCO2 per tahun pada kapasitas penuh 2034 (bila menggantikan rata-rata jaringan)','TWh per tahun; MtCO2 per tahun','Status AC; faktor kapasitas dibaca dari tabel gambar IEEFA Lampiran II (bukan teks PDF; kalau CF lebih rendah, hasil turun sebanding). Horizon 2034, bukan 2030; tidak boleh dijumlahkan dengan butir EBT RUPTL 2021 (97,0 MtCO2, CM1 2030) karena beda edisi RUPTL dan tumpang tindih; jaringan sebenarnya bergeser dari batubara sehingga emisi per MWh yang digantikan bisa lebih tinggi dari rata-rata.')]
items=L.load(P); nreg=L.reg_append(items,rows); L.save(P,items); print('patch_loop_013 selesai: register',nreg,round(tot,1),round(mt,1))
