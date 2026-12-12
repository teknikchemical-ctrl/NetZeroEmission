"""Loop iterasi 24: Riau (Paradigma 2025) RO 1 (pencegahan deforestasi di lahan mineral): Tabel 30, 31, 32."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(__file__),'..','papers','KajianGapAnalysisRencanaKerjaFOLUNetSinkProvinsiRiaudiLanskapSemenanjungKamparKerumutan.pdf'),'-'],capture_output=True,text=True).stdout
i=t.rfind('Tabel 30. Tutupan Lahan Pada Sebaran Arahan RO 1'); a=t[i:i+3800]
for x in ('574,27','110,77','77,3','5.764,4','407,41','385,63','2.016,39','23,42','1.992,97','536,16','1.456,81','554,98','520,07','501,66','34,91'): assert x in a,x
kp=574.27+110.77+77.3; kr=5764.4+407.41+385.63
assert abs(kp-762.34)<0.01 and abs(kr-6557.44)<0.01
assert abs(10.78+12.64-23.42)<0.01 and abs(536.16+1456.81-1992.97)<0.01 and abs(23.42+1992.97-2016.39)<0.01
assert abs(34.91+520.07-554.98)<0.01
DOC='Gap analysis rencana kerja FOLU Net Sink Riau, Semenanjung Kampar dan Kerumutan (Nursamsu dkk. 2024, Paradigma)'
EP=' Status P (kajian LSM atas data SIGAP KLHK), bukan angka resmi nasional.'
rows=[
(DOC,'Tabel 30 (hlm. 58)','Tutupan lahan pada arahan RO 1 (pencegahan deforestasi, lahan mineral) menurut lanskap (ha)','Semenanjung Kampar 762,34: hutan sekunder 574,27; alang-alang 110,77; tutupan lain 77,30; hutan primer 0. Kerumutan 6.557,44: hutan sekunder 5.764,40; alang-alang 407,41; tutupan lain 385,63; di luar pemangku izin dan kawasan hutan produksi 4.691,05 hutan sekunder (Kerumutan) dan 402,38 (Kampar)','ha','Jumlah dicek. Skala kecil (sekitar 7.320 ha) dibanding sasaran nasional deforestasi mineral (Renops 1.019 ribu ha, 2025 sampai 2030): arahan RO 1 di dua lanskap hanya sekitar 0,7 persen.'+EP),
(DOC,'Tabel 31 dan 32 (hlm. 59 sampai 61)','Hutan alam tersisa di lahan mineral dan rekomendasi penambahan arahan RO 1 (ha)','Hutan alam di lahan mineral 2.016,39 (Kampar 23,42; Kerumutan 1.992,97; Kerumutan alang-alang 1.456,81 dan hutan sekunder 536,16). Rekomendasi penambahan RO 1: 554,98 ha (Kampar 34,91; Kerumutan 520,07; hutan produksi 501,66; hutan produksi konversi 15,66; areal penggunaan lain 37,67)','ha','Jumlah dicek (23,42 + 1.992,97 = 2.016,39; 34,91 + 520,07 = 554,98). Hutan alam mineral yang tersisa sangat kecil, sehingga potensi penghindaran deforestasi mineral di dua lanskap kecil.'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows); L.save(P,items); print('patch_loop_019 selesai: register',nreg)
