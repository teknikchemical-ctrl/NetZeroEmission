"""Loop iterasi 19: Manual BRGM/KLHK pembacaan data geospasial Renops, Tabel 8: stok karbon menurut kualitas hutan (t C per ha); konversi 44/12 ke tCO2 per ha dan perbandingan dengan faktor deforestasi lembar 30 (233 dan 184 tCO2 per ha)."""
import sys,os,subprocess,re
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','papers','ReformatManualPembacaanDataGeospasialuntukRENOPSFOLUNetsink2030.pdf'),'-'],capture_output=True,text=True).stdout
i=t.find('TABEL 8 | Kualitas hutan'); a=t[i:i+1800]
for x in ('195','166','107','60','27','17','Hutan Rapat','Belukar muda','Semak'): assert x in a,x
k=44/12
v={n:c*k for n,c in (('rapat (>80 persen kanopi)',195),('sedang (50 sampai 80)',166),('rendah (30 sampai 50)',107),('sangat rendah (<30)',60),('belukar muda',27),('semak',17))}
f=lambda x:f'{x:,.0f}'.replace(',','.')
DOC='Manual pembacaan data geospasial untuk Renops FOLU Net Sink 2030 (KLHK, BRGM)'
rows=[(DOC,'Tabel 8 (hlm. 20 sampai 21); hitungan konversi','Stok karbon menurut kualitas hutan, tC per ha dan tCO2 per ha (x 44/12)',f'Hutan rapat 195 tC ({f(v["rapat (>80 persen kanopi)"])} tCO2) ; kerapatan sedang 166 ({f(v["sedang (50 sampai 80)"])}); kerapatan rendah 107 ({f(v["rendah (30 sampai 50)"])}); kerapatan sangat rendah 60 ({f(v["sangat rendah (<30)"])}); belukar tua 107; belukar agak tua 60; belukar muda 27 ({f(v["belukar muda"])}); semak 17 ({f(v["semak"])})','tC per ha; tCO2 per ha','Stok kotor kriteria kualitas hutan (peta arahan), bukan faktor emisi deforestasi neto. Faktor lembar 30 (233 tCO2 per ha deforestasi mineral; 184 degradasi; FRL kedua 2022) jauh di bawah stok hutan rapat dan setara hutan kerapatan rendah sampai sangat rendah; selisih mencerminkan penutupan lahan pengganti dan hanya sebagian stok yang hilang (K183). Status P (dokumen resmi KLHK).')]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K183','Karbon per hektare hutan mineral yang hilang','tCO2 per ha',233,'FRL kedua 2022 (UNFCCC), faktor deforestasi mineral C_Portofolio_FOLU_2030',round(166*k),'Manual BRGM Tabel 8: hutan kerapatan sedang 166 tC per ha (stok kotor); hutan rapat 195 tC = 715 tCO2',round(195*k),'Manual BRGM Tabel 8: hutan rapat 195 tC per ha x 44/12')])
L.save(P,items); print('patch_loop_015 selesai: register',nreg,'konflik sampai K',nk,{k2:round(v2) for k2,v2 in v.items()})
