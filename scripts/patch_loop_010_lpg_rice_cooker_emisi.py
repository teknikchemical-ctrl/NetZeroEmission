"""Loop iterasi 14: hitungan sederhana emisi untuk dua opsi 'Tidak ada' di A_Kesiapan_Solusi: LPG ke kompor induksi (PLN 2022) dan program rice cooker (Suntoro dkk. 2025).
Faktor: LPG 52,145 GJ per t (Zain dkk. Tabel 1) x 60,6 kgCO2e per GJ (Zain dkk. Tabel 2) = 3,160 tCO2 per t; intensitas jaringan PLN 0,774 tCO2e per MWh (PLN 2024, Tabel 11 dan 12). Semua status AC."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
S=os.path.join(os.path.dirname(__file__),'..','sources')
def txt(n): return subprocess.run(['pdftotext','-layout',os.path.join(S,n),'-'],capture_output=True,text=True).stdout
z=txt('2025_Zain-dkk_Energy-and-Emission-Changes-Industry.pdf'); assert '52.145' in z and '60.6' in z
h=txt('2024_Hilmiyati-Masadah-dkk_LPG-to-Electricity-Java-Bali.pdf'); assert '136.8' in h and '778.7' in h
r=txt('2025_Suntoro_clean_cooking_rice_cooker.pdf'); assert '342,621' in r and '127,628' in r and 342621+127628==470249
pl=txt('2025_PLN_Laporan-Pengungkapan-Iklim-2024.pdf'); assert '0,774' in pl or '0.774' in pl
ef=52.145*60.6/1000; assert abs(ef-3.1599)<0.001
g=0.774
lpg_ind=136.8*ef/1000   # MtCO2
u=470249
lo=u*1.23*12/1e6; hi=u*2.74*12/1e6; assert abs(lo-6.94)<0.01 and abs(hi-15.46)<0.01
e_lo=u*4.67*12/1e6; e_hi=u*5.49*12/1e6
co_lo=lo*ef; co_hi=hi*ef
el_lo=e_lo*g; el_hi=e_hi*g
net_lo=co_lo-el_hi; net_hi=co_hi-el_lo
f=lambda x,d=1:f'{x:,.{d}f}'.replace('.',',')
EP=' Status AC (hitungan sederhana dari angka bersumber); belum ada neraca listrik induksi untuk 1 juta kompor pada sumber, sehingga angka induksi adalah bruto.'
DOC1="LPG to induction (Hilmiyati-Mas'adah et al. 2024)"; DOC2='Rice cooker programme (Suntoro et al. 2025)'
rows=[
(DOC1,'Hitungan dari butir PLN 2022 (skala program) dan faktor Zain Tabel 1 dan 2','Emisi LPG yang dihindari oleh 1 juta kompor induksi (bruto)',f'136,8 kt LPG per tahun x {f(ef,3)} tCO2 per t (52,145 GJ per t x 60,6 kgCO2e per GJ) = {f(lpg_ind*1000,1)} ktCO2 = {f(lpg_ind,3)} MtCO2 per tahun; sekitar {f(lpg_ind/239.1*100,2)} persen selisih energi 2030 (239,1)','MtCO2 per tahun',EP+' Listrik tambahan untuk memasak belum bersumber; neto lebih rendah.'),
(DOC2,'Hitungan dari butir 440 (470.249 unit), 431, 432, 435 dan PLN 2024','Emisi neto program rice cooker pada 470.249 unit (LPG dihindari dikurangi listrik tambahan)',f'LPG dihindari {f(lo,2)} sampai {f(hi,2)} kt per tahun = {f(co_lo,1)} sampai {f(co_hi,1)} ktCO2; listrik tambahan 4,67 sampai 5,49 kWh per bulan per rumah tangga = {f(e_lo,1)} sampai {f(e_hi,1)} GWh x 0,774 tCO2e per MWh = {f(el_lo,1)} sampai {f(el_hi,1)} ktCO2; neto {f(net_lo,1)} sampai {f(net_hi,1)} ktCO2 per tahun (sekitar nol)','ktCO2 per tahun',EP+' Pengurangan kecil sehingga tidak berarti terhadap selisih 2030; neto bergantung pada intensitas jaringan (0,774 tahun 2024).'),
]
items=L.load(P); nreg=L.reg_append(items,rows)
L.save(P,items); print('patch_loop_010 selesai: register',nreg, round(lpg_ind,3),round(net_lo,1),round(net_hi,1))
