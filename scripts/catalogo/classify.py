import os
import json,re,unicodedata
def nz(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
# (tema, [regex sobre texto normalizado sem acento])
TEMAS=[
('Fiscalização de municípios (auditorias e inspeções)', r'\bauditori|inspec|isnpec|in loco|fiscalizac(ao|oes) tematica|fiscacizac|fiscalizacao crianca|fiscaliza(cao|coes) (em|na|no|nas|nos|programad)|portaria de fiscalizacao|plano anual de fiscalizacao|\bpaf\b|monitoramento de auditoria|levantamento'),
('Saúde', r'saude|\bsus\b|\basps\b|medicament|hospital|psf|programa saude da familia|agentes comunitarios'),
('Educação, FUNDEB/FUNDEF e precatórios', r'educac|ensino|fundeb|fundef|magisterio|transporte escolar|precatori|merenda|alimentacao escolar|docente|primeira infancia|creche|\bmde\b'),
('Assistência social', r'\bsuas\b|assistencia social|bolsa familia|cadunico'),
('Obras e serviços de engenharia', r'\bobras?\b|engenharia|pavimenta|urbaniza|limpeza urbana|infraestrutura'),
('Licitações, contratos e convênios', r'licita|contrat(o|os|acao|acoes|ad)|pregao|pregoeiro|14\.133|8\.666|ata de registro|registro de precos|credenciamento|ticket|aquisicao de veiculo|aquisicoes de mercadorias|conveni|fiscal(is)? de contrato|dispensa|inexigib|compras'),
('Terceiro setor e consórcios', r'oscip|organizac(ao|oes) socia|terceiro setor|consorcio|contrato de gestao|subvenc|entidades? sem fins'),
('Pessoal dos municípios e limites de despesa', r'despesas? (com|de|total com) pessoal|admiss|aposentad|pension|concurso|cargos? (em )?comission|contratac(ao|oes) temporar|folha de pagamento|servidores? (municipa|publicos municipa|de outras)|piso salarial|gratificac(ao|oes) a servidores|reconducao das despesas|terco de ferias|decimo terceiro|13o|honorarios|vencimentos atrasados|conselho tutelar|numero (total )?de servidores|remuneracao de cargos|gestao de pessoal'),
('Agentes políticos e subsídios', r'agentes? politic|edis\b|ajuda de custo|subsidi|prefeit[oa]s?\b.*(remunera|subsid)|vereador|secretarios municipais'),
('Câmaras municipais (duodécimo e art. 29-A)', r'camara(s)? municipa|29-a|duodecimo|poder legislativo municipal|\bcm\b'),
('Previdência (RPPS e contribuições)', r'previd|rpps|\binss\b|regime proprio|contribuic(ao|oes) (previd|patronal)|cessao onerosa'),
('Responsabilidade fiscal e endividamento', r'responsabilidade fiscal|\blrf\b|101/2000|limites? (de|da|das|com) (despesa|gasto|endividamento|pessoal)|limite prudencial|restos a pagar|divida|operac(ao|oes) de credito|receita corrente liquida|equilibrio|metas fiscais|disponibilidade de caixa|gestao fiscal|\brgf\b'),
('Orçamento e classificações orçamentárias', r'orcament|natureza(s)? de (despesa|receita)|classificac(ao|oes) (da|das) (receita|despesa)|\bppa\b|\bldo\b|\bloa\b|plano plurianual|diretrizes orcamentarias|creditos? (adiciona|suplementar|especia)|cronograma financeiro|fonte 97|1\.?268|anexo unico da resolucao|ato (da presidencia )?(n[o ]*)?344|emendas? parlamentar|fonte(s)? de recurso'),
('Contabilidade pública e patrimônio', r'contab|pcasp|mcasp|siafic|patrimon|bens (moveis|imoveis|patrimoniais)|livros|escritura|balanc|inventario|almoxarifado|depreciac|demonstrac(ao|oes) contab|pipcp|valores pertencentes|regime de adiantamento|adiantamento|regime de caixa|consolidacao das contas|especificacoes de despesa'),
('Receita, tributos e dívida ativa', r'receita(s)? (propria|tribut|municipa)|tribut|imposto|\biss\b|\biptu\b|divida ativa|renuncia de receita|royalt|cfem|transferencias? (constituc|voluntar|intergov)|aldir blanc|nota fiscal|intervencao no dominio|\bibs\b|cgibs|parcelamento.*fazenda|cosip|taxa'),
('Prestação de contas e remessa de dados (SIGA/e-TCM)', r'prestac(ao|oes) de contas|\bsiga\b|e-tcm|remessa|envio (de|da|dos) (dados|document|informac)|documentacao mensal|contas (anuais|de governo|de gestao)|entidades selecionadas|sicco|modelo\d|ordenadores? de despesa|farol|sistema de captura|tomadas? de contas|1\.?06[0-5]|1\.?282|1\.?293|1\.?277|contas mensais|prazo(s)? para (envio|protocolo|apresentac)'),
('Transparência, LAI, LGPD e ouvidoria', r'transparencia|acesso a informac|12\.527|lgpd|protecao de dados|ouvidori|\bpntp\b|portal|dados abertos|publicidade|diarios? oficia'),
('Controle interno e integridade', r'controle interno|integridade|compliance|etica|anticorrupc|12\.846|corregedori|improbidade|8\.429|declarac(ao|oes) de (bens|imposto)|conflito de interesse|nepotismo'),
('Débitos, multas, ressarcimento e cobrança', r'multa|ressarc|imputac|debito|cobranca|parcelamento|titulo executivo|condenac|credito(s)? decorrente'),
('Processo de controle externo (rito, prazos, recursos, denúncias)', r'denuncia|representac|tomada de contas especial|recurso|consulta|rito|processo (eletronico|de contas)|julgamento|parecer previo|sess(ao|oes)|pauta|intimac|citac|notificac|prazo(s)? process|processos fisicos|prorrogac(ao|ao) do prazo|prorrogar|rejeicao|suspensao (da fluencia|de prazo|dos prazos)|fluencia de prazo|tramitac|instruc(ao|oes) processual|medida cautelar|sustentac'),
('Regimento interno e organização do TCM', r'regimento interno|1\.?392|estrutura (tecnico|administrativ|organizac)|lei organica|13\.205|inspetori|unidades? (regionais|administrativ)|competencia(s)? (das|dos|da|do) (unidade|setor|gerencia|superintend|diretor)|organiza(cao|r) (e|o) funcionamento|regulamento|conselheiro(s)? substitut|substituicao eventual|lista de auditores|ministerio publico (especial )?de contas|fundo de reaparelhamento|frm|eleic(ao|oes)|vice-presid|irce|subordinac(ao|oes) jurisdic|jurisdicionados a|rede operativa|camaras do tcm|1a e 2a camaras|integrantes das camaras|controladoria interna|orgaos tecnicos e administrativos|ministerio publico especial|art\. 17 da lei complementar'),
('Gestão de pessoas do TCM', r'servidor(es|a|as)? (do|deste) tribunal|lotac|lotad|avaliac(ao|oes) de desempenho|progress|promoc|estagi|cargo(s)? (efetivo|comissionad|de provimento)|ferias|licenc|jornada|frequencia|ponto eletronico|teletrabalho|gratificac|remuneracao dos servidores|plano de cargos|quadro de pessoal|auxilio|beneficio|parcela variavel|membro auxiliar|afastament|a disposicao|remoc|transf\.? irces|movimentacao dos servidores|junta medica|carreira|substituicao temporaria|funcao gratificada|nomeac|exoner|designa(r|cao) .*(servidor|funcao)|cedid|cessao de servidor|assessor'),
('Diárias e deslocamentos', r'diaria|valores fixados no anexo|passage|deslocament|viage'),
('Expediente, recesso e funcionamento', r'expediente|recesso|ponto facultativo|feriado|horario|funcionamento do tribunal|atividades presenciais|retomada|copa do mundo|carnaval|sao joao|interrupcao|ambiente de trabalho|presencia'),
('Pandemia (COVID-19)', r'covid|coronavirus|pandemi|calamidade|emergencia de saude'),
('Comissões, comitês e grupos de trabalho', r'grupo de trabalho|comiss(ao|oes)|comite|rede cooperativa|colegiado|equipe (tecnica|de apoio|responsavel)|nucleo'),
('Tecnologia da informação e segurança da informação', r'tecnologia da informac|seguranca da informac|sistema(s)? (informatizado|eletronico)|informatica|software|digital|governanca de ti|\bti\b|inteligencia artificial|assinatura eletronica|certificado digital|diario oficial eletronico'),
('Capacitação e Escola de Contas', r'escola de contas|capacitac|treinament|curso|educacao corporativa|evento|seminario'),
('Planejamento estratégico e gestão institucional', r'planejamento estrategico|plano (de gestao|estrategico|anual)|indicadores|gestao de riscos|governanca|plano de logistica|sustentabilidade|qualidade|marp|programa de|acordo de cooperac|termo de cooperac|cooperacao tecnica|atricon|irb\b'),
('Ética, disciplina e correição no TCM', r'assedio|disciplinar|ajustamento de conduta|termo circunstanciado|presentes e brindes|codigo de etica|sindicancia|correic'),
('Avaliação da gestão municipal (IEGM, TAG e indicadores)', r'iegm|indice de efetividade|ajustamento de gestao|\btag\b|agenda estrategica|ranking|indicador'),
('Comunicação institucional e identidade visual', r'comunicacao institucional|logomarca|identidade visual|acessibilidade'),
('Transição de mandato municipal', r'transmissao de cargos|transicao (de governo|de mandato)|final de mandato|ultimo ano de mandato'),
('Festejos e eventos municipais', r'festejos|juninos|carnaval|shows|eventos festivos'),
('Contratações e gestão administrativa do próprio TCM', r'agente(s)? de contratac|equipe de licitac|unidade gestora do contrato|fiscal(is)? de contrato|almoxarifado do tcm|frota|veiculo|aquisic|suprimento de fundos|proc\.? adm|processo administrativo|14\.133|cessao de dependencias|imovel'),
]
TEMAS=[(t,re.compile(p)) for t,p in TEMAS]
INTERNO_CATS={'Ordens de serviço','Portarias'}
TCMN=re.compile(r'tribunal de contas dos municipios( do estado da bahia)?|tcm[-/ ]?ba')
INTERNO=r'servidor(es|a|as)? (efetivos )?(do|deste) (tcm|tribunal)|no ambito (do|deste) (tcm|tribunal)|ambito interno|irce|camaras do tcm|1a e 2a camaras|integrantes das camaras|orgaos tecnicos e administrativos|regimento interno|junta medica|logomarca|identidade visual|conselheir|assedio|disciplinar|presentes e brindes|controladoria interna|rede operativa|ministerio publico especial|sessao|sessoes|jornada de trabalho|expediente|recesso|teletrabalho|diarias|grupo de trabalho|comissao|comite|agentes? de contratac|pregoeir|planejamento estrategico|escola de contas|lotacao|subordinac|unidades do tcm|politica de|atividades presenciais|retorno gradual|substituicao eventual|lista de auditores'
JURIS=r'jurisdicionad|municipios|municipal|municipais|gestores|entes|prefeitur|camaras? municipa|mesas? de camara|prestac(ao|oes) de contas|siga|e-tcm|remessa|administracao direta|admissoes|aposentadorias|ordenadores|contas mensais|natureza(s)? de (despesa|receita)|classificac(ao|oes) (da|das) (receita|despesa)|fonte|rgf|relatorio de gestao fiscal'
def natureza(cat,txt):
    n=TCMN.sub('tcm',nz(txt))
    if re.search(r'auditori|inspec|isnpec|in loco|portaria de fiscaliza|fiscalizac|fiscacizac|monitoramento de auditoria|revoga o ato',n) and re.search(r'\bpms?\b|prefeitura|camara municipal|\bcm\b|municipio de',n):
        return 'Ato de fiscalização (designação de equipe)'
    if cat in ('Instruções','Instruções Camerais','Pareceres Normativos','Notas Técnicas SCE','Notas Recomendatórias'):
        return 'Orientação aos jurisdicionados'
    if cat.startswith('Lei') or cat.startswith('Novo Regimento'):
        return 'Lei / Regimento de regência do TCM'
    interno=bool(re.search(INTERNO,n)); juris=bool(re.search(JURIS,n))
    if cat=='Resoluções':
        return 'Administração interna do TCM' if interno and not re.search(r'jurisdicionad|prefeitur|camaras? municipa|mesas? de camara|prestac(ao|oes) de contas',n) else 'Norma para os jurisdicionados'
    return 'Norma para os jurisdicionados' if juris and not interno else 'Administração interna do TCM'
def temas(texto,nat,fallback=''):
    n=TCMN.sub('tcm',nz(texto))
    hits=[(p.search(n).start(),k,t) for k,(t,p) in enumerate(TEMAS) if p.search(n)]
    out=[t for _,_,t in sorted(hits)]
    if nat=='Ato de fiscalização (designação de equipe)' or out[:1]==['Fiscalização de municípios (auditorias e inspeções)']: pass
    if nat=='Ato de fiscalização (designação de equipe)':
        out=[t for t in out if t not in ('Gestão de pessoas do TCM','Comissões, comitês e grupos de trabalho','Processo de controle externo (rito, prazos, recursos, denúncias)','Regimento interno e organização do TCM')]
        out=['Fiscalização de municípios (auditorias e inspeções)']+[t for t in out if t!='Fiscalização de municípios (auditorias e inspeções)']
    if nat=='Administração interna do TCM':
        out=[t for t in out if t not in ('Pessoal dos municípios e limites de despesa','Licitações, contratos e convênios','Educação, FUNDEB/FUNDEF e precatórios','Saúde','Câmaras municipais (duodécimo e art. 29-A)')] + (['Contratações e gestão administrativa do próprio TCM'] if re.search(r'licita|contrat|pregoeir',n) and 'Contratações e gestão administrativa do próprio TCM' not in out else [])
    else:
        out=[t for t in out if t not in ('Gestão de pessoas do TCM','Contratações e gestão administrativa do próprio TCM','Diárias e deslocamentos')]
    if not out and fallback: return temas(fallback[:1500],nat)
    return out or ['Outros / não classificado']
MUN=re.compile(r'(?:prefeitura municipal de|c[âa]mara municipal de|munic[íi]pio de|\bPM\.?|\bCM\.?)\s+(?:DE\s+|DO\s+|DA\s+)?([A-ZÁÉÍÓÚÂÊÔÃÕÇa-záéíóúâêôãõç\' ]{3,40}?)(?=\s*[–\-,.(]|\s+(?:exerc|com|relativ|a fim|para|refer|NP|FN|\d)|\s*$)',re.I)
def municipio(t):
    m=MUN.search(t)
    if not m: return ''
    s=m.group(1).strip()
    s=re.sub(r'\s+(e|E)\s+[A-Z].*$','',s)
    return s.title().replace(' De ',' de ').replace(' Do ',' do ').replace(' Da ',' da ').replace(' Dos ',' dos ').replace(' Das ',' das ')
