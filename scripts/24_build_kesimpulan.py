"""Lembar K_Kesimpulan (132) dan G_Kesimpulan (133): kesimpulan utama dari kemajuan model, grafik batang perbandingan solusi, pensiun PLTU (energi berkurang, CO2 dihilangkan, kontribusi terhadap selisih), dan keterlambatan mitigasi (garis waktu).
Semua angka ditautkan ke lembar model yang ada (hijau) atau dihitung sederhana (hitam); tidak ada proyeksi sendiri."""
import sys,importlib.util
sys.path.insert(0,'/home/user/NetZeroEmission/scripts')
from modelkit import *
import chartkit as ck
spec=importlib.util.spec_from_file_location('ds21','/home/user/NetZeroEmission/scripts/21_build_data_sheets.py'); m21=importlib.util.module_from_spec(spec); spec.loader.exec_module(m21)
fm=lambda ref,f='0.0': f'SUBSTITUTE(TEXT({ref},"{f}"),".",",")'
pc=lambda ref: f'SUBSTITUTE(TEXT({ref}*100,"0"),".",",")&" persen"'
P='P_Portofolio'; CS='C_Solusi_2030'
spec12=importlib.util.spec_from_file_location('xm24','/home/user/NetZeroEmission/scripts/12_build_model_X.py'); xm24=importlib.util.module_from_spec(spec12); _a=sys.argv; sys.argv=['x']; spec12.loader.exec_module(xm24); sys.argv=_a
_pen=xm24.extend_pensiun(xm24.S_Pensiun())
def pen_row(label):
    rows=[int(k[1:]) for k,(kind,v,st) in _pen.cells.items() if k.startswith('B') and kind=='t' and v==label]
    assert rows,label; return max(rows)
