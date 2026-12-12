"""Loop iterasi 20: Renops Tabel 134 (luas perbaikan tata air gambut menurut pemangku, 1.674.703 ha) dibanding Tabel 2 (864 ribu ha) dan Tabel 145 (713, 864, 864). Konflik definisi luas; dampak pada C_Portofolio_FOLU_2030 baris 1 (864 x 16,83 tCO2 per ha = 14,5 Mt)."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','sources','2022_KLHK_Renops-FOLU-Net-Sink-2030.pdf'),'-'],capture_output=True,text=True).stdout
i=t.rfind('Tabel 134. Luas area pelaksanaan program aksi perbaikan tata air lahan gambut'); a=t[i:i+2200]
for x in ('718.021','956.682','1.674.703','726.784','342.276','308.263'): assert x in a,x
v=[31558,104891,308263,64,51386,7952,44909,1062,726784,13018,342276,42540]; assert sum(v)==1674703 and 718021+956682==1674703
j=t.find('Tabel 2. Target luas pelaksanaan aksi mitigasi NDC\n'); b=t[j:j+6000]; assert '864' in b and '634' in b
fk=16.83; m1=864*fk/1000; m2=1674.703*fk/1000
f=lambda x,d=1:f'{x:,.{d}f}'.replace('.',',')
RN='FOLU Net Sink 2030 operational plan (KLHK)'
rows=[(RN,'Tabel 134 (hlm. 138); Tabel 2 (hlm. 14); Tabel 145 (hlm. 152)','Luas perbaikan tata air gambut menurut tiga tabel Renops',f'Tabel 134 (NDC-CM1 dan net sink LTS): 1.674.703 ha = PBPH HT 718.021 + Pemda dan HGU 956.682; terbesar Riau 726.784, Sumatera Selatan 342.276, Kalimantan Barat 308.263. Tabel 2: kumulatif 634 (2013 sampai 2019), 864 (2024, 2029, 2030) ribu ha untuk CM1 dan CM2 (749 untuk CM2 2019). Tabel 145: 713 (2013 sampai 2020), 864, 864 ribu ha dalam tiga periode CM1','ha; 000 ha',f'Tabel 134 hampir dua kali Tabel 2 (1.674,7 ribu dibanding 864). Dengan faktor 16,83 tCO2 per ha lembar 30: {f(m1)} Mt (864 ribu ha) dibanding {f(m2)} Mt (1.674,7 ribu ha), AC; tidak diterapkan karena definisi luas belum jelas (K184). Tabel 145 untuk tata air tampak berupa nilai kumulatif, bukan tambahan per periode (berbeda dari baris lain yang dijumlahkan), sehingga pembagi biaya per hektare tata air pada butir Tabel 146 tidak bermakna.')]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K184','Luas perbaikan tata air gambut menurut Renops','000 ha',864,'Renops Tabel 2 (kumulatif 2013 sampai 2030, CM1 dan CM2) dan lembar 30 baris 1',1674.703,'Renops Tabel 134 (menurut pemangku kawasan, NDC-CM1 dan net sink LTS)',2441,'Jumlah tiga periode Tabel 145 CM1 (713 + 864 + 864); tidak sah dijumlahkan bila nilai kumulatif')])
L.save(P,items); print('patch_loop_016 selesai: register',nreg,'konflik sampai K',nk,round(m1,1),round(m2,1))
