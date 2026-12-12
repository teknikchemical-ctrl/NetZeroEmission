"""Loop iterasi 5: uji silang biaya per tCO2 aksi FOLU. Biaya pendanaan Renops per ha (patch_loop_003) dibagi faktor tCO2 per ha yang dipakai C_Portofolio_FOLU_2030 (Tabel 30.B), dibanding biaya siklus hidup di Tabel 30.C. Hitungan murni (AC); faktor dan biaya lama diambil dari lembar."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
KURS=16400
ha={'Def mineral':(36.75,1019),'Def gambut':(5.05,65),'Deg':(14.79+1.24,578),'HT':(41.76,1920),'PHL':(0.49,2207),'PCK rotasi':(3.73,836),'PCK non rotasi':(1.76,753),'Tata air':(0.03,946),'Restorasi gambut':(4.78,728)}
usd={k:t*1e12/(a*1e3)/KURS for k,(t,a) in ha.items()}
fak={'Def mineral':233,'Def gambut':50.82,'Deg':184,'HT':16.544,'PHL':3.96366743119266,'PCK rotasi':5.85933333333333,'PCK non rotasi':5.85933333333333,'Tata air':16.83,'Restorasi gambut':45.5033333333333}
per={k:usd[k]/fak[k] for k in usd}
lama={'Def mineral':2.79545454545455,'Def gambut':0.297272727272727,'Deg':1.67181818181818,'HT':72.06,'PHL':0.199090909090909,'PCK rotasi':8.32363636363636,'PCK non rotasi':8.32363636363636,'Tata air':0.09,'Restorasi gambut':0.695454545454545}
f=lambda x:f'{x:,.2f}'.replace(',','_').replace('.',',').replace('_','.')
nm={'Def mineral':'deforestasi mineral','Def gambut':'deforestasi gambut','Deg':'degradasi hutan (konsesi)','HT':'hutan tanaman','PHL':'PHL','PCK rotasi':'rehabilitasi rotasi','PCK non rotasi':'rehabilitasi tanpa rotasi','Tata air':'tata air gambut','Restorasi gambut':'restorasi gambut'}
RN='FOLU Net Sink 2030 operational plan (KLHK)'
txt='; '.join(f'{nm[k]} {f(per[k])} (lembar 30: {f(lama[k])})' for k in per)
rows=[(RN,'Hitungan dari Tabel 145 dan 146 serta faktor C_Portofolio_FOLU_2030 (Tabel 30.B)','Uji silang biaya per tCO2 aksi FOLU: pendanaan Renops per ha dibagi faktor tCO2 per ha',f'USD per tCO2 (pendanaan Renops / faktor; dalam kurung biaya Tabel 30.C): {txt}','USD per tCO2','Status A: biaya daur hidup Renops (hlm. 154: standar biaya peta jalan NDC 2019) 2025 sampai 2030 dibagi tCO2 per ha lembar 30 tanpa penyesuaian waktu antara luas dan faktor (stok atau per tahun menurut baris faktor); keduanya berbasis daur hidup tetapi dengan faktor berbeda. Penghindaran deforestasi dan degradasi 3 sampai 300 kali lebih mahal daripada Tabel 30.C; hutan tanaman setara.')]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[
('K174','Biaya penghindaran deforestasi mineral per tCO2','USD per tCO2',round(lama['Def mineral'],2),'C_Portofolio_FOLU_2030 Tabel 30.C (biaya per tCO2 dari sumber lembar)',round(per['Def mineral'],2),'Renops Tabel 146 per luas LCCP dibagi faktor 233 tCO2 per ha (hitungan, status A)',None,''),
('K175','Biaya penghindaran deforestasi gambut per tCO2','USD per tCO2',round(lama['Def gambut'],2),'C_Portofolio_FOLU_2030 Tabel 30.C',round(per['Def gambut'],2),'Renops Tabel 146 (Rp5,05 triliun per 65.000 ha) dibagi faktor 50,82 tCO2 per ha (hitungan, status A)',None,'')])
L.save(P,items); print('patch_loop_004 selesai: register',nreg,'konflik sampai K',nk); print({k:round(v,2) for k,v in per.items()})
