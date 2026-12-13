"""Extrai o texto das 3 primeiras páginas de cada normativo interno para $WORK/txt/NNNN.txt.
PDF: pdftotext (poppler). DOC/ODT: LibreOffice headless (txt UTF-8)."""
import csv,os,subprocess,shutil,concurrent.futures as cf
REPO=os.environ.get('REPO','.'); WORK=os.environ['WORK']
os.makedirs(f'{WORK}/txt',exist_ok=True); os.makedirs(f'{WORK}/conv',exist_ok=True)
r=list(csv.DictReader(open(os.path.join(REPO,'indice.csv'),encoding='utf-8-sig'),delimiter=';'))
items=[x for x in r if x['arquivo_local'][:2] in [f'{i:02d}' for i in range(4,18)] and x['arquivo_local']]
def pdf(a):
    i,f=a; subprocess.run(['pdftotext','-l','3','-raw',os.path.join(REPO,f),f'{WORK}/txt/{i:04d}.txt'],capture_output=True,timeout=120)
pdfs=[(i,x['arquivo_local']) for i,x in enumerate(items) if x['arquivo_local'].endswith('.pdf')]
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(pdf,pdfs))
docs=[]
for i,x in enumerate(items):
    f=x['arquivo_local']
    if not f.endswith('.pdf'):
        p=f'{WORK}/conv/{i:04d}.'+f.rsplit('.',1)[1]; shutil.copy(os.path.join(REPO,f),p); docs.append(p)
if docs:
    subprocess.run(['soffice','--headless','--convert-to','txt:Text (encoded):UTF8','--outdir',f'{WORK}/txt']+docs,capture_output=True,timeout=1200)
print(len(items),'normativos;',len(pdfs),'pdf;',len(docs),'doc/odt')
