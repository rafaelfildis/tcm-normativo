import os
import json,re,collections,csv,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from classify import natureza,temas,nz
from mun import build_gaz,municipio
o=json.load(open(os.environ['WORK']+'/ementas.json'))
ORD=['Lei Orgânica do TCM – LC nº 06/1991','Lei Complementar nº 040/2014 (dá nova redação a dispositivos da LC 06/91)','Lei Complementar Nº 60 de 17 de Agosto de 2026','Lei 13.205/14','Novo Regimento Interno – Res. 1392/2019','Resoluções','Instruções','Instruções Camerais','Pareceres Normativos','Notas Técnicas SCE','Notas Recomendatórias','Atos da Presidência','Portarias','Ordens de serviço']
CATS={c:('Lei/Regimento' if c.startswith('Lei') or c.startswith('Novo') else c) for c in ORD}
GAZ=build_gaz(o)
rows=[]
for x in o:
    t=x['titulo']; e=x['ementa']; fonte=x['fonte']
    # Atos de fiscalização: ementa padronizada a partir do título
    if x['cat']=='Atos da Presidência' and re.search(r'auditori|inspe[çc]|monitoramento|levantamento',t,re.I) and fonte=='título':
        tipo=re.search(r'(monitoramento de auditoria[^–-]*|auditoria operacional nacional do suas|auditoria (?:de conf\.?|tem[aá]tica|tem\.?|coord\.?)?[^–-]*|inspe[çc][ãa]o(?: in loco)?(?: auditoria)?)',t,re.I)
        tp=re.sub(r'\s+',' ',tipo.group(1)).strip(' -–').capitalize() if tipo else 'Fiscalização'
        tp=re.sub(r'\btem\.?$|\btem\.? ','temática ',tp).replace('tematica','temática').replace('Auditoria de conf.','Auditoria de conformidade').replace('Auditoria conf','Auditoria de conformidade').replace('coord.','coordenada').replace('op. ','operacional ').replace('nac. ','nacional ').strip().replace('tem.','temática').replace('Tem.','Temática').replace('coord.','coordenada')
        un=re.search(r'\b(PMs?|CM)\b\.?\s*(?:DE\s+)?([^–\-]+)',t)
        if un:
            org={'PM':'Prefeitura Municipal de','PMs':'Prefeituras Municipais —','CM':'Câmara Municipal de'}[un.group(1)]
            alvo=None
            alvo=municipio(t,GAZ) or un.group(2).strip().title()
            e=f'Designa equipe técnica para {tp.lower()} na {org} {alvo}.'.replace(' De ',' de ').replace(' Do ',' do ').replace(' Da ',' da ')
            fonte='título (padronizado)'
    obs=[]
    head=t+' '+x['txt'][:700]
    for m in re.finditer(r'\((?:Alterad[ao]|Revogad[ao]|Republicad[ao])[^)]{3,120}\)|\b(?:Revogad[ao]|Cancelad[ao]|Alterad[ao]) (?:pela|pelo|em raz)[^.;\n)]{3,110}',head,re.I):
        s=re.sub(r'\s+',' ',m.group(0)).strip('() ')
        if s not in obs: obs.append(s)
    e=re.sub(r'^\(?(Alterad[ao]|Revogad[ao]|Republicad[ao])[^)]*\)\s*','',e).strip()
    e=re.sub(r'^(\(Alterad[ao][^)]*\)\s*)+','',e)
    e=re.sub(r'^\*?\s*republicada[^)]*?(?=[A-Z][a-z]+ )','',e)
    e=re.split(r'\s(?:O|0) (?:TRIBUNAL DE CONTAS|PRESIDENTE DO)\b',e)[0].strip()
    e=re.sub(r'^INSTRU[ÇC][ÃA]O\s*N[º°o]\s*','Instrução nº ',e)
    if len(e)>450:
        cut=e[:450].rsplit('. ',1)[0] if '. ' in e[:450] else e[:450].rsplit(' ',1)[0]+' (…)'
        e=cut
    if not e.endswith(('.',')','…')): e+='.'
    OV={'Lei Complementar nº 040/2014 (dá nova redação a dispositivos da LC 06/91)':('Dá nova redação a dispositivos da Lei Complementar nº 006/1991 (Lei Orgânica do TCM), institui o Diário Oficial Eletrônico, introduz modificações na estrutura administrativa do TCM/BA e dá outras providências.',['Regimento interno e organização do TCM','Transparência, LAI, LGPD e ouvidoria','Tecnologia da informação e segurança da informação']),
        'Novo Regimento Interno – Res. 1392/2019':('Regimento Interno do Tribunal de Contas dos Municípios do Estado da Bahia: organização, competências dos órgãos, funcionamento do Pleno e das Câmaras, processos de controle externo, prazos, recursos e sanções.',['Regimento interno e organização do TCM','Processo de controle externo (rito, prazos, recursos, denúncias)']),
        'Lei Orgânica do TCM – LC nº 06/1991':(None,['Regimento interno e organização do TCM','Processo de controle externo (rito, prazos, recursos, denúncias)','Débitos, multas, ressarcimento e cobrança'])}
    nat=natureza(x['cat'],t+' '+e)
    tm=temas(t+' '+e,nat)
    if x['cat'] in OV:
        if OV[x['cat']][0]: e=OV[x['cat']][0]; fonte='documento (resumo)'
        tm=OV[x['cat']][1]
    mun=municipio(t+' '+e if x['cat']!='Portarias' else e,GAZ) if nat.startswith('Ato de fisc') else ''
    rows.append(dict(categoria=CATS[x['cat']],categoria_site=x['cat'],numero=x['numero'],data=x['data'],titulo=t,ementa=e,
        tema_principal=tm[0],temas='; '.join(tm),natureza=nat,municipio=mun,observacoes='; '.join(obs),fonte_ementa=fonte,arquivo=x['arquivo'],url=x['url']))
rows.sort(key=lambda r:(ORD.index(r['categoria_site']),-int(re.sub(r'\D','',r['data'][:4]) or 0)))
json.dump(rows,open(os.environ['WORK']+'/rows.json','w'),ensure_ascii=False)
c=collections.Counter(); 
for r in rows:
    for t in r['temas'].split('; '): c[t]+=1
for k,v in c.most_common(): print(v,k)
print(collections.Counter(r['natureza'] for r in rows))
