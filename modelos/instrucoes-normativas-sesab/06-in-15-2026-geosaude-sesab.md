<!-- Fonte: 06-in-15-2026-geosaude-sesab.docx (convertido automaticamente; consulte o original para formatação, timbre e tabelas) -->

**GOVERNO DO ESTADO DA BAHIA**

**SECRETARIA DA SAÚDE (SESAB)**

**INSTRUÇÃO NORMATIVA Nº 15/2026**

> *Institui o Programa Geosaúde – Cartografia e Geoprocessamento em Saúde no âmbito da Secretaria da Saúde do Estado da Bahia – SESAB, estabelece as diretrizes para produção, tratamento, armazenamento e disponibilização de dados geoespaciais de saúde, define competências institucionais, padrões tecnológicos de integração, requisitos de interoperabilidade e as normas de segurança da informação aplicáveis à matéria.*

**A Coordenação de Gestão de Sistemas de Tecnologias de Informação e Comunicação na Saúde - CGTICS RESOLVE estabelecer as diretrizes obrigatórias para a produção, gestão, integração e disponibilização de dados geoespaciais de saúde no âmbito da Secretaria da Saúde do Estado da Bahia – SESAB, nos termos a seguir.**

# CAPÍTULO I – DAS DISPOSIÇÕES PRELIMINARES E CONCEITOS FUNDAMENTAIS

**Art. 1º** Esta Instrução Normativa institui o Programa Geosaúde – Cartografia e Geoprocessamento em Saúde no âmbito da SESAB, regulamentando a produção, o tratamento, o armazenamento, a integração e a disponibilização de dados geoespaciais voltados ao planejamento, à gestão, à vigilância e à assistência em saúde no Estado da Bahia.

**Art. 2º** Para os fins desta Instrução Normativa, consideram-se as seguintes definições:

1.  Análise espacial: conjunto de procedimentos matemáticos e estatísticos aplicados a dados georreferenciados para identificação de padrões, tendências, clusters (aglomerações) e correlações espaciais de fenômenos de saúde;

2.  Camada geoespacial vetorial: conjunto de dados geográficos representados por geometrias do tipo ponto, linha e polígono, estruturados para descrever feições espaciais discretas. Essas camadas podem ser sobrepostas e analisadas de forma integrada em Sistemas de Informação Geográfica (SIG), permitindo relacionar diferentes fenômenos espaciais;

3.  Camada geoespacial matricial: é um dado do tipo raster, formado por uma grade de linhas e colunas que estrutura uma matriz. Esse tipo de dado representa as informações por meio de células, ou pixels, e compõe imagens obtidas por satélites, radares, drones e fotografias aéreas.;

4.  Dado geoespacial de saúde: qualquer informação relativa à saúde que possua componente de localização geográfica, incluindo endereços de unidades de saúde, localização de eventos epidemiológicos, distribuição territorial de agravos, áreas de cobertura assistencial e informações socioterritoriais que impactam os determinantes de saúde;

5.  Geoprocessamento: conjunto de tecnologias e técnicas computacionais voltadas à coleta, ao tratamento, à análise e à visualização de dados geoespaciais, incluindo Sistemas de Informação Geográfica (SIG/GIS), sensoriamento remoto, cartografia digital e análise espacial;

6.  Geosaúde: programa institucional da SESAB que reúne as iniciativas de georreferenciamento, geoprocessamento, análise espacial, produção cartográfica voltadas ao planejamento e publicação dos dados geoespaciais, à gestão e à vigilância em saúde do Estado da Bahia;

7.  Infraestrutura de Dados Espaciais (IDE): conjunto integrado de tecnologias, políticas, padrões e arranjos institucionais que facilitam a disponibilização e o acesso a dados geoespaciais, promovendo o compartilhamento e a interoperabilidade entre diferentes sistemas e organizações;

8.  Geocodificação: processo de conversão de endereços ou descrições de localidades em coordenadas geográficas, possibilitando a espacialização de registros administrativos e assistenciais;

