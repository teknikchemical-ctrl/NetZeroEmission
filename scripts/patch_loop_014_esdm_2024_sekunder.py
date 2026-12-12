"""Loop iterasi 18: realisasi sektor energi 2024 menurut pemberitaan (Antara, Kompas, Emitennews; hasil pencarian web). Sumber primer ESDM ditolak proksi (403), jadi angka berstatus E sekunder dan BELUM diverifikasi pada dokumen asli."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
assert abs(30.25+15.18+74.73-120.16)<0.01
DOC='Realisasi penurunan emisi sektor energi 2024 (pemberitaan: Antara, Kompas, Emitennews; hasil pencarian web 12 Des 2026)'
rows=[(DOC,'Ringkasan hasil pencarian; teks asli tidak dibaca (host ESDM, Antara, Kompas, Emitennews ditolak proksi 403)','Realisasi penurunan emisi sektor energi 2024 dan rinciannya','Total 147,61 MtCO2e (target 142); efisiensi energi 30,25; bahan bakar rendah karbon 15,18 (satu laporan 15,16); energi baru terbarukan 74,73; sasaran sektor energi 2030 358 MtCO2','MtCO2e','Status E sekunder: BELUM diverifikasi pada dokumen ESDM. Jumlah tiga rincian 120,16 dibanding total 147,61: selisih 27,45 tidak dirinci pada ringkasan (mungkin pembangkit bersih atau lainnya). Satuan CO2 atau CO2e berbeda antar laporan. Lihat K151 dan K182. Tidak dijumlahkan dengan CM1 atau CM2 resmi.')]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K182','Realisasi pengurangan emisi efisiensi energi sektor energi','MtCO2e',30.0,'ESDM via Kabarbursa 24 April 2026 (K151; periode tidak jelas)',30.25,'Pemberitaan realisasi 2024 (Antara, Kompas, Emitennews; sekunder, belum diverifikasi)',31.87,'ESDM via ECCJ 13 November 2024 (K151; tahun antara tidak berlabel)')])
L.save(P,items); print('patch_loop_014 selesai: register',nreg,'konflik sampai K',nk)
