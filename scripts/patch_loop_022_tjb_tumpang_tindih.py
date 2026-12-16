"""Loop iterasi 27: padanan pensiun ETP dan Fadiilah-Dye (CSV tim): enam stasiun Fadiilah mencakup Tanjung Jati B (unit 1-4 dan 5-6). Karena B4 (pensiun dini enam PLTU, 57,52 Mt) dan B5 (CCS TJB 5-6, 13 Mt) di C_Solusi_2030 menyentuh unit yang sama, ada risiko penghitungan ganda yang belum diselesaikan."""
import sys,os,csv
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
rows_=list(csv.DictReader(open(os.path.join(os.path.dirname(__file__),'..','data','PADANAN_PENSIUN_PLTU_ETP_FADIILAH.csv'),encoding='utf-8-sig')))
st=sorted({r['stasiun_fadiilah'] for r in rows_}); assert len(st)==6 and any('Tanjung Jati B'==s for s in st)
tjb=[r for r in rows_ if r['stasiun_fadiilah']=='Tanjung Jati B']; assert len(tjb)==2 and all(r['status_padanan']=='belum_ada_di_etp' for r in tjb)
assert [r['kapasitas_gem_mw'] for r in tjb]==['2640','2000']
sur=[r for r in rows_ if r['stasiun_fadiilah']=='Banten Suralaya']; assert (sur[0]['kapasitas_gem_mw'],sur[0]['kapasitas_etp_lampiran_1_4_mw'],sur[1]['kapasitas_gem_mw'],sur[1]['kapasitas_etp_lampiran_1_4_mw'])==('1600','1800','1800','1600')
DOC='Padanan pensiun dini ETP dan Fadiilah-Dye (hitungan tim, CSV padanan; GEM)'
EP=' Status AC dari CSV tim.'
rows=[
(DOC,'CSV data/PADANAN_PENSIUN_PLTU_ETP_FADIILAH.csv (10 kelompok unit, 6 stasiun)','Enam stasiun Fadiilah dan Dye mencakup Tanjung Jati B; unit 5 dan 6 tidak punya estimasi kompensasi ETP','Stasiun: Banten Suralaya, Tanjung Jati B, Cilacap Sumber, Paiton-2, Paiton-1, Banten Lontar. Tanjung Jati B 1 sampai 4 (2.640 MW) dan 5 dan 6 (2.000 MW) berstatus belum ada di ETP. Unit 5 dan 6 adalah dua unit yang sama dengan studi CCS ERIA (13 Mt, B5 di C_Solusi_2030)','MW','Risiko penghitungan ganda: pensiun enam stasiun (B4, 57,52 Mt) dan CCS TJB 5 dan 6 (B5, 13 Mt) menyentuh unit yang sama; emisi unit itu 9,40 sampai 12,2 Mt per tahun (K150, K167). Keputusan portofolio: satu unit hanya satu opsi (CCS atau pensiun). Belum diterapkan pada rumus lembar; dampaknya bergeser ke surya B7 (sisa selisih) sehingga persen tertutup tetap, tetapi biaya berubah (K187).'+EP),
(DOC,'CSV data/PADANAN_PENSIUN_PLTU_ETP_FADIILAH.csv (baris Banten Suralaya)','Kapasitas kelompok Suralaya 1 sampai 4 dan 5 sampai 7: GEM dibanding ETP Lampiran 1.4','GEM: Suralaya 1 sampai 4 = 1.600 MW dan 5 sampai 7 = 1.800 MW. ETP Lampiran 1.4 dan Tabel 3.1: 1 sampai 4 = 1.800 dan 5 sampai 7 = 1.600. Jumlah sama (3.400 MW)','MW','Transposisi pada ETP (Suralaya 1 sampai 4 adalah 4 x 400 MW = 1.600; 5 sampai 7 adalah 3 x 600 MW = 1.800); jumlah dan tahun pensiun 2027 tidak berubah.'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K187','Tumpang tindih opsi pada unit Tanjung Jati B 5 dan 6','MtCO2 per tahun',13.0,'C_Solusi_2030 B5: CCS TJB dua unit (tangkapan desain ERIA)',9.404,'Prabowo dan Dalimi Tabel 5: emisi dua unit (dapat juga dihitung dalam B4 bila TJB termasuk enam stasiun Fadiilah dan Dye; aktual 12,2 Mt, K167)',12.2,'ERIA aktual 1 Okt 2022 sampai 30 Sep 2023 (K167)')])
L.save(P,items); print('patch_loop_022 selesai: register',nreg,'konflik sampai K',nk)