9.  Mapa temático de saúde: representação cartográfica que exibe a distribuição espacial de indicadores, eventos ou recursos de saúde sobre uma base geográfica, podendo ser estático ou interativo;

10. Metadados: conjunto de informações descritivas sobre os dados, incluindo as características do seu levantamento, produção, qualidade e estrutura de armazenamento, essenciais para promover a sua documentação, integração e disponibilização;

11. SIG WEB: plataforma de gerenciamento de dados geográficos que permite armazenar, analisar e manipular dados espaciais (geográficos) em ambiente Web, seja em redes corporativas (intranet) ou por meio da Internet;

12. Sensoriamento remoto: ciência que visa a obtenção de imagens da superfície terrestre por meio de sensores que fazem a detecção e medição quantitativa das respostas das interações da radiação eletromagnética dos materiais terrestres;

13. Sistema de Informação Geográfica (SIG/GIS): plataforma computacional que integra, armazena, edita, analisa, compartilha e exibe informações geograficamente referenciadas, permitindo a sobreposição de camadas de dados para análise espacial;

14. Sistema geodésico de referência: utilizado para definir coordenadas geográficas na superfície terrestre, essencial para a precisão e georreferenciamento de dados geoespaciais. O SIRGAS 2000 é o sistema oficial definido pelo IBGE a partir da Resolução 01/2015.

**Art. 3º** A cartografia e o geoprocessamento constituem ferramentas estratégicas para a gestão do SUS no Estado da Bahia, com impactos significativos e comprovados nas seguintes dimensões:

> **I -** Planejamento territorial em saúde: identificação de vazios assistenciais, análise de cobertura da rede de atenção, dimensionamento de serviços com base na distribuição populacional e apoio à regionalização do SUS, contribuindo para a equidade no acesso aos serviços de saúde;
>
> **II -** Vigilância epidemiológica e ambiental: mapeamento de áreas de risco, detecção de Hotspot de agravos, monitoramento da dispersão de doenças, análise de determinantes socioambientais e apoio à resposta rápida em emergências em saúde pública, incluindo desastres ambientais;
>
> **III -** Gestão de recursos e logística: otimização de rotas de transporte sanitário, planejamento da distribuição de insumos e medicamentos, gestão territorial de equipes de saúde e apoio à descentralização de ações;
>
> **IV -** Tomada de decisão baseada em evidências: geração de painéis geográficos interativos, relatórios geoespaciais e análises espaciais preditivas que subsidiam gestores na formulação de políticas públicas de saúde com precisão territorial;
>
> **V -** Transparência e participação social: disponibilização de mapas interativos e painéis geográficos acessíveis ao cidadão, promovendo a transparência ativa, fortalecendo a política de dados abertos e assegurando o cumprimento da Lei de Acesso à Informação.
>
> **Parágrafo único.** O uso de geotecnologias em saúde é reconhecido pela Organização Mundial da Saúde (OMS) e pelo Ministério da Saúde como instrumento essencial para a qualificação da gestão do SUS, devendo ser adotado de forma integrada às demais estratégias de transformação digital em saúde.

# CAPÍTULO II – DA ABRANGÊNCIA E DAS COMPETÊNCIAS INSTITUCIONAIS

**Art. 4º** As normativas aqui dispostas aplicam-se a todas as Superintendências, Diretorias, Coordenações e demais unidades administrativas ou assistenciais da SESAB, incluindo as unidades da Rede Própria Direta e Indireta, que produzam, utilizem, tratem ou disponibilizem dados geoespaciais de saúde.

**Art. 5º** Fica estabelecida a seguinte distribuição de competências para o Programa Geosaúde:

