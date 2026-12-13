import os
import csv, re, os, sys, json, unicodedata
REPO=os.environ.get('REPO','.'); TXT=os.environ['WORK']+'/txt'
r=list(csv.DictReader(open(os.path.join(REPO,'indice.csv'),encoding='utf-8-sig'),delimiter=';'))
items=[x for x in r if x['arquivo_local'][:2] in [f'{i:02d}' for i in range(4,18)] and x['arquivo_local']]
START=re.compile(r'^\s*(O|A)\s+(PRESIDENTE|PRESIDENCIA|PRESIDÊNCIA|TRIBUNAL|GOVERNADOR|SEGUNDA|PRIMEIRA|PLENO|CONSELHEIR|CORREGEDOR|VICE|SUPERINTENDENTE|DIRETOR|COORDENADOR|SECRET|COMISS)|^\s*(CONSIDERANDO|RESOLVE)',re.I)
HEAD=re.compile(r'(ORDEM DE SERVI|PORTARIA|RESOLU|ATO\b|ATO N|INSTRU|LEI|PARECER|NOTA)',re.I)
def clean(s): return re.sub(r'\s+',' ',s).strip(' -–—:;.')+'.' if s.strip() else ''
def ementa_from_text(t):
    lines=[l.strip() for l in t.splitlines() if l.strip()][:40]
    # find header line index
    hi=None
    for i,l in enumerate(lines[:12]):
        if HEAD.search(l) and re.search(r'\d',l): hi=i; break
    if hi is None: return ''
    buf=[]
    for l in lines[hi+1:hi+15]:
        if START.search(l): break
        if re.match(r'^(Ementa|Categoria|Número|Data)',l): continue
        buf.append(l)
    s=' '.join(buf)
    s=re.sub(r'^.*?(?=\b(Disp[õo]e|Estabelece|Regulamenta|Regula|Institui|Aprova|Altera|Atualiza|Designa|Indica|Disciplina|Orienta|Fixa|Divulga|Define|Cria|Revoga|D[áa] nova|Determina|Prorroga|Homologa|Torna|Autoriza|Concede|Recomenda|Trata|Constitui|Organiza|Normatiza|Consolida|Delega|Fica|Suspende|Inicia)\b)','',s) if re.search(r'\b(Disp[õo]e|Estabelece|Regulamenta|Regula|Institui|Aprova|Altera|Atualiza|Designa|Indica|Disciplina|Orienta|Fixa|Divulga|Define|Cria|Revoga|D[áa] nova|Determina|Prorroga|Homologa|Torna|Autoriza|Concede|Recomenda|Trata|Constitui|Organiza|Normatiza|Consolida|Delega|Suspende|Inicia)\b',s) else ''
    s=re.split(r'\s(?:0|O) PRESIDENTE|\sO TRIBUNAL|\sCONSIDERANDO',s)[0]
    if 25<len(s)<900 and re.search(r'[a-zà-ú]{3}',s): return clean(s)
    return ''
def resolve_text(t):
    m=re.search(r'(RESOLVE|R E S O L V E|COMUNICA/RESOLVE|DETERMINA)\s*[:,]?\s*(.{40,900})',t,re.S)
    if not m: return ''
    g=re.split(r'\n\s*(?:Art\.?\s*2|2\s*[-–.]|II\s*[-–])',m.group(2))[0]
    s=re.sub(r'^(Art\.?\s*1[º°o]?\.?\s*[-–]?\s*|1\s*[-–.]\s*|I\s*[-–]\s*)','',g.strip())
    s=re.sub(r'\s+',' ',s)
    s=re.split(r'\s(?:PRESID[ÊE]NCIA DO TRIBUNAL|GABINETE DA PRESID|SALA DAS SESS|Salvador,|Publique-se)',s)[0]
    s=re.sub(r'^[Dd]esignar (?:o|a|os|as) (?:servidor(?:a|es|as)?|Auditor(?:a|es|as)?[^,]*?|Analistas?[^,]*?)\b.*?,? (para|como) ',r'Designa servidores \1 ',s)
    s=re.sub(r'^(?:[Cc]onsiderar alterada,? |[Aa]lterar )a lotação d[oa] servidor(a?) .*?ocupante do cargo (?:efetivo )?de ([^,]+?),.*?passando a servir n(?:a|o) ',r'Altera a lotação de servidor\1 (cargo: \2), passando a servir na ',s)
    s=s[:1].upper()+s[1:]
    return clean(s[:400].rsplit(' ',1)[0] if len(s)>400 else s)
OVR={446:'Designa Grupo de Trabalho com o objetivo de realizar estudos e pesquisas com vistas ao aperfeiçoamento da Lei Complementar nº 06/91 (Lei Orgânica do TCM/BA).',
     447:'Altera a composição do Grupo de Trabalho designado pela Ordem de Serviço nº 42/2023, que tem por objetivo realizar estudos e pesquisas com vistas ao aperfeiçoamento da Resolução nº 1.392/2019 (Regimento Interno).',
     435:'Lei Orgânica do Tribunal de Contas dos Municípios do Estado da Bahia: organização, competência, jurisdição e funcionamento do TCM/BA.'}
WEAK=re.compile(r'^(ORDEM DE SERVI[ÇC]O|PORTARIA( DE FISCALIZA[ÇC][ÃA]O)?( N[º°o])?|LEI|ATO|RESOLU[ÇC][ÃA]O|NOVO REGIMENTO|LEI COMPLEMENTAR|LEI ORG)[\s\dº°nN./–-]*',re.I)
def title_core(x):
    t=x['titulo']
    t=re.sub(r'^(Homologad[ao].{0,120}?\d{2,4}\s*-\s*)','',t,flags=re.I)
    # "X - X (detalhe)" duplication in pareceres
    m=re.match(r'^(.{5,120}?) - \1\s*(.*)$',t)
    if m: t=m.group(1)+(' '+m.group(2) if m.group(2) else '')
    return t
out=[]
for i,x in enumerate(items):
    p=f'{TXT}/{i:04d}.txt'; t=open(p,encoding='utf-8',errors='ignore').read() if os.path.exists(p) else ''
    tc=title_core(x); src='título'
    em=ementa_from_text(t)
    weak = len(tc)<45 or bool(re.fullmatch(r'[\W\d]*',WEAK.sub('',tc))) or x['categoria'] in ('Portarias','Ordens de serviço') and len(tc)<60
    if i in OVR: e,src=OVR[i],'documento (leitura visual)'
    elif em and (weak or len(em)>len(tc)+30 and x['categoria'] not in ('Instruções Camerais','Pareceres Normativos')): e,src=em,'documento (ementa)'
    elif weak and resolve_text(t): e,src=resolve_text(t),'documento (dispositivo)'
    else: e=clean(tc)
    out.append(dict(idx=i,cat=x['categoria'],titulo=x['titulo'],ementa=e,fonte=src,arquivo=x['arquivo_local'],numero=x['numero'],data=x['data'],url=x['url_arquivo'],txt=t[:6000]))
json.dump(out,open(os.environ['WORK']+'/ementas.json','w'),ensure_ascii=False)
import collections
print(collections.Counter((o['cat'],o['fonte']) for o in out))
