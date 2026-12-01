"""Loop iterasi 1: terapkan koreksi K147. Batas atas biaya CCS TJB untuk dua unit 13 Mt adalah USD 72,4 per tCO2 (ERIA Tabel 5.12, pipa), bukan 92,6 (kasus satu unit 6,5 Mt, Tabel 5.12 baris 1 unit).
Sebelum: D_Opsi_Solusi E205 = 92,6; sesudah: 72,4. Nilai turunan dihitung ulang oleh scripts/refresh_cache.py setelah perakitan."""
import re,zipfile,sys
P=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/base_model.xlsx'
zi=zipfile.ZipFile(P); items=[(i,zi.read(i.filename)) for i in zi.infolist()]; zi.close()
wbx=dict((i.filename,d) for i,d in items)['xl/workbook.xml'].decode(); rels=dict((i.filename,d) for i,d in items)['xl/_rels/workbook.xml.rels'].decode()
def sheetfile(nm):
    rid=re.search(r'<sheet name="%s"[^>]*r:id="(rId\d+)"'%nm,wbx).group(1)
    m=re.search(r'Id="%s"[^>]*Target="([^"]+)"'%rid,rels) or re.search(r'Target="([^"]+)"[^>]*Id="%s"'%rid,rels)
    return 'xl/'+m.group(1).replace('/xl/','').lstrip('/')
F_D=sheetfile('D_Opsi_Solusi'); F_A=sheetfile('A_Kesiapan_Solusi'); F_K=sheetfile('K_Konflik')
zo=zipfile.ZipFile(P,'w',zipfile.ZIP_DEFLATED); done=[]
for it,d in items:
    n=it.filename
    if n==F_D:
        s=d.decode('utf8'); a='<c r="E205" s="61" t="n"><v>92.6</v></c>'; assert a in s
        s=s.replace(a,'<c r="E205" s="61" t="n"><v>72.4</v></c>'); d=s.encode('utf8'); done.append('E205')
    elif n==F_A or n=='xl/sharedStrings.xml':
        s=d.decode('utf8')
        if '63,7 sampai 92,6' in s: s=s.replace('63,7 sampai 92,6','63,7 sampai 72,4'); done.append('Q22 '+n)
        d=s.encode('utf8')
    elif n==F_K:
        s=d.decode('utf8'); i=s.find('>K147<'); assert i>0
        j=s.find('</row>',i); row=s[i:j]
        row2=row.replace('Dicatat, belum dianalisis','Diterapkan 1 Des 2026 (loop 1): D_Opsi_Solusi E205 diubah dari 92,6 ke 72,4')
        row2=row2.replace('Belum dikoreksi di judul P_Portofolio, menunggu keputusan','Sudah dikoreksi di judul (loop 1)')
        s=s[:i]+row2+s[j:]; d=s.encode('utf8'); done.append('K147 status')
    zo.writestr(it,d)
zo.close(); print('patch_loop_001 selesai:',done)