> **I -** Competência tecnológica: a definição da plataforma SIG institucional, da arquitetura tecnológica, dos padrões de armazenamento, integração e interoperabilidade dos dados geoespaciais é de competência exclusiva da Coordenação de Gestão de Sistemas de Tecnologias de Informação e Comunicação na Saúde (CGTICS);
>
> **II -** Competência de análise e inteligência: a produção de análises espaciais, mapas temáticos, relatórios geoespaciais e painéis geográficos será conduzida pela Diretoria de Gestão da Informação em Saúde (DGIS), em articulação com o Centro de Inteligência em Saúde da Bahia (CIS-BA, IN nº 10/2024) e com as áreas finalísticas demandantes;
>
> **III -** Competência das áreas finalísticas: as Superintendências, Diretorias e demais unidades são responsáveis por fornecer os dados de saúde necessários ao georreferenciamento, validar os produtos cartográficos gerados e definir as necessidades de análise espacial específicas de sua área de atuação;
>
> **IV -** Competência compartilhada: a definição de prioridades, a validação de indicadores geoespaciais e o planejamento estratégico do Programa Geosaúde serão conduzidos conjuntamente pela CGTICS, pela DGIS e pelas áreas finalísticas, mediante Grupo de Trabalho específico.
>
> **Parágrafo único.** A partir da publicação desta portaria, nenhuma unidade da SESAB poderá contratar, desenvolver ou implantar sistemas de geoprocessamento ou SIG sem antes solicitar análise técnica e obter autorização formal da CGTICS. O descumprimento poderá resultar em medidas administrativas. Projetos que já estejam em andamento não serão interrompidos, porém, a CGTICS deve ser acionada para acompanhar e validar as iniciativas.

**Art. 6º** Compete exclusivamente à CGTICS, no que se refere ao Programa Geosaúde:

> **I -** Avaliar, validar, homologar e definir as ferramentas e plataformas de SIG a serem utilizadas institucionalmente, garantindo a padronização tecnológica em toda a rede;
>
> **II -** Definir a arquitetura do banco de dados geoespacial, os padrões de armazenamento, os formatos de dados aceitos e os requisitos de qualidade e metadados;
>
> **III -** Garantir a integração dos dados geoespaciais com os sistemas institucionais da SESAB, em especial o AGHUse (IN nº 06/2024), a REDS (IN nº 09/2024), o CIS-BA (IN nº 10/2024), o Minha Saúde, os painéis de Business Intelligence (IN nº 07/2024) e as futuras soluções tecnológicas desenvolvidas no âmbito da SESAB, que possuam relação direta ou indireta com a matéria;
>
> **IV -** Prover e manter a infraestrutura tecnológica e equipamentos necessários ao funcionamento da plataforma SIG WEB institucional, incluindo servidores, serviços de mapas (Web Map Service – WMS, Web Feature Service – WFS) e bases cartográficas;
>
> **V -** Promover a interoperabilidade com bases geoespaciais de outros órgãos estaduais, municipais e federais, incluindo o IBGE, o Ministério da Saúde, a SEPLAN e os consórcios intermunicipais de saúde;
>
> **VI -** Conduzir ou supervisionar os processos de aquisição e contratação de soluções de geoprocessamento, em observância ao Decreto Estadual nº 15.404/2014 e à IN nº 08/2024;
>
> **VII -** Capacitar os profissionais das áreas finalísticas quanto ao uso das ferramentas de geoprocessamento, produção, manipulação e interpretação de análises espaciais.
>
> VIII – Atualizar os dados e metadados produzidos pela SESAB na plataforma da Infraestrutura de Dados Espaciais do Estado da Bahia – IDE-BA.

# 

# CAPÍTULO III – DOS PADRÕES TÉCNICOS E REQUISITOS OBRIGATÓRIOS

**Art. 7º** Toda produção, armazenamento e disponibilização de dados geoespaciais de saúde no âmbito da SESAB deverá observar, obrigatoriamente, os seguintes padrões técnicos:

