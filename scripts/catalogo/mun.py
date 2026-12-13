import os
import re,unicodedata
def k(s): return re.sub(r'\s+',' ',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().upper()).strip()
FIX={'SANTA LUZ':'SANTALUZ','LIVRAMENTO DE N. SENHORA':'LIVRAMENTO DE NOSSA SENHORA','VIT. DA CONQUISTA':'VITORIA DA CONQUISTA','EULIDES DA CUNHA':'EUCLIDES DA CUNHA','DE SANTALUZ':'SANTALUZ','CONC. CRISTOPOLIS':'CRISTOPOLIS'}
def build_gaz(o):
    gaz={}
    for x in o:
        t=x['titulo']; txt=re.sub(r'\s+',' ',x['txt'])
        for m in re.finditer(r'(?:PREFEITURA|C[ÂA]MARA) MUNICIPAL D[EOA]S?\s+([A-ZÀ-Ý\'][A-ZÀ-Ý\' ]{2,35}?)(?=\s*(?:[,.;–(-]|-BA|/BA|EXERC|PARA|COM |REFERENTE|RELATIV|A FIM|NO |NA |SOB|$))',txt):
            n=m.group(1).strip()
            if len(n.split())<=5: gaz.setdefault(k(n),n.title())
        for m in re.finditer(r'\bPM\s+([A-ZÀ-Ý][A-ZÀ-Ý\'. ]{2,35}?)\s*[–-]',t):
            n=m.group(1).strip()
            if not re.search(r'\sE\s',k(n)): gaz.setdefault(k(n),n.title())
    for a,b in FIX.items(): gaz.pop(k(a),None)
    return gaz
def find(t,gaz):
    m=re.search(r'\b(?:PM|CM)\s+(?:DE\s+)?(.+)$',t)
    if not m: return ''
    rest=k(m.group(1))
    for a,b in FIX.items():
        if rest.startswith(k(a)): rest=b+rest[len(k(a)):]
    best=''
    for g in gaz:
        if (rest==g or rest.startswith(g+' ') or rest.startswith(g+'-') or rest.startswith(g+',')) and len(g)>len(best): best=g
    if best: return gaz[best].replace(' De ',' de ').replace(' Do ',' do ').replace(' Da ',' da ').replace(' Dos ',' dos ').replace(' Das ',' das ')
    return re.split(r'\s*[–-]\s*',m.group(1))[0].strip().title()
EXTRA=['Cachoeira','Brumado','Luís Eduardo Magalhães','Nova Canaâ','Gongogi','Itagimirim']
POST={'Vit. Da Conquista':'Vitória da Conquista','Itória da Conquista':'Vitória da Conquista','Pindai':'Pindaí','Conc. do Coité':'Conceição do Coité','Conc. do Jacuipe':'Conceição do Jacuípe','Gov. Mangabeira':'Governador Mangabeira','Alagaoinhas':'Alagoinhas','Coronel Jão Sá':'Coronel João Sá','Nazare':'Nazaré','Ilheus':'Ilhéus','Morro do Chapeu':'Morro do Chapéu','Retirolandia':'Retirolândia','Livramento De N. Senhora':'Livramento de Nossa Senhora','Ssa Semob':'Salvador','Santa Barbara':'Santa Bárbara','Itambe':'Itambé','Côcos':'Cocos','Luis Eduardo Magalhães':'Luís Eduardo Magalhães','Nova Canaâ':'Nova Canaã','Eulides da Cunha':'Euclides da Cunha','Santa Luz':'Santaluz','Novo Horizonte-Ba':'Novo Horizonte','Cairu-Ba':'Cairu','Curaça':'Curaçá','Itagí':'Itagi'}
def municipio(t,gaz):
    for e in EXTRA: gaz.setdefault(k(e),e)
    r=find(t,gaz)
    if not r:
        m=re.search(r'(?:Prefeitura Municipal|C[âa]mara Municipal|Munic[íi]pio) d[eo]\s+([A-ZÀ-Ýa-zà-ý\' ]{3,40}?)(?=\s*(?:[,.;–(]|-BA|/BA|\s-\s|exerc|com |relativ|a fim|para|$))',t,re.I)
        r=m.group(1).strip().title().replace(' De ',' de ').replace(' Do ',' do ').replace(' Da ',' da ').replace(' Das ',' das ').replace(' Dos ',' dos ') if m else ''
    r=re.sub(r'-Ba$','',r)
    return POST.get(r,r)
