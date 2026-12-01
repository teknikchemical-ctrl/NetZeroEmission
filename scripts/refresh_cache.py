"""Segarkan nilai cache rumus pada berkas LATEST setelah masukan di lembar basis berubah: buka di LibreOffice (hanya baca), hitung ulang, lalu tulis ulang elemen <v> pada sel rumus yang nilainya berbeda. Tidak menyimpan lewat LibreOffice.
Pakai: python3 scripts/refresh_cache.py [--dry]"""
import zipfile,re,sys,shutil
from xml.sax.saxutils import escape,unescape
import uno
from com.sun.star.beans import PropertyValue
F='/home/user/NetZeroEmission/Indonesia_NZE_Data_Grafik_v2_LATEST.xlsx'; DRY='--dry' in sys.argv
def pv(n,v):
    p=PropertyValue();p.Name=n;p.Value=v;return p
def colnum(s):
    n=0
    for ch in s: n=n*26+ord(ch)-64
    return n-1
ctx=uno.getComponentContext(); r=ctx.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver",ctx)
c=r.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext")
desk=c.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop",c)
doc=desk.loadComponentFromURL("file://"+F,"_blank",0,(pv("Hidden",True),pv("ReadOnly",True))); doc.calculateAll()
data={}; err={}
for s in doc.Sheets:
    cur=s.createCursor(); cur.gotoEndOfUsedArea(False); ra=cur.RangeAddress
    rng=s.getCellRangeByPosition(0,0,ra.EndColumn,ra.EndRow); data[s.Name]=rng.getDataArray()
    e=set()
    for a in rng.queryFormulaCells(4).RangeAddresses:
        for rr in range(a.StartRow,a.EndRow+1):
            for cc in range(a.StartColumn,a.EndColumn+1): e.add((rr,cc))
    err[s.Name]=e
doc.close(True)
zi=zipfile.ZipFile(F); items=[(i,zi.read(i.filename)) for i in zi.infolist()]; zi.close()
files=dict((i.filename,d) for i,d in items)
wbx=files['xl/workbook.xml'].decode(); rels=files['xl/_rels/workbook.xml.rels'].decode()
name2file={}
for nm,rid in re.findall(r'<sheet name="([^"]+)"[^>]*r:id="(rId\d+)"',wbx):
    m=re.search(r'Id="%s"[^>]*Target="([^"]+)"'%rid,rels) or re.search(r'Target="([^"]+)"[^>]*Id="%s"'%rid,rels)
    name2file['xl/'+m.group(1).replace('/xl/','').lstrip('/')]=unescape(nm)
CELL=re.compile(r'<c r="([A-Z]+)(\d+)"([^>]*)>(<f[^>]*?(?:/>|>.*?</f>))<v>([^<]*)</v></c>',re.S)
changed={}; out=[]
for it,d in items:
    n=it.filename
    if n in name2file:
        sname=name2file[n]; arr=data[sname]; E=err[sname]; s=d.decode('utf8'); cnt=[0]
        def fix(m):
            col,row,attrs,f,v=m.group(1),int(m.group(2)),m.group(3),m.group(4),m.group(5)
            ri,ci=row-1,colnum(col)
            if (ri,ci) in E or ri>=len(arr) or ci>=len(arr[ri]): return m.group(0)
            nv=arr[ri][ci]; t=re.search(r' t="(\w+)"',attrs); t=t.group(1) if t else 'n'
            if t in ('e','b'): return m.group(0)
            if isinstance(nv,float):
                try: ov=float(v)
                except ValueError: ov=None
                if ov is not None and abs(ov-nv)<=1e-9*max(1.0,abs(nv)) and t=='n': return m.group(0)
                cnt[0]+=1
                attrs2=re.sub(r' t="\w+"','',attrs)+' t="n"'
                return f'<c r="{col}{row}"{attrs2}>{f}<v>{repr(nv)}</v></c>'
            else:
                if t=='str' and unescape(v)==nv: return m.group(0)
                if t!='str' and nv=='' and v=='' : return m.group(0)
                cnt[0]+=1
                attrs2=re.sub(r' t="\w+"','',attrs)+' t="str"'
                return f'<c r="{col}{row}"{attrs2}>{f}<v>{escape(nv)}</v></c>'
        s2=CELL.sub(fix,s)
        if cnt[0]: changed[sname]=cnt[0]
        d=s2.encode('utf8')
    out.append((it,d))
print('sel yang akan diubah menurut lembar:',changed,'total',sum(changed.values()))
if not DRY:
    tmp=F+'.tmp'; zo=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
    for it,d in out: zo.writestr(it,d)
    zo.close(); shutil.move(tmp,F); print('berkas diperbarui')
