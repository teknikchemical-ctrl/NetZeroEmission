"""Loop iterasi 2: (1) K158: biaya tinggi pensiun dini PLTU = 140,8 / 4,4 = 32 USD per tCO2e (ETP/UNOPS Ombilin) pada C_Portofolio_2030 G16 dan G17 (sebelumnya 13,49 = rendah);
(2) butir register dan K172 dari kajian tim 25 Nov (perbandingan pensiun dan CCS Tanjung Jati B, listrik pengganti, CITRA captive), tiap angka diperiksa pada sumber atau dihitung ulang."""
import re,sys,csv,os
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
items=L.load(P)
# --- K158
fn=L.sheetfile(items,'C_Portofolio_2030'); it=L._get(items,fn); s=it[1].decode('utf8'); n=0
for ref in ('G16','G17'):
    m=re.search(r'<c r="%s"([^>]*)><f[^>]*>[^<]*</f><v>[^<]*</v></c>'%ref,s); assert m,ref
    s=s.replace(m.group(0),f'<c r="{ref}"{m.group(1)}><f aca="false">140.8/4.4</f><v>32</v></c>'); n+=1
it[1]=s.encode('utf8')
fk=L.sheetfile(items,'K_Konflik'); ik=L._get(items,fk); k=ik[1].decode('utf8'); i=k.find('>K158<'); assert i>0; j=k.find('</row>',i)
row=k[i:j].replace('Dicatat, belum dianalisis','Diterapkan 1 Des 2026 (loop 2): biaya tinggi B1 dan B4 = 140,8 / 4,4 = 32 (ETP Ombilin); IESR 31 sampai 40 sebagai sensitivitas'); k=k[:i]+row+k[j:]; ik[1]=k.encode('utf8')
# --- hitungan ulang (AC)
def ann(cap,r,nn): return cap*r/(1-(1+r)**-nn)
capA,capB=5736.8,8953.6; totA,totB=20687.2,23525.5; opA,opB=(totA-capA)/25,(totB-capB)/25
res={}
for nm,cap,op in (('A',capA,opA),('B',capB,opB)):
    for nn in (25,17):
        c=ann(cap,0.10,nn)+op; res[(nm,nn)]=c
