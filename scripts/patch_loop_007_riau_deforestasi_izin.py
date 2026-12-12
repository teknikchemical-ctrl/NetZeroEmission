"""Loop iterasi 9: gap analysis Riau (Paradigma 2024), Tabel 22, 23, 48: deforestasi di konsesi PBPH-HT, HGU, dan KHG. Angka diperiksa pada teks PDF."""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import looplib as L
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
pdf=os.path.join(os.path.dirname(__file__),'..','papers','KajianGapAnalysisRencanaKerjaFOLUNetSinkProvinsiRiaudiLanskapSemenanjungKamparKerumutan.pdf')
t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
for x in ('156.227,68','78.516,53','12.869,34','12.224,19','6.686,37','1.707,91','12.739,79','59.494,79','171.749,3','55.535,65','90.649,96','59.487,76'): assert x in t,x
v=[3836.33,2215.04,2095.99,1407.39,12869.34,0.05,2506.91,6344.00,7362.34,12224.19,17.56,78516.53,9135.23,9156.19,7107.17,1433.42]
assert abs(sum(v)-156227.68)<0.01
sh1=78516.53/156227.68*100; sh3=(78516.53+12869.34+12224.19)/156227.68*100; assert abs(sh1-50.26)<0.01
khg=59494.79+171749.3; assert abs(khg-231244.09)<0.01
hg=1707.91/6686.37*100
DOC='Gap analysis rencana kerja FOLU Net Sink Riau, Semenanjung Kampar dan Kerumutan (Nursamsu dkk. 2024, Paradigma)'
EP=' Status P (kajian LSM atas data SIGAP KLHK dan izin), bukan angka resmi nasional.'
rows=[
(DOC,'Tabel 22 (hlm. 38)','Deforestasi 2002 sampai 2022 di 16 konsesi PBPH-HT lanskap Semenanjung Kampar (ha)',f'Total 156.227,68 ha; PT Riau Andalan Pulp and Paper 78.516,53 ({sh1:.1f} persen); PT Arara Abadi 12.869,34; PT Peranap Timber 12.224,19; tiga terbesar {sh3:.1f} persen; PT Mitra Hutani Jaya 7.362,34; PT Madukoro 6.344,00','ha','Jumlah 16 baris dicek: 156.227,68. Dasar sasaran Renops untuk pencegahan deforestasi dan degradasi di konsesi; luas kumulatif 20 tahun, bukan per tahun.'+EP),
(DOC,'Tabel 23 (hlm. 39)','Tutupan hutan alam pada tiga izin HGU, 2002 dan 2022 (ha)',f'Luas izin 12.739,79; hutan alam 6.686,37 (2002) turun ke 1.707,91 (2022), hilang {100-hg:.1f} persen; Triomas FDI 1.564,28 ke 522,82; Uni Seraya 5.122,09 ke 1.185,09; Inti Indosawit Subur nol','ha','Penelusuran investigasi EOF (2012, 2016): Triomas FDI 4.000 ha dan Uni Seraya 6.000 ha ditebang sampai 2015, pada saat moratorium gambut.'+EP),
(DOC,'Tabel 48 (hlm. 86)','Kesatuan hidrologis gambut (KHG) dalam arahan lanskap Kampar dan Kerumutan (ha)',f'Kampar 59.494,79 (KHG Sungai Siak-Sungai Kampar 59.487,76); Kerumutan 171.749,30 (Sungai Kampar-Sungai Gaung 90.649,96; Sungai Gaung-Sungai Batangtuaka 55.535,65); jumlah '+f'{khg:,.2f}'.replace(',','_').replace('.',',').replace('_','.'),'ha','Jumlah dihitung (AC). Dasar luas restorasi dan tata air gambut lanskap; pembanding sasaran restorasi gambut nasional Renops (Tabel 145).'+EP),
]
items=L.load(P); nreg=L.reg_append(items,rows)
L.save(P,items); print('patch_loop_007 selesai: register',nreg)
