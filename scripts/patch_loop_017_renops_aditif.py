"""Loop iterasi 21: uji aditivitas Renops Tabel 145 (tiga periode) terhadap Tabel 2 (kumulatif 2013 sampai 2030, CM1). Aksi yang jumlah tiga periodenya sama dengan Tabel 2 aditif; yang tidak (PHL, tata air gambut) berisi nilai kumulatif."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','sources','2022_KLHK_Renops-FOLU-Net-Sink-2030.pdf'),'-'],capture_output=True,text=True).stdout
i=t.rfind('Tabel 145. Target Aksi Mitigasi'); a=t[i:i+2600]
n=lambda s:int(s.replace('.',''))
T145={'deforestasi mineral':(3638,1418,2136),'deforestasi gambut':(36,19,20),'PHL':(798,1542,3058),'hutan tanaman (tambahan)':(2560,1280,1920),'RHL tanpa rotasi':(831,415,623),'RHL rotasi':(1384,692,1038),'tata air gambut':(713,864,864),'restorasi gambut':(558,279,419)}
for k,v in T145.items():
    for x in v: assert f'{x:,}'.replace(',','.') in a,(k,x)
T2={'deforestasi mineral':7193,'deforestasi gambut':75,'PHL':3058,'hutan tanaman (tambahan)':5760,'RHL tanpa rotasi':1869,'RHL rotasi':3115,'tata air gambut':864,'restorasi gambut':1256}
j=t.find('Tabel 2. Target luas pelaksanaan aksi mitigasi NDC\n'); b=t[j:j+6000]
for x in ('7.193','3.058','5.760','1.869','3.115','1.256','864'): assert x in b,x
res=[]
for k,v in T145.items():
    s=sum(v); ok=abs(s-T2[k])<=2
    res.append((k,s,T2[k],ok))
adit=[r for r in res if r[3]]; non=[r for r in res if not r[3]]
assert [r[0] for r in non]==['PHL','tata air gambut'],non
f=lambda x:f'{x:,}'.replace(',','.')
RN='FOLU Net Sink 2030 operational plan (KLHK)'
rows=[(RN,'Hitungan: Tabel 145 (hlm. 152) dibanding Tabel 2 (hlm. 14), CM1','Uji aditivitas luas aksi: jumlah tiga periode Tabel 145 dibanding kumulatif 2013 sampai 2030 Tabel 2 (000 ha)','Cocok (aditif, selisih paling besar 1): '+'; '.join(f'{k} {f(s)} dan {f(c)}' for k,s,c,_ in adit)+'. Tidak cocok (nilai kumulatif, tidak boleh dijumlahkan): '+'; '.join(f'{k} jumlah {f(s)} dibanding {f(c)}' for k,s,c,_ in non),'000 ha','Status AC. Nilai terakhir Tabel 145 untuk PHL (3.058) dan tata air gambut (864) sama dengan kumulatif Tabel 2; lembar 30 memakai nilai kumulatif yang benar untuk keduanya. Pembagi biaya per hektare (butir Tabel 146, hitungan loop) untuk PHL dan tata air memakai nilai periode 2025 sampai 2030 yang kumulatif, sehingga angka USD per ha keduanya tidak bermakna (deforestasi, hutan tanaman, rehabilitasi, restorasi gambut aditif dan tetap sah). Degradasi konsesi 578 hanya ada pada LCCP.')]
items=L.load(P); nreg=L.reg_append(items,rows)
nk=L.kon_append(items,[('K185','Luas PHL (pengelolaan hutan lestari) CM1 menurut Renops','000 ha',3058,'Renops Tabel 2 (kumulatif 2013 sampai 2030) dan nilai periode 2025 sampai 2030 Tabel 145',5398,'Jumlah tiga periode Tabel 145 CM1 (798 + 1.542 + 3.058); tidak sah karena kumulatif',None,'')])
L.save(P,items); print('patch_loop_017 selesai: register',nreg,'konflik sampai K',nk,[(r[0],r[1],r[2]) for r in res])