cap_t=12.2*0.95
def per(c,p): return c/(cap_t-p)
assert abs(res[('A',25)]-1230.0)<0.1 and abs(res[('A',17)]-1313.2)<0.1 and abs(res[('B',25)]-1569.3)<0.1 and abs(res[('B',17)]-1699.1)<0.1
assert abs(per(res[('A',25)],0)-106.1)<0.1 and abs(per(res[('A',25)],1)-116.1)<0.1 and abs(per(res[('B',17)],1)-160.4)<0.1
thr0=(12.2-cap_t+0)/14.294; thr1=(12.2-cap_t+1)/14.294
g56=56.1*3.6/0.56/1000; g60=56.1*3.6/0.60/1000
assert abs(g56-0.361)<0.001 and abs(g60-0.337)<0.001 and abs(14.294*g56-5.16)<0.01 and abs(12.2-14.294*g56-7.04)<0.01
# CITRA dari CSV lokal
rows=list(csv.DictReader(open('/home/user/NetZeroEmission/data/2026_CITRA_CAPTIVE_2035.csv',encoding='utf-8-sig')))
def pick(site,scn,cut): return next(r for r in rows if r['site_id']==site and r['scenario']==scn and abs(float(r['park_co2_cut'])-cut)<1e-9)
kb=pick('kiec','base',0); kh=pick('kiec','gridcaptive',0.35)
d_cost=(float(kh['cost_usd_yr'])-float(kb['cost_usd_yr']))/1e6; d_co2=(float(kb['co2_t_yr'])-float(kh['co2_t_yr']))
assert abs(d_cost-6.602)<0.001 and abs(d_co2-649985)<5 and abs(d_cost*1e6/d_co2-10.16)<0.01
ER='ERIA CCS thermal (Sumitomo/ERIA 2025)'; EP=' Status E (eksternal), tidak dijumlahkan dengan CM1 atau CM2 resmi.'
f1=lambda x:f'{x:,.1f}'.replace(',','_').replace('.',',').replace('_','.')
f3=lambda x:f'{x:.3f}'.replace('.',',')
rows_reg=[
(ER,'Tabel 5.9 sampai 5.11 (CAPEX total dua unit) dan hitungan tim 25 Nov','CAPEX dan biaya tahunan setara CCS TJB pada diskonto 10 persen',f'CAPEX total rute A USD 5.736,8 juta dan rute B 8.953,6 juta; biaya tahunan setara (CAPEX x anuitas 10 persen + OPEX 25 tahun dibagi 25): A 25 tahun {f1(res[("A",25)])}, A 17 tahun {f1(res[("A",17)])}, B 25 tahun {f1(res[("B",25)])}, B 17 tahun {f1(res[("B",17)])} USD juta per tahun','USD juta',EP+' Hitungan AC dihitung ulang dan cocok dengan kajian tim (diskonto 10 persen adalah asumsi A; nilai sisa nol).','2025_ERIA',('5,736.8','8,953.6')),
(ER,'Hitungan tim 25 Nov, diperiksa ulang','Biaya CCS TJB per tCO2 dihindari (basis diskonto, emisi aktual 12,2 Mt, tangkap 95 persen = 11,59 Mt)',f'p = 0: A 25 tahun {f1(per(res[("A",25)],0))}, A 17 tahun {f1(per(res[("A",17)],0))}, B 25 tahun {f1(per(res[("B",25)],0))}, B 17 tahun {f1(per(res[("B",17)],0))}; p = 1 Mt tambahan emisi: {f1(per(res[("A",25)],1))}, {f1(per(res[("A",17)],1))}, {f1(per(res[("B",25)],1))}, {f1(per(res[("B",17)],1))} USD per tCO2','USD per tCO2',EP+' Hitungan AC; jauh di atas 63,7 sampai 72,4 per tCO2 tertangkap tanpa diskonto (K172). p adalah penalti energi dan emisi tambahan, masih asumsi (A) sampai neraca energi lengkap.',None,()),
(ER,'Hitungan tim 25 Nov, diperiksa ulang','Ambang pembanding pensiun dan CCS pada listrik yang sama',f'Pensiun menghindari lebih banyak CO2 daripada CCS bila intensitas pengganti g < (0,61 + p) / 14,294 tCO2 per MWh: {f3(thr0)} (p = 0) dan {f3(thr1)} (p = 1). Pengganti gas (PLTGU 56 persen; IPCC 56,1 kg per GJ): {f3(g56)} tCO2 per MWh, 5,16 Mt per tahun pada 14,294 TWh, sehingga pensiun menghindari 7,04 Mt dibanding CCS 10,59 sampai 11,59 Mt','tCO2 per MWh; MtCO2',EP+' Hitungan AC. Pada emisi langsung, CCS menghindari lebih banyak daripada pensiun bila energi diganti gas; pensiun unggul hanya bila pengganti hampir nol emisi (surya, panas bumi). Pengganti PLTGU 2050 (efisiensi 60 persen) 0,337 tCO2 per MWh.',None,()),
('CITRA captive Jawa-Bali 2035 (Power Transformation Lab UCSD 2026, data 13 Nov 2026)','CSV data/2026_CITRA_CAPTIVE_2035.csv','KIEC (kawasan Cilegon): BAU dibanding opsi hybrid dengan cap emisi captive',f'BAU: biaya USD {f1(float(kb["cost_usd_yr"])/1e6)} juta per tahun, CO2 {f1(float(kb["co2_t_yr"])/1e6*1000)} kt; hybrid (cap 35 persen): biaya +USD {d_cost:.3f} juta per tahun, CO2 turun {d_co2:,.0f} t per tahun, setara USD {d_cost*1e6/d_co2:.2f} per t CO2 langsung; PLTS baru 462,5 MW dan baterai 22,2 MW'.replace(',','.'),'USD juta; t CO2',EP+' Hasil model eksternal pada beban sintetis 2035 (batubara USD 70 per t, impor listrik USD 59 per MWh, karbon USD 25 per t, WACC 10 persen), dibaca dari CSV lokal dan dihitung ulang. Lingkup KIEC mencakup Asahimas, Krakatau Chandra Energi, dan PDSU; satu entri per skenario agar tidak menghitung ganda.',None,()),
]
bad=[(r[2][:40],L.has(r[6],*r[7])) for r in rows_reg if r[6] and L.has(r[6],*r[7])]; print('belum ditemukan:',bad)
if '--strict' in sys.argv: assert not bad
rows_reg=[r[:6] for r in rows_reg]
nreg=L.reg_append(items,rows_reg)
nk=L.kon_append(items,[('K172','Biaya CCS TJB per tCO2 menurut basis','USD per tCO2',63.7,'ERIA 2025 Tabel 5.11: total biaya tak didiskonto dibagi tonase tertangkap, 13 Mt',72.4,'ERIA 2025 Tabel 5.12 (rute pipa), basis sama',116.1,'Hitungan tim 25 Nov: tahunan setara diskonto 10 persen, 25 tahun, per tCO2 DIHINDARI (p = 1, 11,59 Mt tangkap); sampai 160,4 (rute B, 17 tahun)')])
L.save(P,items); print('patch_loop_002 selesai: K158 diterapkan (G16,G17),register',nreg,'konflik sampai K',nk)
