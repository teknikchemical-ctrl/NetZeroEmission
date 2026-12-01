"""QA workbook LATEST: zip utuh, jumlah lembar dan grafik, error rumus selain celah NA/IFERROR, tanda pisah panjang, 9 uji Q_Portofolio."""
import zipfile,re,sys,openpyxl
f='/home/user/NetZeroEmission/Indonesia_NZE_Data_Grafik_v2_LATEST.xlsx'
z=zipfile.ZipFile(f); assert z.testzip() is None
charts=len([n for n in z.namelist() if n.startswith('xl/charts/chart')])
dash=[n for n in z.namelist() if (n.startswith('xl/worksheets/sheet') or n=='xl/sharedStrings.xml') and re.search('[–—]',z.read(n).decode('utf8','ignore'))]
import uno
from com.sun.star.beans import PropertyValue
def pv(n,v):
    p=PropertyValue();p.Name=n;p.Value=v;return p
ctx=uno.getComponentContext(); r=ctx.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver",ctx)
c=r.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext")
desk=c.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop",c)
doc=desk.loadComponentFromURL("file://"+f,"_blank",0,(pv("Hidden",True),pv("ReadOnly",True))); doc.calculateAll(); bad={}
for s in doc.Sheets:
    cur=s.createCursor(); cur.gotoEndOfUsedArea(False)
    rng=s.getCellRangeByPosition(0,0,cur.RangeAddress.EndColumn,cur.RangeAddress.EndRow); n=0
    for a in rng.queryFormulaCells(4).RangeAddresses:
        for rr in range(a.StartRow,a.EndRow+1):
            for cc in range(a.StartColumn,a.EndColumn+1):
                fml=s.getCellByPosition(cc,rr).Formula
                if 'NA()' not in fml and 'IFERROR' not in fml: n+=1
    if n: bad[s.name]=n
nsh=doc.Sheets.Count; doc.close(True)
wb=openpyxl.load_workbook(f,read_only=True,data_only=True); q=''
for row in wb['Q_Portofolio'].iter_rows(values_only=True):
    if row[0] and 'Temuan' in str(row[0]): q=row[0]
print(f'lembar={nsh} grafik={charts} error_rumus_non_NA={bad} berkas_tanda_pisah_panjang={dash} | {q}')
sys.exit(1 if (bad or dash) else 0)
