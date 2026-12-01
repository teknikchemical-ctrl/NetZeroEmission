"""Pustaka patch untuk loop otonom: tambah butir ke D_Register_Sumber dan konflik ke K_Konflik pada berkas base secara dinamis (tanpa nomor baris tertanam).
Pemakaian: items=load(P); reg_append(items,rows); kon_append(items,conf); save(P,items)."""
import re,zipfile,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from xlsxkit import istr,num
RA='customFormat="false" ht="35.05" hidden="false" customHeight="false" outlineLevel="0" collapsed="false"'
RA2='customFormat="false" ht="23.85" hidden="false" customHeight="false" outlineLevel="0" collapsed="false"'
def load(P):
    z=zipfile.ZipFile(P); items=[[i,z.read(i.filename)] for i in z.infolist()]; z.close(); return items
def save(P,items):
    zo=zipfile.ZipFile(P,'w',zipfile.ZIP_DEFLATED)
    for it,d in items: zo.writestr(it,d)
    zo.close()
def _get(items,fn):
    for it in items:
        if it[0].filename==fn: return it
def sheetfile(items,name):
    wbx=_get(items,'xl/workbook.xml')[1].decode(); rels=_get(items,'xl/_rels/workbook.xml.rels')[1].decode()
    rid=re.search(r'<sheet name="%s"[^>]*r:id="(rId\d+)"'%name,wbx).group(1)
    m=re.search(r'Id="%s"[^>]*Target="([^"]+)"'%rid,rels) or re.search(r'Target="([^"]+)"[^>]*Id="%s"'%rid,rels)
    return 'xl/'+m.group(1).replace('/xl/','').lstrip('/')
def reg_append(items,rows):
    """rows: (dokumen,tabel,butir,nilai,satuan,catatan). Nomor lanjut dari butir terakhir."""
    fn=sheetfile(items,'D_Register_Sumber'); it=_get(items,fn); s=it[1].decode('utf8')
    last=max(int(x) for x in re.findall(r'<row r="(\d+)"',s)); m=re.search(r'<c r="A%d"[^>]*><v>(\d+)</v>'%last,s); assert m,'baris terakhir register bukan butir'
    n0=int(m.group(1)); out=''
    for k,(a,b,c,e,f,g) in enumerate(rows):
        rr=last+1+k
        out+=f'<row r="{rr}" {RA}>'+num(f'A{rr}',164,n0+1+k)+istr(f'B{rr}',39,a)+istr(f'C{rr}',39,b)+istr(f'D{rr}',39,c)+istr(f'E{rr}',39,e)+istr(f'F{rr}',39,f)+istr(f'G{rr}',39,g)+'</row>'
    s=s.replace('</sheetData>',out+'</sheetData>'); L1=last+len(rows)
    s=re.sub(r'D6:D%d\b'%last,f'D6:D{L1}',s); s=re.sub(r'B6:B%d\b'%last,f'B6:B{L1}',s); s=re.sub(r'A1:L%d\b'%last,f'A1:L{L1}',s); s=re.sub(r'A5:G%d\b'%last,f'A5:G{L1}',s)
    it[1]=s.encode('utf8')
    for o in items:
        if o[0].filename.startswith('xl/worksheets/sheet') and o[0].filename!=fn:
            t=o[1].decode('utf8')
            if 'D_Register_Sumber!' in t:
                t2=re.sub(r'(D_Register_Sumber!\$?[BD]\$?6:\$?[BD]\$?)%d\b'%last,lambda mm:mm.group(1)+str(L1),t)
                t2=re.sub(r'(COUNTA\(D_Register_Sumber!D6:D%d\)</f><v>)(\d+)(</v>)'%L1,lambda mm:mm.group(1)+str(n0+len(rows))+mm.group(3),t2)
                if t2!=t: o[1]=t2.encode('utf8')
    return n0+len(rows)
def kon_append(items,conf):
    """conf: (id,besaran,satuan,v1,s1,v2,s2,v3,s3). Dimasukkan setelah K terakhir; catatan akhir dipindah ke bawah."""
    fn=sheetfile(items,'K_Konflik'); it=_get(items,fn); s=it[1].decode('utf8')
    ks=[(int(r),int(k)) for r,k in re.findall(r'<c r="A(\d+)"[^>]*t="inlineStr"><is><t[^>]*>K(\d+)</t>',s)]
    last_row=max(r for r,_ in ks); last_k=max(k for _,k in ks)
    note_old=max(int(x) for x in re.findall(r'<row r="(\d+)"',s)); assert note_old>last_row,'catatan akhir tidak ditemukan'
    i=s.find(f'<row r="{note_old}"'); j=s.find('</row>',i)+6; note=s[i:j]; s=s[:i]+s[j:]
    out=''
    for k,(idv,q,u,v1,s1,v2,s2,v3,s3) in enumerate(conf):
        r=last_row+1+k
        c=istr(f'A{r}',39,idv)+istr(f'B{r}',39,q)+istr(f'C{r}',39,u)+num(f'D{r}',62,v1)+istr(f'E{r}',39,s1)+num(f'F{r}',62,v2)+istr(f'G{r}',39,s2)
        c+=(num(f'H{r}',62,v3)+istr(f'I{r}',39,s3)) if v3 is not None else f'<c r="H{r}" s="39"/><c r="I{r}" s="39"/>'
        c+=f'<c r="J{r}" s="39"/><c r="K{r}" s="39"/>'+istr(f'L{r}',39,'Dicatat, belum dianalisis')
        out+=f'<row r="{r}" {RA2}>'+c+'</row>'
    note_new=last_row+len(conf)+2
    for col in 'ABCDEF': note=note.replace(f'{col}{note_old}',f'{col}{note_new}')
    note=note.replace(f'r="{note_old}"',f'r="{note_new}"')
    s=s.replace('</sheetData>',out+note+'</sheetData>')
    s=re.sub(r'A1:L%d\b'%note_old,f'A1:L{note_new}',s); s=s.replace(f'A{note_old}:F{note_old}',f'A{note_new}:F{note_new}')
    it[1]=s.encode('utf8'); new_k=last_k+len(conf); new_last=last_row+len(conf)
    for o in items:
        n=o[0].filename
        if n.startswith('xl/worksheets/sheet'):
            t=o[1].decode('utf8')
            t2=re.sub(r'COUNTA\(K_Konflik!A5:A%d\)</f><v>(\d+)</v>'%last_row,lambda mm:f'COUNTA(K_Konflik!A5:A{new_last})</f><v>{int(mm.group(1))+len(conf)}</v>',t)
            if t2!=t: o[1]=t2.encode('utf8')
        elif n=='xl/sharedStrings.xml':
            t=o[1].decode('utf8'); t2=t.replace(f'K25 sampai K{last_k}',f'K25 sampai K{new_k}')
            if t2!=t: o[1]=t2.encode('utf8')
    return new_k
def norm(t): return re.sub(r'[\s­,.]','',t.replace('−','-').replace('–','-'))
_TXT={}
def has(stem,*vals):
    import glob
    if not _TXT:
        for p in glob.glob('/tmp/claude-0/alltxt/*.txt'):
            if not p.endswith('.lay.txt'): _TXT[os.path.basename(p)[:-4]]=norm(open(p,encoding='utf8',errors='ignore').read())
    t=''.join(v for k,v in _TXT.items() if k.startswith(stem))
    return [x for x in vals if norm(x) not in t]
