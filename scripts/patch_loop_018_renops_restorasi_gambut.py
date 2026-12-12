"""Loop iterasi 22: Renops Tabel 135 (restorasi gambut CM1) dan 136 (net sink LTS) menurut pemangku kawasan dan provinsi."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','sources','2022_KLHK_Renops-FOLU-Net-Sink-2030.pdf'),'-'],capture_output=True,text=True).stdout
i=t.rfind('Tabel 135. Luas area pelaksanaan program aksi restorasi lahan gambut'); a=t[i:i+3800]
for x in ('560.475','504.379','5.866','9.235','32.608','8.063','1.889.578','1.041.600','446.819','239.334','40.219','112.256','9.351','706.407','576.921','308.581','167.021'): assert x in a,x
c1=[5866,325,9235,32608,504379,8063]; assert abs(sum(c1)-560475)<=1
c2=[446819,9351,239334,40219,1041600,112256]; assert abs(sum(c2)-1889578)<=1
prov=[67390,167021,6849,706407,47449,7064,576921,308581,1897]; assert abs(sum(prov)-1889578)<=1
sh=lambda x,tot:x/tot*100
f=lambda x:f'{x:,}'.replace(',','.')
g=lambda x:f'{x:.1f}'.replace('.',',')
RN='FOLU Net Sink 2030 operational plan (KLHK)'
rows=[
(RN,'Tabel 135 (hlm. 138 sampai 139)','Luas restorasi gambut skenario NDC-CM1 menurut pemangku kawasan (ha)',f'Total 560.475: BRGM 504.379 ({g(sh(504379,560475))} persen); PPKL 32.608; PSKL 9.235; Pemda 8.063; PHL 5.866; KSDAE 325. Provinsi: Kalimantan Tengah 320.836; Sumatera Selatan 151.049; Riau 50.012; Kalimantan Timur 33.699; Kalimantan Barat 3.388','ha','Jumlah pemangku dicek (selisih pembulatan paling besar 1 ha). Pembanding Tabel 145 CM1 restorasi gambut 558, 279, 419 ribu ha (jumlah 1.256 = Tabel 2); luas alokasi spasial Tabel 135 lebih kecil dari target kumulatif, sehingga hanya sebagian target CM1 punya lokasi.'),
(RN,'Tabel 136 (hlm. 139)','Luas restorasi gambut skenario net sink LTS menurut pemangku kawasan (ha)',f'Total 1.889.578: BRGM 1.041.600 ({g(sh(1041600,1889578))} persen); PHL 446.819 ({g(sh(446819,1889578))}); PSKL 239.334; Pemda 112.256; PPKL 40.219; KSDAE 9.351. Provinsi: Kalimantan Tengah 706.407 ({g(sh(706407,1889578))}); Riau 576.921 ({g(sh(576921,1889578))}); Sumatera Selatan 308.581; Kalimantan Barat 167.021; Jambi 67.390; Kalimantan Timur 47.449; Lampung 7.064; Kalimantan Selatan 6.849; Sumatera Utara 1.897','ha','Jumlah pemangku dan provinsi dicek (selisih pembulatan paling besar 1 ha). Sisa 1.889.578 ha sama dengan 2.724.866 dikurangi capaian 835.288 (butir sebelumnya). Lebih dari separuh beban restorasi LCCP ada pada satu lembaga (BRGM), sebuah risiko pelaksanaan.'),
]
items=L.load(P); nreg=L.reg_append(items,rows); L.save(P,items); print('patch_loop_018 selesai: register',nreg,g(sh(1041600,1889578)),g(sh(706407,1889578)))