> **I -** Sistema de referência geodésica: SIRGAS 2000 (Sistema de Referência Geocêntrico para as Américas), conforme determinação do IBGE (Resolução 01/2015), com sistema de coordenadas geográficas (latitude/longitude) em graus decimais;
>
> **II -** Formatos de dados aceitos: Shapefile (.shp), Geodatabase (.gdb), GeoJSON (.geojson), GeoPackage (.gpkg), KML/KMZ (.kml/.kmz), GeoTIFF (.tif), bem como outros formatos que venham a ser homologados pelo Open Geospatial Consortium (OGC). Também são aceitas bases estruturadas em bancos de dados relacionais com suporte a dados geoespaciais. Fica vedada a utilização de formatos proprietários fechados sem a devida autorização da CGTICS.
>
> **III -** Padrões de interoperabilidade: conformidade com os padrões OGC (Open Geospatial Consortium), incluindo WMS (Web Map Service), WFS (Web Feature Service), WCS (Web Coverage Service) e CSW (Catalogue Service for the Web);
>
> **IV -** Metadados: toda camada geoespacial deverá conter metadados descritivos completos, conforme o perfil MGB (Metadados Geoespaciais do Brasil), incluindo título, descrição, fonte dos dados, data de produção, escala, sistema de referência, frequência de atualização e responsável;
>
> **V -** Qualidade posicional: os dados georreferenciados deverão atender a padrões mínimos de precisão posicional compatíveis com a escala de utilização, devendo a CGTICS definir os parâmetros de tolerância para cada tipo de aplicação;
>
> **VI -** Bases cartográficas de referência: bases de dados fornecidas por instituições governamentais federais e estaduais, como o Instituto Brasileiro de Geografia e Estatística (IBGE) e a Superintendência de Estudos Econômicos e Sociais da Bahia (SEI-BA). Essas bases incluem dados essenciais como malhas municipais, setores censitários, regiões de saúde e macrorregiões. É imperativo que sua aplicação respeite as aplicabilidades e restrições detalhadas nos metadados correspondentes.

**Art. 8º** A plataforma SIG WEB institucional da SESAB deverá contemplar, no mínimo, as seguintes camadas geoespaciais estratégicas:

> **I -** Rede de atenção à saúde: localização georreferenciada de todas as unidades de saúde da rede própria, indireta e contratualizada, com classificação por tipo de estabelecimento, nível de atenção e serviços ofertados;
>
> **II -** Cobertura assistencial: áreas de abrangência das unidades de saúde, regiões de saúde, macrorregiões de saúde e territórios de atuação dos consórcios intermunicipais;
>
> **III -** Indicadores epidemiológicos: distribuição espacial de agravos, incidências, prevalências e taxas de mortalidade, com granularidade municipal ou por setor censitário, quando disponível;
>
> **IV -** Determinantes sociais e ambientais: dados socioterritoriais que impactam a saúde, incluindo índices de vulnerabilidade social, saneamento básico, abastecimento de água, áreas de risco ambiental e indicadores socioeconômicos;
>
> **V -** Logística e transporte sanitário: rotas de transporte de pacientes, localização de bases do SAMU, rotas de distribuição de insumos e medicamentos;
>
> **VI -** Infraestrutura de TIC: localização dos pontos de conectividade, áreas de cobertura de internet e pontos de telessaúde, em integração com a IN nº 11/2026.

# CAPÍTULO IV – DA INTEGRAÇÃO COM OS SISTEMAS INSTITUCIONAIS

**Art. 9º** Os dados geoespaciais produzidos no âmbito do Programa Geosaúde deverão ser integrados aos seguintes sistemas e plataformas institucionais da SESAB:

> **I -** Rede Estadual de Dados em Saúde – REDS (IN nº 09/2024): os dados de localização das unidades de saúde e a distribuição territorial dos atendimentos registrados na REDS deverão alimentar as camadas geoespaciais, possibilitando a visualização da trajetória do paciente no território;
>
> **II -** Centro de Inteligência em Saúde da Bahia – CIS-BA (IN nº 10/2024): os painéis geográficos e mapas interativos integrarão o repositório do CIS-BA, subsidiando a tomada de decisão estratégica dos gestores;
>
> **III -** Painéis de Business Intelligence (IN nº 07/2024): os indicadores geoespaciais deverão ser incorporados aos painéis de BI, enriquecendo as visualizações com a dimensão territorial;
>
> **IV -** Portal de Gestão da Saúde – PGS: os mapas temáticos e painéis geográficos de acesso público serão disponibilizados no PGS, promovendo a transparência e o controle social.

