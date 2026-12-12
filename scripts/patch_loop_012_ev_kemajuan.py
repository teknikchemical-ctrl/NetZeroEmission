"""Loop iterasi 16: kemajuan kendaraan listrik terhadap target ENDC CM1 2030 (A_Kesiapan_Solusi baris 43 'Tidak ada'). Emisi tidak dihitung: komposisi kendaraan (motor, mobil, bus), jarak tahunan, dan kWh per km tidak bersumber."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','papers','Impact_of_Net_Zero_Emission_2060_Initiatives_to_th.pdf'),'-'],capture_output=True,text=True).stdout
if '15,197,000' not in t: t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','sources','Impact_of_Net_Zero_Emission_2060_Initiatives_to_th.pdf'),'-'],capture_output=True,text=True).stdout
for x in ('15,197,000','195,084','164,136,793','495 electric buses','404 electric trucks'): assert x in t,x
sh=195084/15197000*100; rate=195084/164136793*100; need=15197000-195084
assert abs(rate-0.1189)<0.001
f=lambda x,d=2:f'{x:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.')
DOC='Dampak inisiatif NZE 2060 terhadap adopsi kendaraan listrik komersial, dinamika sistem (Robbi 2026, Eduvest 6(8))'
rows=[(DOC,'Pendahuluan dan bagian SNDC (hitungan dari butir 804)','Kemajuan kendaraan listrik terhadap target ENDC CM1 2030',f'Target 15.197.000 unit; ada 195.084 unit (November 2024) = {f(sh)} persen target dan {f(rate,3)} persen dari 164.136.793 kendaraan terdaftar; tersisa {f(need,0)} unit dalam sekitar enam tahun (rata-rata sekitar {f(need/6,0)} unit per tahun); per Juli 2025 hanya 495 bus dan 404 truk listrik','unit; persen','Status AC. Pengurangan emisi tidak dihitung: komposisi (motor, mobil, bus), jarak tahunan, dan kWh per km kendaraan tidak bersumber; hanya bus ICE 66,6 tCO2 per tahun (butir 802) dan intensitas jaringan 0,82 kgCO2 per kWh (butir 146, Zahari dan McLellan) tersedia. Tulisan sumber menyebut CM1 sebagai countermeasure 1 (tanpa syarat) di satu bagian dan conditional mitigation 1 di bagian lain.')]
items=L.load(P); nreg=L.reg_append(items,rows); L.save(P,items); print('patch_loop_012 selesai: register',nreg,round(sh,2),need)