PD_LAB=['JETP CIPP skenario utama','JETP CIPP sensitivitas','Pensiun resmi CM2 (D_Solusi_Kuantif)','Jalur phase-down 2060 (C_Phasedown_Unit)','Jalur phase-down 2050','Jalur phase-down 2045','Enam PLTU prioritas (Fadiilah dan Dye 2026)']
PD_ROWS=[pen_row(l) for l in PD_LAB]
def G_Kesimpulan():
    L=m21.build_long(); ds=m21.D_Data_Struktur(L); r0=ds.rng[0]
    cell=lambda key: f"D_Data_Struktur!G{r0+L.key[key]}"
    sh=Sheet('G_Kesimpulan','FFC55A11'); A={}
    sh.t('A1','Lembar 133. Grafik kesimpulan: perbandingan solusi (batang), pensiun PLTU terhadap selisih, dan garis waktu keterlambatan mitigasi','title')
    sh.t('A2','Angka ditautkan ke P_Portofolio, C_Solusi_2030, S_Pensiun_Dini, D_RUPTL, dan D_Data_Struktur (hijau) atau dihitung sederhana (hitam). Grafik batang dibuat atas permintaan perbandingan solusi; grafik garis tetap dipakai untuk garis waktu. Garis kebutuhan adalah interpolasi lurus antara dua titik bersumber dan garis tertahan mempertahankan nilai terakhir; keduanya hitungan sederhana, bukan prakiraan. Pensiun dini mengurangi energi batubara dan menaikkan CO2 yang dihilangkan; netto bergantung pada pengganti (nol emisi atau gas, sensitivitas dari RUPTL ARED).','note')
    charts=[]; row=[5]
    def put(ref,fml,sty): sh.f(ref,fml,sty)
    # ---- parameter
    r=row[0]; sh.t(f'B{r}','Tabel 133.A. Parameter bersama (ditautkan ke model)','tbl'); r+=1
    for c,t in zip('BCDE',['Parameter','Nilai','Satuan','Sumber']): sh.t(f'{c}{r}',t,'hdr')
    params=[('ef','Faktor emisi armada batubara','C_Opsi_Hitung!C13','MtCO2 per TWh','C_Opsi_Hitung C13'),
            ('hrs','Jam beban penuh surya utilitas','D_Opsi_Solusi!E23','jam per tahun','DEA/KESDM via D_Opsi_Solusi'),
            ('gas','Emisi gas rata-rata ARED 2030','D_RUPTL!I57/(D_RUPTL!I31/1000)','MtCO2 per TWh','D_RUPTL Tabel 82.A dan 82.C (ARED)'),
            ('coal','Pembangkitan batubara ARED 2030','D_RUPTL!I35/1000','TWh','D_RUPTL Tabel 82.A'),
            ('coale','Emisi batubara ARED 2030','D_RUPTL!I59','MtCO2','D_RUPTL Tabel 82.C'),
            ('gap','Selisih energi 2030 (CPOS dikurangi LCCP_L)','B_Selisih_Penyebab!C7','MtCO2e','B_Selisih_Penyebab')]
    for i,(k,lab,f,u,so) in enumerate(params):
        rr=r+1+i; sh.t(f'B{rr}',lab); sh.f(f'C{rr}',f,'n2l' if k in('ef','gas') else 'n1l'); sh.t(f'D{rr}',u); sh.t(f'E{rr}',so); A[k]=f'$C${rr}'
    row[0]=r+len(params)+3
    def ctab(title,heads,rows,fmts,note=None):
        """rows: list of (label,[formula per column]); label starting '=' is formula."""
        r=row[0]; sh.t(f'B{r}',title,'tbl'); r+=1; sh.t(f'B{r}','Butir','hdr')
        for j,h in enumerate(heads): sh.t(f'{CL(3+j)}{r}',h,'hdr')
        hr=r; r+=1; first=r
        for lab,fs in rows:
            if lab.startswith('='): sh.f(f'B{r}',lab[1:],'txt')
            else: sh.t(f'B{r}',lab,'txtt')
            for j,f in enumerate(fs):
                if f is None: sh.f(f'{CL(3+j)}{r}','NA()','n1')
                elif f.startswith('T:'): sh.t(f'{CL(3+j)}{r}',f[2:],'txtt')
                else: sh.f(f'{CL(3+j)}{r}',f,fmts[j]+('l' if ('!' in f and not any(o in f for o in '+-*/(')) else ''))
            r+=1
        last=r-1
        if note: sh.t(f'B{r}',note,'note'); r+=1
        row[0]=r+1; return hr,first,last
    ref=lambda col,a,b: f"G_Kesimpulan!${col}${a}:${col}${b}"
    def bars(title,hr,first,last,cols,names,colors,ytitle,fmt='#,##0.0',yfmt='#,##0',ymin=None):
        ser=[dict(val_ref=ref(c,first,last),name_ref=f'G_Kesimpulan!${c}${hr}',name=n,color=col,fmt=fmt) for c,n,col in zip(cols,names,colors)]
        charts.append(ck.bar_chart_xml(title,ref('B',first,last),ser,ytitle,horizontal=True,yfmt=yfmt,fmt=fmt,ymin=ymin))
    # ---- T1 energi
    rows=[(f'={P}!D{r}',[f'{P}!G{r}',f'{P}!H{r}']) for r in range(14,21)]
    hr,f1,l1=ctab('Tabel 133.B. Solusi energi di atas garis dasar: pengurangan 2030 (rendah dan tinggi), MtCO2e per tahun',['Rendah','Tinggi'],rows,['n1','n1'])
    bars('Gambar 133.1. Perbandingan solusi energi: pengurangan emisi 2030 menurut opsi (rendah dan tinggi, MtCO2e per tahun; sumber P_Portofolio)',hr,f1,l1,'CD',['Rendah','Tinggi'],['2E75B6','C00000'],'MtCO2e per tahun')
    # ---- T2 FOLU
    rows=[(f'={P}!D{r}',[f'{P}!G{r}',f'{P}!H{r}']) for r in range(26,37)]
    hr,f2,l2=ctab('Tabel 133.C. Solusi FOLU di atas garis dasar: pengurangan 2030 (rendah dan tinggi), MtCO2e per tahun',['Rendah','Tinggi'],rows,['n1','n1'])
    bars('Gambar 133.2. Perbandingan solusi FOLU: pengurangan emisi 2030 menurut aksi (rendah dan tinggi, MtCO2e per tahun; sumber P_Portofolio)',hr,f2,l2,'CD',['Rendah','Tinggi'],['2E7D32','BF8F00'],'MtCO2e per tahun')
    # ---- T3 tahap
    st=[('Energi: opsi resmi (CM2)',45),('Energi: ditambah turunan dokumen',46),('Energi: ditambah pihak ketiga',47),('FOLU: turunan per aksi',50),('FOLU: ditambah CM2 resmi 195 Mt',51)]
    rows=[(lab,[f'{P}!I{r}',f'{P}!J{r}']) for lab,r in st]
    hr,f3,l3=ctab('Tabel 133.D. Persen selisih 2030 yang tertutup menurut tahap (rendah dan tinggi)',['Rendah','Tinggi'],rows,['pc','pc'])
    bars('Gambar 133.3. Persen selisih 2030 yang tertutup menurut tahap solusi: energi dan FOLU (P_Portofolio; rendah dan tinggi)',hr,f3,l3,'CD',['Rendah','Tinggi'],['2E75B6','C00000'],'Persen selisih',fmt='0%',yfmt='0%')
    # ---- T4 pensiun PLTU
    pd=[('JETP CIPP skenario utama (0 GW)',PD_ROWS[0]),('JETP CIPP sensitivitas (5,2 GW)',PD_ROWS[1]),('Pensiun resmi CM2 (36 Mt)',PD_ROWS[2]),('Jalur phase-down 2060',PD_ROWS[3]),('Jalur phase-down 2050',PD_ROWS[4]),('Jalur phase-down 2045',PD_ROWS[5]),('Enam PLTU prioritas (Fadiilah dan Dye)',PD_ROWS[6])]
    rows=[]
    for lab,sr in pd:
        rows.append((lab,[f'S_Pensiun_Dini!C{sr}',f'S_Pensiun_Dini!D{sr}',f'D{{r}}/{A["ef"]}',f'E{{r}}/{A["coal"]}',f'E{{r}}/({A["hrs"]}/1000)',f'D{{r}}-E{{r}}*{A["gas"]}',f'D{{r}}/{A["gap"]}',f'H{{r}}/{A["gap"]}',f'{A["coale"]}-D{{r}}']))
    # isi {r}
    r_start=row[0]+2
    rows=[(lab,[f.replace('{r}',str(r_start+i)) for f in fs]) for i,(lab,fs) in enumerate(rows)]
    heads=['Kapasitas pensiun (GW)','CO2 dihilangkan (MtCO2)','Energi batubara berkurang (TWh)','Persen pembangkitan batubara ARED 2030','Surya setara untuk mengganti energi (GW)','CO2 netto bila diganti gas (MtCO2)','Persen selisih energi (bruto)','Persen selisih energi (netto, diganti gas)','Emisi batubara ARED 2030 sesudah (MtCO2)']
    hr,f4,l4=ctab('Tabel 133.E. Pensiun dini PLTU sampai 2030: energi batubara yang berkurang dan CO2 yang dihilangkan menurut jalur',heads,rows,['n2','n1','n1','pc','n1','n1','pc','pc','n1'],
        note='CO2 dihilangkan = kapasitas x intensitas workbook (nilai resmi 36 Mt dan 93,52 Mt dari studi); energi = CO2 dibagi faktor emisi armada. Bruto mengandaikan pengganti nol emisi; netto mengurangi emisi gas pengganti pada intensitas rata-rata ARED. Tumpang tindih dengan CCS Tanjung Jati B dan jalur lain tidak dijumlahkan.')
    A['pd_first']=f4; A['pd_last']=l4
    bars('Gambar 133.4. Pensiun dini PLTU menurut jalur: energi batubara yang berkurang (TWh) dan CO2 yang dihilangkan (MtCO2), sampai 2030',hr,f4,l4,'DE',['CO2 dihilangkan (MtCO2)','Energi batubara berkurang (TWh)'],['C00000','7F7F7F'],'MtCO2 atau TWh')
    bars('Gambar 133.5. Kontribusi pensiun dini PLTU terhadap penurunan selisih energi 2030: bruto dan netto bila energi diganti gas (persen)',hr,f4,l4,'IJ',['Bruto (pengganti nol emisi)','Netto (diganti gas)'],['C00000','BF8F00'],'Persen selisih energi 2030',fmt='0%',yfmt='0%')
    # ---- T5 pensiun vs solusi lain
    rows=[('Pensiun dini resmi (CM2, 36 Mt)',[f'{P}!G14',f'{P}!M14']),('Pensiun dini enam PLTU, bagian tambahan',[f'{P}!G17',f'{P}!M17'])]
    rows.append(('Pensiun dini total (resmi ditambah tambahan)',[f'{P}!G14+{P}!G17',f'{P}!M14+{P}!M17']))
    rows+= [('CCS PLTU Tanjung Jati B',[f'{P}!G18',f'{P}!M18']),('Panas bumi jalur PLN 3 GW',[f'{P}!G19',f'{P}!M19']),('Surya PV (sisa selisih)',[f'{P}!G20',f'{P}!M20']),('Pemanfaatan gas suar',[f'{P}!G15',f'{P}!M15']),('Potensi CM2 yang tidak dirinci',[f'{P}!G16',f'{P}!M16'])]
    hr,f5,l5=ctab('Tabel 133.F. Kontribusi tiap solusi terhadap selisih energi 2030: pensiun dini dibanding solusi lain',['Pengurangan (MtCO2e)','Persen selisih energi'],rows,['n1','pc'])
    bars('Gambar 133.6. Persen selisih energi 2030 yang diturunkan: pensiun dini PLTU dibanding CCS, panas bumi, surya, dan gas suar (P_Portofolio)',hr,f5,l5,'D',['Persen selisih energi'],['C00000'],'Persen selisih energi 2030',fmt='0%',yfmt='0%')
    # ---- T6 keterlambatan
    lm=[('Efisiensi energi (enam program)',f'{CS}!E25',f'{CS}!D71',f'{CS}!E71',6),('Co-firing biomassa',f'{CS}!E27',f'{CS}!D72',f'{CS}!E72',7),('Restorasi gambut (kasus tinggi)',f'{CS}!F47',f'{CS}!D73',f'{CS}!E73',8),('Hutan tanaman PBPH-HT',f'{CS}!E52',f'{CS}!D74',f'{CS}!E74',9)]
    r_start=row[0]+2; rows=[]
    for i,(lab,pl,fr,yr,pr) in enumerate(lm):
        rr=r_start+i
        rows.append((lab,[pl,fr,f'C{rr}*D{rr}',f'C{rr}-E{rr}',yr,f'F{rr}-{P}!H{pr}']))
    hr,f6,l6=ctab('Tabel 133.G. Mitigasi dalam garis dasar CM1 yang tertunda: pengurangan 2030 yang diharapkan, bagian yang terkirim, dan sisa yang belum terkirim',['Diharapkan 2030 (MtCO2e)','Persen terkirim terhadap target','Terkirim (MtCO2e)','Sisa belum terkirim (MtCO2e)','Tahun data terakhir','Uji terhadap P_Portofolio (harus 0)'],rows,['n1','pc','n1','n1','n1','n2'],
        note='Persen terkirim memakai kemajuan terakhir yang tercatat (tahun data berbeda: hutan tanaman 2017, gambut 2018, co-firing 2024, efisiensi awal 2026); data FOLU lama (status E). Sisa belum terkirim menambah selisih nyata.')
    # tahun data: teks
    for i in range(4): sh.cells[f'G{f6+i}']=('f',lm[i][3],S['txtt'])
    bars('Gambar 133.7. Mitigasi CM1 yang terlambat: pengurangan 2030 yang diharapkan, yang terkirim menurut kemajuan terakhir, dan sisa yang belum terkirim (MtCO2e per tahun)',hr,f6,l6,'CEF',['Diharapkan 2030','Terkirim','Sisa belum terkirim'],['7F7F7F','2E7D32','C00000'],'MtCO2e per tahun')
    A['late_first']=f6; A['late_last']=l6
    # ---- T7 co-firing garis waktu
    yr=list(range(2022,2031)); cc=lambda y: CL(3+y-2022)
    r=row[0]; sh.t(f'B{r}','Tabel 133.H. Garis waktu co-firing biomassa: realisasi PLN, target PLN, target CM1 2030, jalur kebutuhan, dan nilai tertahan (MtCO2e per tahun)','tbl'); r+=1
    sh.t(f'B{r}','Deret','hdr')
    for j,y in enumerate(yr): sh.n(f'{cc(y)}{r}',y,'n0')
    hrT=r; labs=['Realisasi PLN (Tabel 17)','Target PLN tahunan (Tabel 17)','Target CM1 2030 (C_Solusi A4)','Jalur kebutuhan (garis lurus 2024 ke 2030)','Tertahan pada realisasi 2024']
    rr0=r+1
    for i,lab in enumerate(labs): sh.t(f'B{rr0+i}',lab,'txtt')
    for y in yr:
        c=cc(y)
        sh.f(f'{c}{rr0}',cell(('pln','Realisasi pengurangan: co-firing biomassa',y)) if ('pln','Realisasi pengurangan: co-firing biomassa',y) in L.key else 'NA()','n1l' if y<=2024 else 'n1')
        sh.f(f'{c}{rr0+1}',cell(('pln','Target pengurangan: co-firing biomassa',y)) if ('pln','Target pengurangan: co-firing biomassa',y) in L.key else 'NA()','n1l' if y in (2023,2024) else 'n1')
        sh.f(f'{c}{rr0+2}',f'{CS}!E27' if y==2030 else 'NA()','n1l' if y==2030 else 'n1')
        sh.f(f'{c}{rr0+3}',(f'${cc(2024)}${rr0}+(${cc(2030)}${rr0+2}-${cc(2024)}${rr0})*({y}-2024)/6' if y>=2024 else 'NA()'),'n1')
        sh.f(f'{c}{rr0+4}',(f'${cc(2024)}${rr0}' if y>=2024 else 'NA()'),'n1')
    r=rr0+5
    sh.t(f'B{r}','Laju kenaikan tahunan yang dibutuhkan 2024 ke 2030 (MtCO2e per tahun)','txtt'); sh.f(f'C{r}',f'({cc(2030)}{rr0+2}-{cc(2024)}{rr0})/6','n2'); A['cof_need']=f'$C${r}'
    sh.t(f'B{r+1}','Laju kenaikan realisasi terakhir 2023 ke 2024 (MtCO2e per tahun)','txtt'); sh.f(f'C{r+1}',f'{cc(2024)}{rr0}-{cc(2023)}{rr0}','n2'); A['cof_rec']=f'$C${r+1}'
    sh.t(f'B{r+2}','Rasio laju dibutuhkan terhadap laju terakhir (kali)','txtt'); sh.f(f'C{r+2}',f'C{r}/C{r+1}','n1'); A['cof_ratio']=f'$C${r+2}'
    sh.t(f'B{r+3}','Sisa belum terkirim 2030 bila tertahan pada realisasi 2024 (MtCO2e)','txtt'); sh.f(f'C{r+3}',f'{cc(2030)}{rr0+2}-{cc(2024)}{rr0}','n1'); A['cof_gap']=f'$C${r+3}'
    sh.t(f'B{r+4}','Catatan: garis kebutuhan dan tertahan adalah hitungan sederhana dari dua titik bersumber, bukan prakiraan. Target CM1 11 Mt memakai basis program PLN; realisasi PLN 1,8 Mt (2024) sebanding dengan 1,57 Mt hasil S_Cofiring.','note')
    row[0]=r+6
    ln=lambda i,name,col,pos='t',dash=None,msize=7: dict(val_ref=f'G_Kesimpulan!$C${rr0+i}:$K${rr0+i}',name_ref=f'G_Kesimpulan!$B${rr0+i}',name=name,color=col,pos=pos,dash=dash,msize=msize)
    charts.append(ck.chart_xml('Gambar 133.8. Garis waktu co-firing biomassa: realisasi PLN 2022 sampai 2024 dibanding target 2030 (CM1), jalur kebutuhan, dan bila tertahan pada realisasi 2024 (MtCO2e per tahun)',[],
        [ln(0,labs[0],'2E7D32','b'),ln(1,labs[1],'7F7F7F','t',None,6),ln(2,labs[2],'C00000','t',None,12),ln(3,labs[3],'C00000','t','dash',5),ln(4,labs[4],'BF8F00','b','sysDash',5)],'MtCO2e per tahun','Tahun',f'G_Kesimpulan!$C${hrT}:$K${hrT}',yfmt='0.0',ymin=0))
    # ---- T8 efisiensi
    ye=list(range(2026,2031)); ce=lambda y: CL(3+y-2026)
    r=row[0]; sh.t(f'B{r}','Tabel 133.I. Garis waktu efisiensi energi: realisasi awal 2026 dibanding target 2030 (MtCO2e per tahun)','tbl'); r+=1; sh.t(f'B{r}','Deret','hdr')
    for y in ye: sh.n(f'{ce(y)}{r}',y,'n0')
    hrE=r; rr1=r+1; labe=['Realisasi awal 2026 (22,7 persen dari target)','Target CM1 2030 (enam program)','Jalur kebutuhan (garis lurus 2026 ke 2030)','Tertahan pada realisasi 2026']
    for i,lab in enumerate(labe): sh.t(f'B{rr1+i}',lab,'txtt')
    for y in ye:
        c=ce(y)
        sh.f(f'{c}{rr1}',f'{CS}!E25*{CS}!D71' if y==2026 else 'NA()','n1')
        sh.f(f'{c}{rr1+1}',f'{CS}!E25' if y==2030 else 'NA()','n1l' if y==2030 else 'n1')
        sh.f(f'{c}{rr1+2}',f'${ce(2026)}${rr1}+(${ce(2030)}${rr1+1}-${ce(2026)}${rr1})*({y}-2026)/4','n1')
        sh.f(f'{c}{rr1+3}',f'${ce(2026)}${rr1}','n1')
    r=rr1+4
    sh.t(f'B{r}','Laju kenaikan tahunan yang dibutuhkan 2026 ke 2030 (MtCO2e per tahun)','txtt'); sh.f(f'C{r}',f'({ce(2030)}{rr1+1}-{ce(2026)}{rr1})/4','n1'); A['eff_need']=f'$C${r}'
    sh.t(f'B{r+1}','Sisa belum terkirim 2030 bila tertahan pada realisasi 2026 (MtCO2e)','txtt'); sh.f(f'C{r+1}',f'{ce(2030)}{rr1+1}-{ce(2026)}{rr1}','n1'); A['eff_gap']=f'$C${r+1}'
    sh.t(f'B{r+2}','Catatan: realisasi 22,7 persen berasal dari kutipan 30 MtCO2 (ESDM via Kabarbursa, 24 April 2026; periode dan baseline tidak jelas; K151). Garis kebutuhan adalah interpolasi lurus, bukan prakiraan.','note')
    row[0]=r+4
    le=lambda i,name,col,pos='t',dash=None,msize=7: dict(val_ref=f'G_Kesimpulan!$C${rr1+i}:$G${rr1+i}',name_ref=f'G_Kesimpulan!$B${rr1+i}',name=name,color=col,pos=pos,dash=dash,msize=msize)
    charts.append(ck.chart_xml('Gambar 133.9. Garis waktu efisiensi energi: realisasi awal 2026 dibanding target 2030 (CM1), jalur kebutuhan, dan bila tertahan pada realisasi 2026 (MtCO2e per tahun)',[],
        [le(0,labe[0],'2E7D32','b',None,10),le(1,labe[1],'C00000','t',None,12),le(2,labe[2],'C00000','t','dash',5),le(3,labe[3],'BF8F00','b','sysDash',5)],'MtCO2e per tahun','Tahun',f'G_Kesimpulan!$C${hrE}:$G${hrE}',yfmt='#,##0',ymin=0))
    # ---- T9 vintage
    yv=[2017,2018,2024,2026,2030]; cv=lambda y: CL(3+yv.index(y))
    r=row[0]; sh.t(f'B{r}','Tabel 133.J. Kemajuan pelaksanaan terhadap target 2030 menurut tahun data terakhir (persen); satu titik per mitigasi','tbl'); r+=1; sh.t(f'B{r}','Mitigasi','hdr')
    for y in yv: sh.n(f'{cv(y)}{r}',y,'n0')
    hrV=r; rv=r+1; items=[('Hutan tanaman PBPH-HT (data 2017)',f'{CS}!D74',2017,'BF8F00'),('Restorasi gambut (data 2018)',f'{CS}!D73',2018,'7030A0'),('Co-firing biomassa (data 2024)',f'{CS}!D72',2024,'2E7D32'),('Efisiensi energi (data awal 2026)',f'{CS}!D71',2026,'2E75B6')]
    for i,(lab,f,y,col) in enumerate(items):
        sh.t(f'B{rv+i}',lab,'txtt')
        for yy in yv: sh.f(f'{cv(yy)}{rv+i}',f if yy==y else 'NA()','pcl' if yy==y else 'pc')
    sh.t(f'B{rv+4}','Target 2030 (100 persen)','txtt')
    for yy in yv: sh.f(f'{cv(yy)}{rv+4}','1' if yy==2030 else 'NA()','pc')
    sh.t(f'B{rv+5}','Tahun data berbeda: makin lama data terakhir, makin besar ketidakpastian kemajuan sebenarnya; data FOLU 2017 dan 2018 perlu diperbarui (WP-F).','note')
    row[0]=rv+7
    lv=[dict(val_ref=f'G_Kesimpulan!$C${rv+i}:$G${rv+i}',name_ref=f'G_Kesimpulan!$B${rv+i}',name=items[i][0],color=items[i][3],pos='t',msize=11,fmt='0%') for i in range(4)]
    lv.append(dict(val_ref=f'G_Kesimpulan!$C${rv+4}:$G${rv+4}',name_ref=f'G_Kesimpulan!$B${rv+4}',name='Target 2030 (100 persen)',color='C00000',pos='t',marker='diamond',msize=12,fmt='0%'))
    charts.append(ck.chart_xml('Gambar 133.10. Keterlambatan: kemajuan pelaksanaan mitigasi CM1 terhadap target 2030 menurut tahun data terakhir (persen; satu titik per mitigasi, status E dan AC)',[],lv,'Persen terkirim terhadap target','Tahun data terakhir (jarak tidak proporsional)',f'G_Kesimpulan!$C${hrV}:$G${hrV}',yfmt='0%',ymin=0,ymax=1.1))
    # ---- tata letak
    top=row[0]+1; sh.t(f'B{top-1}','Grafik','tbl')
    pos=[]
    for k,chx in enumerate(charts):
        col=1 if k%2==0 else 9; rw=top+(k//2)*25
        pos.append((chx,(col,rw-1,7800000,4600000)))
    sh.charts=pos; sh.width('A','A',3); sh.width('B','B',62); sh.width('C','K',16)
    sh.f('A3',f'"Temuan utama: pensiun dini enam PLTU menghilangkan "&{fm("D"+str(f4+6),"0.0")}&" MtCO2 ("&{pc("I"+str(f4+6))}&" selisih energi 2030) dan mengurangi energi batubara "&{fm("E"+str(f4+6),"0")}&" TWh; sisa CM1 yang tertunda "&{fm(P+"!G56","0")}&" sampai "&{fm(P+"!H56","0")}&" MtCO2e."','txt')
    sh.A=A; sh.charts_n=len(charts)
    return sh,A
def K_Kesimpulan(g,A):
    sh=Sheet('K_Kesimpulan','FF7030A0'); G='G_Kesimpulan'
    f4=A['pd_first']; r6=f4+6; rof=lambda col,off: f'{G}!{col}{f4+off}'
    sh.t('A1','Lembar 132. Kesimpulan utama dari kemajuan model: selisih, solusi, pensiun PLTU, dan keterlambatan mitigasi','title')
    sh.t('A2','Setiap kesimpulan dihitung dari lembar model yang ada (angka berubah otomatis bila masukan berubah). Status: hasil model dengan sumber tercatat dan hitungan sederhana; bukan prakiraan. Klaim dibatasi pada ruang opsi bersumber saat ini.','note')
    sh.t('B5','Tabel 132.A. Kesimpulan utama','tbl')
    for c,t in zip('BCDE',['No','Kesimpulan','Dasar (lembar)','Catatan batas klaim']): sh.t(f'{c}6',t,'hdr')
    CS_='C_Solusi_2030'; P_='P_Portofolio'
    concl=[
     (f'"Selisih emisi 2030 antara garis dasar CPOS dan target LCCP_L: energi "&{fm(CS_+"!D11")}&" MtCO2e dan FOLU "&{fm(CS_+"!D18")}&" MtCO2e, total "&{fm(CS_+"!D11+"+CS_+"!D18")}&" MtCO2e."','C_Solusi_2030 Tabel 32.A; P_Jawaban_Utama','Sumber SNDC 2025 Tabel 1; garis dasar adalah rencana dan kebijakan, bukan prakiraan sendiri.'),
     (f'"Energi: opsi resmi (CM2) menutup "&{pc(P_+"!I45")}&" selisih; dengan turunan dari dokumen "&{pc(P_+"!I46")}&"; dengan studi pihak ketiga "&{pc(P_+"!I47")}&". Sisa "&{fm(P_+"!G48")}&" MtCO2e belum punya solusi bersumber (surya hanya sebagai sisa)."','P_Portofolio Bagian 3','Persen bertumpuk menurut tahap; tumpang tindih belum penuh dikoreksi.'),
     (f'"FOLU: turunan per aksi menutup "&{pc(P_+"!I50")}&" sampai "&{pc(P_+"!J50")}&" selisih; CM2 resmi 195 Mt ("&{pc(P_+"!I51")}&") melampaui selisih, tetapi alokasi per aksi resmi belum ada."','P_Portofolio; C_Solusi_2030 Tabel 32.C','Basis CM2 FOLU versi lama (ENDC 2021) dan SNDC berbeda.'),
     (f'"Pensiun dini PLTU adalah pengungkit energi terbesar yang bersumber: resmi "&{fm(P_+"!G14","0.0")}&" Mt ("&{pc(P_+"!M14")}&" selisih); enam PLTU prioritas "&{fm(rof("D",6),"0.0")}&" Mt ("&{pc(rof("I",6))}&"). Energi batubara berkurang "&{fm(rof("E",6),"0")}&" TWh ("&{pc(rof("F",6))}&" pembangkitan batubara ARED 2030)."','G_Kesimpulan Tabel 133.E; S_Pensiun_Dini','Basis emisi 2023 dianggap tetap sampai 2030; unit pensiun menurut studi Fadiilah dan Dye.'),
     (f'"Bila energi yang hilang diganti gas (intensitas rata-rata ARED), pengurangan netto enam PLTU turun dari "&{fm(rof("D",6),"0.0")}&" ke "&{fm(rof("H",6),"0.0")}&" Mt ("&{pc(rof("J",6))}&" selisih); bila diganti surya, dibutuhkan sekitar "&{fm(rof("G",6),"0")}&" GW."','G_Kesimpulan Tabel 133.E','Pengganti bersifat asumsi (A); dispatch dan faktor marginal per sistem belum ada.'),
     (f'"Jalur phase-down 2060, 2050, dan 2045 mengurangi "&{fm(rof("D",3),"0")}&", "&{fm(rof("D",4),"0")}&", dan "&{fm(rof("D",5),"0")}&" Mt sampai 2030 ("&{pc(rof("I",3))}&", "&{pc(rof("I",4))}&", "&{pc(rof("I",5))}&" selisih), sedangkan JETP CIPP skenario utama tidak memensiunkan PLTU sebelum 2030 ("&{fm(rof("D",0),"0")}&" Mt)."','G_Kesimpulan Tabel 133.E; S_Pensiun_Dini Tabel 122.H','Perbedaan jalur adalah temuan antar studi, bukan kesalahan data.'),
     ('"CCS Tanjung Jati B (13 Mt) dan pensiun enam PLTU bertumpuk pada unit yang sama: emisi aktual unit 5 dan 6 "&'+fm('S_CCS_TJB!C49','0.0')+'&" Mt (ERIA Tabel 4.1) sejalan dengan desain ERIA; pilih salah satu atau hitung campuran dengan daftar unit terbarui."','S_CCS_TJB; K167; K172','Biaya CCS per ton dihindari: 106 sampai 160 USD per t pada diskonto 10 persen (K172, hitungan AC dengan penalti energi asumsi); pada emisi langsung CCS menghindari lebih banyak CO2 daripada pensiun bila energi diganti gas (surya atau panas bumi membalik urutan).'),
     (f'"Pelaksanaan CM1 terlambat: sisa yang belum terkirim "&{fm(P_+"!G56","0")}&" sampai "&{fm(P_+"!H56","0")}&" MtCO2e (efisiensi "&{fm(P_+"!G6","0")}&", co-firing "&{fm(P_+"!G7","0.0")}&", hutan tanaman "&{fm(P_+"!G9","0")}&" Mt); selisih nyata indikatif menjadi "&{fm(P_+"!G57","0")}&" sampai "&{fm(P_+"!H57","0")}&" MtCO2e."','P_Portofolio Bagian 1 dan 3; G_Kesimpulan Tabel 133.G','Kemajuan memakai data terakhir yang berbeda tahunnya (2017 sampai 2026).'),
     (f'"Co-firing biomassa: realisasi PLN 1,8 Mt (2024) terhadap target 11 Mt (2030) berarti kenaikan "&{fm(G+"!"+A["cof_need"],"0.0")}&" Mt per tahun dibutuhkan, sekitar "&{fm(G+"!"+A["cof_ratio"],"0.0")}&" kali laju terakhir; bila tertahan pada 2024, sisa "&{fm(G+"!"+A["cof_gap"],"0.0")}&" Mt. Efisiensi: kenaikan "&{fm(G+"!"+A["eff_need"],"0")}&" Mt per tahun dibutuhkan 2026 ke 2030."','G_Kesimpulan Tabel 133.H dan 133.I','Garis kebutuhan adalah hitungan sederhana, bukan prakiraan.'),
     (f'"Biaya tahunan tengah lapis B energi USD "&{fm(P_+"!G53")}&" miliar (surya sisa USD "&{fm(P_+"!G54")}&" miliar); efisiensi bernilai negatif (hemat) karena biaya per ton negatif."','P_Portofolio Bagian 3','Dua koreksi diterapkan: CCS (K147: 63,7 sampai 72,4 USD per t tertangkap untuk 13 Mt, bukan 92,6; per ton dihindari dengan diskonto 10 persen 106 sampai 116, K172) dan pensiun dini (K158: rentang 13,5 sampai 32 USD per t, IESR 31 sampai 40 sebagai sensitivitas).'),
     ('"Studi lain sebagai pembanding: jalur ARED PLN memuncak 326 MtCO2e pada 2030 tanpa pensiun dini PLTU; RUPTL ARED 348 dan RE Base 354 Mt; JETP batas 250 Mt (lihat G_Data_Sumber)."','G_Data_Sumber Gambar 131.13','Cakupan berbeda; status E; tidak dijumlahkan dengan CM1 atau CM2.'),
     ('"Celah yang belum bisa dijawab: migas (inventaris, metana, biaya), alokasi per aksi 2060, biaya CCS per ton dihindari, biaya efisiensi per tCO2, dan pemeriksaan kedua oleh orang lain."','A_Kesiapan_Solusi; RESEARCH_Log_Cabang_Codex','Dicatat sebagai pekerjaan riset tim, bukan diisi estimasi.')]
    for i,(txt,base,lim) in enumerate(concl):
        r=7+i; sh.n(f'B{r}',i+1,'n0'); sh.f(f'C{r}',txt,'txt'); sh.t(f'D{r}',base,'txtt'); sh.t(f'E{r}',lim,'txtt')
    r=7+len(concl)+2
    sh.t(f'B{r}','Tabel 132.B. Angka kunci','tbl'); r+=1
    for c,t in zip('BCDE',['No','Butir','Nilai','Satuan dan sumber']): sh.t(f'{c}{r}',t,'hdr')
    keys=[('Selisih energi 2030',f'{CS_}!D11','MtCO2e','C_Solusi_2030'),('Selisih FOLU 2030',f'{CS_}!D18','MtCO2e','C_Solusi_2030'),
          ('Pensiun dini resmi (CM2)',f'{P_}!G14','MtCO2e','P_Portofolio'),('Pensiun dini enam PLTU (studi)',rof('D',6),'MtCO2','G_Kesimpulan'),
          ('Energi batubara berkurang, enam PLTU',rof('E',6),'TWh','G_Kesimpulan'),('Persen selisih energi, enam PLTU (bruto)',rof('I',6),'fraksi','G_Kesimpulan'),
          ('Persen selisih energi, enam PLTU (netto, diganti gas)',rof('J',6),'fraksi','G_Kesimpulan'),('Sisa CM1 belum terkirim, rendah',f'{P_}!G56','MtCO2e','P_Portofolio'),('Sisa CM1 belum terkirim, tinggi',f'{P_}!H56','MtCO2e','P_Portofolio'),
          ('Selisih nyata indikatif, rendah',f'{P_}!G57','MtCO2e','P_Portofolio'),('Selisih nyata indikatif, tinggi',f'{P_}!H57','MtCO2e','P_Portofolio'),('Emisi aktual TJB 5 dan 6',"S_CCS_TJB!C49",'MtCO2','S_CCS_TJB (ERIA Tabel 4.1)')]
    for i,(lab,f,u,so) in enumerate(keys):
        rr=r+1+i; sh.n(f'B{rr}',i+1,'n0'); sh.t(f'C{rr}',lab,'txtt'); sh.f(f'D{rr}',f,'pcl' if u=='fraksi' else 'n1l'); sh.t(f'E{rr}',u+'; sumber: '+so,'txtt')
    sh.width('A','A',3); sh.width('B','B',6); sh.width('C','C',112); sh.width('D','D',34); sh.width('E','E',68)
    sh.f('A3',f'"Temuan utama: selisih 2030 "&{fm(CS_+"!D11+"+CS_+"!D18","0")}&" MtCO2e; pensiun dini enam PLTU menurunkan "&{pc(rof("I",6))}&" selisih energi (bruto); keterlambatan CM1 menambah "&{fm(P_+"!G56","0")}&" sampai "&{fm(P_+"!H56","0")}&" MtCO2e."','txt')
    return sh
def make():
    g,A=G_Kesimpulan(); k=K_Kesimpulan(g,A); return k,g
if __name__=='__main__':
    k,g=make(); print(len(k.cells),len(g.cells),len(g.charts))
