"""Loop iterasi 26: ETP/UNOPS Tabel 3.1 (urutan pensiun 32 PLTU menurut tahun, indikatif) dijumlahkan per tahun dan diuji terhadap Tabel 3.2."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','sources','2023_Studi-Implikasi-Fiskal-Pensiun-Dini-PLTU.pdf'),'-'],capture_output=True,text=True).stdout
i=t.rfind('Table 3.1 Results of framework in order by years of retirement\n'); a=t[i:i+4500]
for x in ('Ombilin Unit 1','Suralaya Unit','1800','1600','Paiton Unit 5','1220','Pelabuhan','1050','Indramayu','990','indicative'): assert x in a,x
sch={2023:[200,60,230],2024:[380,14,200,260],2025:[600,200,220],2026:[224,400],2027:[625,1800,1600,630,600],2028:[240,660,630],2029:[945,800,660,700],2030:[1220,660],2033:[1050],2035:[990],2036:[14,14],2037:[55,50]}
y={k:sum(v) for k,v in sch.items()}
a30=sum(v for k,v in y.items() if k<=2030); a35=sum(v for k,v in y.items() if 2031<=k<=2035); a40=sum(v for k,v in y.items() if k>=2036)
assert a30==14758 and a35==2040 and a40==133
assert abs(a30/1000-14.8)<0.05 and abs(a35/1000-2.0)<0.05 and abs((a30+a35+a40)/1000+1.4-18.3)<0.05
f=lambda x:f'{x:,}'.replace(',','.')
DOC='Studi implikasi fiskal pensiun dini PLTU (ETP/UNOPS, Oktober 2023)'
rows=[(DOC,'Tabel 3.1 (hlm. 42 sampai 43), dijumlahkan per tahun; diuji terhadap Tabel 3.2 (hlm. 44)','Urutan indikatif pensiun 32 PLTU dan kapasitas per tahun pensiun (MW)','; '.join(f'{k} {f(v)}' for k,v in y.items())+f'. Sampai 2030 {f(a30)} MW (Tabel 3.2: 14,8 GW); 2031 sampai 2035 {f(a35)} (2,0 GW); 2036 sampai 2040 {f(a40)} (0,1 GW); ditambah 1,4 GW di luar 32 PLTU = 18,3 GW','MW','Jumlah dihitung (AC) dari pembagian nama unit pada tabel dua kolom, cocok dengan Tabel 3.2. Tahun 2027 saja 5.255 MW (35,6 persen kapasitas sampai 2030): Suralaya 1 sampai 4 (1.800), 5 sampai 7 (1.600), dan 8 (625) berjumlah 4.025 MW, ditambah Pacitan 630 dan Labuan 600. Sumber menyatakan urutan indikatif karena keterbatasan data, bukan rekomendasi; tahun adalah ilustrasi. Status E, tidak dijumlahkan dengan CM2 resmi.')]
items=L.load(P); nreg=L.reg_append(items,rows); L.save(P,items); print('patch_loop_021 selesai: register',nreg,y,round(5255/a30*100,1))
