"""Loop iterasi 7: ETP/UNOPS (Oktober 2023) Tabel 5.1 (emisi skenario), Tabel 3.2 dan 2.1 (volume dan kapasitas pensiun). Angka diperiksa pada teks PDF."""
import sys,os,re,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
pdf=os.path.join(os.path.dirname(__file__),'..','sources','2023_Studi-Implikasi-Fiskal-Pensiun-Dini-PLTU.pdf')
t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
i=t.find('Table 5.1 Emissions generated in each scenario and its reduction against Baseline scenario\n'); T51=t[i:i+900]
for x in ('1,076','801','834','913','672','111','426','500','396','39','2,421','951','1,657','1,840','-61%','-32%','-24%','63% reduction'):
    assert x in (T51 if x!='63% reduction' else t),x
j=t.find('Table 3.2 Total generation and installed capacity to be retired by 2040 to meet ETP NZE\n'); T32=t[j:j+1200]
for x in ('73,188','14.8','23,172','2.0','7,178','7,202','110,740','18.3'): assert x in T32,x
k=t.find('Table 2.1 Annual coal-fired generation to be retired in each milestone of the roadmap.\n'); T21=t[k:k+700]
for x in ('83,430','4,570','22,740','110,740'): assert x in T21,x
assert 73188+23172+7178+7202==110740
red=1076-801; avg=red/8; assert red==275
tot=2421-951; pct=tot/2421*100; assert abs(pct-60.7)<0.1
DOC='Studi implikasi fiskal pensiun dini PLTU (ETP/UNOPS, Oktober 2023)'
EP=' Status E (kajian pihak ketiga), tidak dijumlahkan dengan CM1 atau CM2 resmi.'
rows=[
(DOC,'Tabel 5.1 (hlm. 72)','Emisi 32 PLTU ditambah energi pengganti menurut skenario, MtCO2e (2023 sampai 2030; 2031 sampai 2035; 2036 sampai 2040; total)','Baseline 1.076; 672; 672; 2.421. ETP NZE 801; 111; 39; 951. PLTU berusia 30 tahun 834; 426; 396; 1.657. PLTU berusia 35 tahun 913; 500; 426; 1.840. Pengurangan terhadap baseline: NZE 61 persen, usia 30 32 persen, usia 35 24 persen','MtCO2e','Teks hlm. 72 menulis "63%" untuk NZE, tabel menulis 61 persen; hitungan (2.421 dikurangi 951) dibagi 2.421 = 60,7 persen (K176).'+EP),
(DOC,'Hitungan dari Tabel 5.1','Pengurangan emisi ETP NZE terhadap baseline, 2023 sampai 2030',f'1.076 dikurangi 801 = {red} MtCO2e kumulatif delapan tahun, rata-rata {avg:.1f} MtCO2e per tahun; usia 30: 242 kumulatif (30,3 per tahun); usia 35: 163 kumulatif (20,4 per tahun)','MtCO2e','Hitungan AC. Rata-rata kumulatif, bukan nilai tahun 2030; lingkup 32 PLTU ditambah energi pengganti. Pembanding kasar terhadap pensiun dini CM2 resmi 36 Mt per tahun.'+EP),
(DOC,'Tabel 3.2 (hlm. 44)','Pembangkitan batubara yang diganti dan kapasitas yang pensiun menurut periode','2023 sampai 2030: 73.188 GWh per tahun dan 14,8 GW; 2031 sampai 2035: 23.172 GWh dan 2,0 GW; 2036 sampai 2040: 7.178 GWh dan 0,1 GW, ditambah 7.202 GWh dan 1,4 GW di luar 32 PLTU; total 110.740 GWh dan 18,3 GW','GWh per tahun; GW','Jumlah GWh dicek: 73.188 + 23.172 + 7.178 + 7.202 = 110.740. Tabel 2.1 (hlm. 18) memakai pembagian lain: 83.430 (2021 sampai 2030), 4.570 (2030 sampai 2035), 22.740 (2035 sampai 2040), total 110.740 (K177).'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[
('K176','Pengurangan emisi ETP NZE terhadap baseline 2023 sampai 2040','persen',63,'ETP/UNOPS 2023 teks hlm. 72',round(pct,1),'ETP/UNOPS Tabel 5.1 (-61 persen) dan hitungan 2.421 dan 951',None,''),
('K177','Pembangkitan batubara yang diganti sampai 2030 (ETP NZE)','GWh per tahun',83430,'ETP/UNOPS Tabel 2.1 (2021 sampai 2030)',73188,'ETP/UNOPS Tabel 3.2 (2023 sampai 2030); total keseluruhan sama 110.740',None,'')])
L.save(P,items); print('patch_loop_005 selesai: register',nreg,'konflik sampai K',nk)