**Art. 10º** A geocodificação dos registros assistenciais e administrativos da SESAB será realizada de forma automatizada, sempre que possível, por meio de integração com os sistemas de cadastro (CADSUS, CNES) e com as bases de endereços oficiais.

> **Parágrafo único.** Os processos de geocodificação automatizada poderão utilizar soluções de Inteligência Artificial, nos termos da IN nº 14/2026, para melhoria da precisão posicional e resolução de ambiguidades de endereços.

# CAPÍTULO V – DA PROTEÇÃO DE DADOS E DA SEGURANÇA DA INFORMAÇÃO

**Art. 11º** O tratamento de dados geoespaciais de saúde observará rigorosamente:

> **I -** A Lei Geral de Proteção de Dados Pessoais – LGPD (Lei nº 13.709/2018), especialmente no que tange à anonimização de dados quando da produção de mapas com granularidade que permita a identificação direta ou indireta de indivíduos;
>
> **II -** A Política de Segurança da Informação do Estado da Bahia;
>
> **III -** A Instrução Normativa nº 02/2024 da CGTICS;
>
> **IV -** A Instrução Normativa nº 04/2024 da CGTICS.
>
> **§ 1º** Dados geoespaciais com granularidade pontual (coordenadas de domicílio de pacientes) são classificados como dados sensíveis e deverão ser tratados exclusivamente de forma agregada ou anonimizada para fins de divulgação e disponibilização pública.
>
> **§ 2º** O acesso a dados geoespaciais nominais ou individualizáveis será restrito aos profissionais autorizados, mediante justificativa funcional e observância das normas de acesso previstas na IN nº 02/2024.

# CAPÍTULO VI – DOS PROJETOS ESTRATÉGICOS

**Art. 12º** O Programa Geosaúde contemplará, inicialmente, os seguintes projetos estratégicos:

> **I -** Mapa Interativo da Rede de Atenção à Saúde: plataforma web interativa com a localização georreferenciada de todas as unidades de saúde do Estado, filtros por tipo de estabelecimento, nível de atenção, serviços ofertados e horário de funcionamento, disponível ao cidadão no Portal de Gestão da Saúde;
>
> **II -** Painéis Geoepidemiológicos: mapas interativos integrados ao CIS-BA para monitoramento em tempo real da distribuição territorial de agravos prioritários, surtos e emergências em saúde pública;
>
> **III -** Georreferenciamento da Regulação: integração de dados de regulação ambulatorial e de urgência com análise espacial, permitindo a visualização da origem e destino dos pacientes regulados e a identificação de vazios assistenciais;
>
> **IV -** Atlas da Saúde da Bahia: publicação periódica contendo mapas temáticos, indicadores geoespaciais e análises territoriais sobre a situação de saúde no Estado, em formato digital e interativo;
>
> **V -** Geoprocessamento aplicado a desastres e emergências: ferramentas de análise espacial para apoio à resposta a desastres naturais, epidemias e situações de emergência em saúde pública, em integração com a Defesa Civil e demais órgãos competentes.

# CAPÍTULO VII – DAS DISPOSIÇÕES FINAIS

**Art. 13º** A CGTICS promoverá programas periódicos de capacitação em geoprocessamento e análise espacial para os profissionais das áreas finalísticas da SESAB, visando a disseminação do uso de geotecnologias na gestão e na vigilância em saúde.

**Art. 14º** A CGTICS poderá firmar parcerias, termos de cooperação técnica e convênios com instituições acadêmicas, centros de pesquisa, órgãos de governo e organismos internacionais para o desenvolvimento e fortalecimento do Programa Geosaúde, observadas as normas legais aplicáveis.

**Art. 15º** A CGTICS realizará, anualmente, revisão das diretrizes desta Instrução Normativa, avaliando a adequação das normas frente à evolução tecnológica e às necessidades institucionais.

**Art. 16º** Os casos omissos e as exceções técnicas não previstas nesta Instrução Normativa serão deliberados pela CGTICS, em conjunto com as áreas finalísticas envolvidas e, quando necessário, com o Gabinete da SESAB.

**Art. 17º** Esta Instrução Normativa entra em vigor na data de sua publicação.
