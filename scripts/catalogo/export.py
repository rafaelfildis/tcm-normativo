import os
import json,csv,collections,re,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
REPO=os.environ.get('REPO','.'); OUT=os.environ.get('OUT',REPO)
R=json.load(open(os.environ['WORK']+'/rows.json'))
for r in R:
    if not r['municipio'] and 'Bom Jesus da Lapa' in r['titulo']: r['municipio']='Bom Jesus da Lapa'
GH='https://github.com/rafaelfildis/tcm-normativo/blob/main/'
COLS=[('categoria','Categoria'),('numero','Número'),('data','Data'),('titulo','Título no site'),('ementa','Ementa / objeto'),('tema_principal','Tema principal'),('temas','Todos os temas'),('natureza','Natureza'),('municipio','Município (fiscalizações)'),('observacoes','Alterações / situação'),('fonte_ementa','Fonte da ementa'),('arquivo','Arquivo no repositório'),('url','URL original')]
# CSV
with open(f'{OUT}/catalogo-normativos-internos.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';'); w.writerow([c[1] for c in COLS])
    for r in R: w.writerow([r[c[0]] for c in COLS])
# XLSX
wb=Workbook(); ws=wb.active; ws.title='Catálogo'
H=Font(bold=True,color='FFFFFF'); F=PatternFill('solid',fgColor='1F3864')
ws.append([c[1] for c in COLS])
for c in ws[1]: c.font=H; c.fill=F; c.alignment=Alignment(wrap_text=True,vertical='center')
for r in R:
    ws.append([r[c[0]] for c in COLS])
    cell=ws.cell(ws.max_row,12); cell.hyperlink=GH+r['arquivo']; cell.font=Font(color='0563C1',underline='single')
    if r['url'].startswith('http'):
        u=ws.cell(ws.max_row,13); u.hyperlink=r['url']; u.font=Font(color='0563C1',underline='single')
W=[16,14,11,40,70,34,50,28,20,30,18,40,40]
for i,wd in enumerate(W,1): ws.column_dimensions[get_column_letter(i)].width=wd
for row in ws.iter_rows(min_row=2):
    for c in row[3:10]: c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
# Resumo por categoria
s=wb.create_sheet('Resumo por categoria')
nats=['Norma para os jurisdicionados','Orientação aos jurisdicionados','Lei / Regimento de regência do TCM','Administração interna do TCM','Ato de fiscalização (designação de equipe)']
s.append(['Categoria']+nats+['Total'])
cats=list(dict.fromkeys(r['categoria'] for r in R))
cnt=collections.Counter((r['categoria'],r['natureza']) for r in R)
for c in cats: s.append([c]+[cnt[(c,n)] for n in nats]+[sum(cnt[(c,n)] for n in nats)])
s.append(['Total']+[sum(cnt[(c,n)] for c in cats) for n in nats]+[len(R)])
for c in s[1]: c.font=H; c.fill=F; c.alignment=Alignment(wrap_text=True)
for c in s[s.max_row]: c.font=Font(bold=True)
s.column_dimensions['A'].width=26
for i in range(2,8): s.column_dimensions[get_column_letter(i)].width=20
# Temas
t=wb.create_sheet('Temas')
tp=collections.Counter(r['tema_principal'] for r in R); ta=collections.Counter(x for r in R for x in r['temas'].split('; '))
tc=collections.defaultdict(collections.Counter)
for r in R:
    for x in r['temas'].split('; '): tc[x][r['categoria']]+=1
t.append(['Tema','Como tema principal','Total de normativos que tratam do tema','Distribuição por categoria'])
for k,v in ta.most_common(): t.append([k,tp[k],v,'; '.join(f'{a} ({b})' for a,b in tc[k].most_common())])
for c in t[1]: c.font=H; c.fill=F; c.alignment=Alignment(wrap_text=True)
for i,wd in enumerate([52,16,20,90],1): t.column_dimensions[get_column_letter(i)].width=wd
# Notas
n=wb.create_sheet('Notas')
for line in ['Escopo: normativos do submenu "Legislação/Orientação Interna" do site do TCM-BA (coleta de 13/12/2026), 959 itens com arquivo baixado.',
 'Excluídos: Constituição Federal, Constituição Estadual, Outras Leis (legislação externa) e Boletins Informativos (Outros Tribunais e Temas de Controle Externo).',
 'Ementa: título do site quando já descreve o objeto; quando o título é genérico (ex.: "ORDEM DE SERVIÇO 14 – 2026", "Portaria – BIRITINGA"), a ementa foi extraída do próprio documento (bloco de ementa ou dispositivo do "RESOLVE"). A coluna "Fonte da ementa" indica a origem.',
 'Atos de fiscalização: ementa padronizada a partir do título (tipo de ação e unidade fiscalizada); nomes de servidores foram suprimidos.',
 'Temas: atribuídos por regras de palavras-chave sobre título e ementa (36 temas). O tema principal é o primeiro assunto mencionado. Revisar manualmente os 20 a 30 itens marcados como "Outros / não classificado".',
 'Natureza: "Norma para os jurisdicionados" (obriga prefeituras, câmaras e entidades municipais), "Orientação aos jurisdicionados" (instruções, instruções camerais, pareceres normativos, notas), "Administração interna do TCM" (gestão do próprio Tribunal), "Ato de fiscalização" (designação de equipes para auditorias e inspeções) e "Lei / Regimento".',
 'Alterações / situação: anotações de alteração, revogação ou cancelamento que constam do título ou do cabeçalho do documento. A ausência de anotação não garante vigência.',
 'Documentos digitalizados sem texto (OS 15 e 16/2026 e Lei Orgânica) tiveram a ementa lida visualmente ou informada a partir do título.']:
    n.append([line])
n.column_dimensions['A'].width=160
for row in n.iter_rows():
    row[0].alignment=Alignment(wrap_text=True,vertical='top')
wb.save(f'{OUT}/catalogo-normativos-internos.xlsx')
# Markdown
L=['# Catálogo dos normativos internos do TCM-BA','',f'{len(R)} normativos do submenu "Legislação/Orientação Interna" do site do TCM-BA (coleta de 13/12/2026), com ementa/objeto e temas. Ficam de fora a legislação externa (CF, Constituição Estadual, Outras Leis) e os boletins de outros tribunais. Planilha com filtros: [catalogo-normativos-internos.xlsx](catalogo-normativos-internos.xlsx). Critérios em `scripts/catalogo/README.md`.','',
 '## Quantidade por categoria e natureza','','| Categoria | Normas p/ jurisdicionados | Orientações | Lei/Regimento | Administração interna | Atos de fiscalização | Total |','|---|---:|---:|---:|---:|---:|---:|']
for c in cats: L.append(f'| {c} | '+' | '.join(str(cnt[(c,x)]) for x in nats)+f' | {sum(cnt[(c,x)] for x in nats)} |')
L.append('| **Total** | '+' | '.join(f'**{sum(cnt[(c,x)] for c in cats)}**' for x in nats)+f' | **{len(R)}** |')
L+=['','## Temas','','| Tema | Tema principal | Total de normativos |','|---|---:|---:|']
for k,v in ta.most_common(): L.append(f'| {k} | {tp[k]} | {v} |')
for c in cats:
    rs=[r for r in R if r['categoria']==c]
    L+=['',f'## {c} ({len(rs)})','','| Nº | Data | Ementa / objeto | Temas | Arquivo |','|---|---|---|---|---|']
    for r in rs:
        e=r['ementa'].replace('|','/'); 
        if r['observacoes']: e+=f" _({r['observacoes'].replace('|','/')})_"
        L.append(f"| {r['numero'].replace('|','/')} | {r['data']} | {e} | {r['temas']} | [{r['arquivo'].rsplit('.',1)[-1]}]({r['arquivo'].replace(' ','%20')}) |")
open(f'{OUT}/catalogo-normativos-internos.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('ok',len(R))
