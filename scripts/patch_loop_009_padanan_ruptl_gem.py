"""Loop iterasi 13: padanan RUPTL dan GEM untuk 9 kelompok PLTU baru (CSV tim data/PADANAN_PLTU_RUPTL_GEM.csv). Semua angka dihitung dari CSV; status GEM menurut snapshot Juli 2026 pada CSV."""
import sys,os,csv,collections
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
rows_=list(csv.DictReader(open(os.path.join(os.path.dirname(__file__),'..','data','PADANAN_PLTU_RUPTL_GEM.csv'),encoding='utf-8-sig')))
assert len(rows_)==18
pr={}
for x in rows_: pr[x['proyek_ruplt']]=float(x['mw_ruplt'])
st=collections.defaultdict(float); gm=collections.defaultdict(float)
for x in rows_: st[x['status_gem']]+=float(x['mw_gem']); gm[x['proyek_ruplt']]+=float(x['mw_gem'])
tr=sum(pr.values()); tg=sum(st.values()); assert tr==4700 and tg==4800
assert st['operating']==2800 and st['construction']==500 and st['permitted']==600 and st['pre-permit']==600 and st['shelved']==300
assert pr['Sumsel-1']==600 and gm['Sumsel-1']==700 and pr['Sumut-1']==300 and gm['Sumut-1']==300
belum=st['permitted']+st['pre-permit']+st['shelved']; pb=belum/tg*100; assert belum==1500
f=lambda x:f'{x:,.0f}'.replace(',','.')
DOC='Padanan RUPTL dan GEM, PLTU baru dalam garis dasar (hitungan tim, CSV padanan; GEM snapshot Juli 2026)'
EP=' Status AC dari CSV tim; status GEM adalah pihak ketiga (E), tidak dijumlahkan dengan CM1 atau CM2 resmi.'
rows=[
(DOC,'CSV data/PADANAN_PLTU_RUPTL_GEM.csv (18 unit)','Kapasitas PLTU baru RUPTL (9 kelompok, kategori komitmen) dibanding unit GEM',f'RUPTL {f(tr)} MW: Suralaya 9 dan 10 2.000; Sumsel-1, Jambi-1, Jambi-2 masing-masing 600; Sumbagsel-1 dan Sumut-1 masing-masing 300; Parit Baru, Palu 3, Lombok FTP2 masing-masing 100. GEM {f(tg)} MW (selisih hanya Sumsel-1: 2 x 350 = 700 dibanding 600)','MW','Selisih +100 MW berasal dari basis netto dibanding kapasitas unit (K180).'+EP),
(DOC,'CSV data/PADANAN_PLTU_RUPTL_GEM.csv (kolom status_gem)','Status GEM untuk kapasitas PLTU baru yang dicatat sebagai komitmen RUPTL (MW unit GEM)',f'Beroperasi {f(st["operating"])}; konstruksi {f(st["construction"])}; berizin {f(st["permitted"])} (Jambi-1); pra-izin {f(st["pre-permit"])} (Jambi-2); ditangguhkan {f(st["shelved"])} (Sumut-1). Belum konstruksi {f(belum)} MW = {pb:.1f} persen dari {f(tg)}','MW','Hitungan AC. Kapasitas yang belum konstruksi (1.500 MW) berisiko tidak masuk garis dasar 2030; pengaruh emisi belum dihitung karena faktor kapasitas dan emisi unit belum bersumber pada CSV (kolom kosong).'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[
('K180','Kapasitas PLTU Sumsel-1','MW',600,'RUPTL Tabel 5.82 (kelompok komitmen)',700,'GEM Sumsel-1: dua unit masing-masing 350 MW (beroperasi 2025)',None,''),
('K181','Kapasitas PLTU Sumut-1 yang dihitung dalam garis dasar','MW',300,'RUPTL 2028 (kelompok komitmen, kerja sama lintas wilayah usaha)',0,'GEM: ditangguhkan (shelved), dua unit 150 MW',None,'')])
L.save(P,items); print('patch_loop_009 selesai: register',nreg,'konflik sampai K',nk)
