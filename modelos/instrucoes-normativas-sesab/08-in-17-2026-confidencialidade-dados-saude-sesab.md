<!-- Fonte: 08-in-17-2026-confidencialidade-dados-saude-sesab.docx (convertido automaticamente; consulte o original para formatação, timbre e tabelas) -->

**GOVERNO DO ESTADO DA BAHIA**

**SECRETARIA DA SAÚDE (SESAB)**

**INSTRUÇÃO NORMATIVA Nº 17/2026**

> *Dispõe sobre as diretrizes de confidencialidade, sigilo, segurança e tratamento de dados de saúde no âmbito da Secretaria da Saúde do Estado da Bahia – SESAB, em conformidade com a Lei Geral de Proteção de Dados (Lei nº 13.709/2018 – LGPD), a Lei de Acesso à Informação (Lei nº 12.527/2011), o Marco Civil da Internet (Lei nº 12.965/2014), as Resoluções do Conselho Federal de Medicina (CFM) aplicáveis ao sigilo profissional e ao prontuário eletrônico do paciente, e os demais diplomas legais correlatos, estabelecendo papéis institucionais, bases legais, controles de segurança, regime de incidentes e sanções.*

**A Coordenação de Gestão de Sistemas de Tecnologias de Informação e Comunicação na Saúde – CGTICS RESOLVE estabelecer as diretrizes obrigatórias para a confidencialidade, o sigilo profissional, a segurança e o tratamento de dados pessoais e dados pessoais sensíveis de saúde no âmbito da SESAB, nos termos a seguir.**

**CAPÍTULO I – DAS DISPOSIÇÕES PRELIMINARES E DA BASE LEGAL**

**Art. 1º** Esta Instrução Normativa estabelece as diretrizes obrigatórias de confidencialidade, sigilo, segurança e tratamento de dados pessoais e dados pessoais sensíveis de saúde produzidos, coletados, armazenados, processados, transmitidos, compartilhados ou descartados no âmbito da Secretaria da Saúde do Estado da Bahia – SESAB, suas unidades da rede direta e indireta, suas concessionárias, organizações sociais, fundações, contratadas e demais parceiros institucionais.

**Art. 2º** A presente Instrução Normativa fundamenta-se nos seguintes diplomas legais e normativos, sem prejuízo de outras normas que venham a regular a matéria:

> **I -** Constituição Federal de 1988, em especial os incisos X, XII e LXXIX do art. 5º, que asseguram a inviolabilidade da intimidade, da vida privada, do sigilo de dados e o direito fundamental à proteção de dados pessoais;
>
> **II -** Lei nº 13.709, de 14 de agosto de 2018 – Lei Geral de Proteção de Dados Pessoais (LGPD), em especial os arts. 5º, 6º, 7º, 11, 13, 14, 18, 23, 25, 33 a 36, 41, 46 a 49 e 52;
>
> **III -** Lei nº 12.527, de 18 de novembro de 2011 – Lei de Acesso à Informação (LAI), e a Lei Estadual nº 12.618/2012, que a regulamenta no âmbito do Estado da Bahia;
>
> **IV -** Lei nº 12.965, de 23 de abril de 2014 – Marco Civil da Internet, e o Decreto nº 8.771/2016 que a regulamenta;
>
> **V -** Lei nº 8.080, de 19 de setembro de 1990 – Lei Orgânica do SUS, em especial o art. 7º, inciso V, que assegura o direito à informação sobre a saúde;
>
> **VI -** Resolução CFM nº 1.821/2007 e atos normativos correlatos, sobre digitalização e uso de sistemas informatizados para guarda e manuseio do prontuário eletrônico;
>
> **VII -** Código de Ética Médica (Resolução CFM nº 2.217/2018) e códigos de ética das demais profissões da saúde quanto ao sigilo profissional;
>
> **VIII -** Política Nacional de Segurança da Informação – Decreto Federal nº 9.637/2018;
>
> **IX -** Normas de Segurança da Informação do Estado da Bahia, publicadas pelo FORTIC/SAEB, e a Política Estadual de Proteção de Dados Pessoais;
>
> **X -** Portaria GM/MS nº 1.434/2020 e a Estratégia de Saúde Digital para o Brasil 2020–2028, além das normativas da Rede Nacional de Dados em Saúde – RNDS;
>
> **XI -** Instruções Normativas nºs 02/2024 e 09/2024 da CGTICS, sobre uso e acesso aos dados dos sistemas da SESAB e sobre a Rede Estadual de Dados em Saúde – REDS, respectivamente.

**Art. 3º** Para os fins desta Instrução Normativa, consideram-se as seguintes definições, sem prejuízo daquelas previstas no art. 5º da LGPD:

> **I -** Dado pessoal: informação relacionada a pessoa natural identificada ou identificável.
>
> **II -** Dado pessoal sensível: dado pessoal sobre origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à saúde ou à vida sexual, dado genético ou biométrico, quando vinculado a uma pessoa natural. Por definição, os dados de saúde tratados pela SESAB são, em regra, dados pessoais sensíveis.
>
> **III -** Dado anonimizado: dado relativo a titular que não possa ser identificado, considerando a utilização de meios técnicos razoáveis e disponíveis na ocasião do tratamento.
>
> **IV -** Tratamento: toda operação realizada com dados pessoais, como a coleta, produção, recepção, classificação, utilização, acesso, reprodução, transmissão, distribuição, processamento, arquivamento, armazenamento, eliminação, avaliação, controle, modificação, comunicação, transferência, difusão ou extração.
>
> **V -** Controlador: pessoa natural ou jurídica, de direito público ou privado, a quem competem as decisões referentes ao tratamento de dados pessoais. No âmbito desta Instrução, a SESAB figura, como regra, na posição de controladora dos dados de saúde por ela produzidos ou recebidos no exercício de suas competências institucionais.
>
> **VI -** Operador: pessoa natural ou jurídica, de direito público ou privado, que realiza o tratamento de dados pessoais em nome do controlador. Concessionárias, organizações sociais, prestadoras de serviço de saúde contratualizadas, fornecedoras de sistemas e empresas terceirizadas que tratam dados em nome da SESAB figuram como operadoras.
>
> **VII -** Encarregado pelo Tratamento de Dados Pessoais (Data Protection Officer – DPO): pessoa indicada pelo controlador e pelo operador para atuar como canal de comunicação entre o controlador, os titulares dos dados e a Autoridade Nacional de Proteção de Dados (ANPD).
>
> **VIII -** Incidente de segurança: qualquer evento adverso, confirmado ou sob suspeita, que possa acarretar risco ou dano relevante aos titulares de dados pessoais, incluindo, sem limitação, acessos não autorizados, vazamentos, alterações indevidas, perda, destruição ou indisponibilidade.
>
> **IX -** Termo de Confidencialidade e Sigilo (TCS): instrumento formal pelo qual colaboradores, servidores, terceirizados, estagiários, residentes e quaisquer pessoas com acesso a dados sigilosos da SESAB se comprometem a observar as obrigações de confidencialidade.
>
> **X -** Relatório de Impacto à Proteção de Dados Pessoais (RIPD): documentação previsto no art. 38 da LGPD, contendo a descrição dos tipos de dados coletados, a metodologia utilizada para a coleta e para a garantia da segurança das informações e a análise do controlador quanto a medidas, salvaguardas e mecanismos de mitigação de risco adotados.
>
> **XI -** Rede Estadual de Dados em Saúde – REDS: plataforma de interoperabilidade e gestão de dados em saúde do Estado da Bahia, regulamentada pela IN nº 09/2024 da CGTICS.

**CAPÍTULO II – DOS PRINCÍPIOS DO TRATAMENTO DE DADOS DE SAÚDE**

**Art. 4º** O tratamento de dados pessoais e de dados pessoais sensíveis de saúde, no âmbito da SESAB e de sua rede contratualizada, observará obrigatoriamente os princípios estabelecidos no art. 6º da LGPD, em especial:

> **I -** Finalidade: realização do tratamento para propósitos legítimos, específicos, explícitos e informados ao titular, sem possibilidade de tratamento posterior de forma incompatível com essas finalidades;
>
> **II -** Adequação: compatibilidade do tratamento com as finalidades informadas ao titular, de acordo com o contexto do tratamento;
>
> **III -** Necessidade: limitação do tratamento ao mínimo necessário para a realização de suas finalidades, com abrangência dos dados pertinentes, proporcionais e não excessivos;
>
> **IV -** Livre acesso: garantia, aos titulares, de consulta facilitada e gratuita sobre a forma e a duração do tratamento, bem como sobre a integralidade de seus dados pessoais;
>
> **V -** Qualidade dos dados: garantia, aos titulares, da exatidão, clareza, relevância e atualização dos dados, de acordo com a necessidade e para o cumprimento da finalidade do tratamento;
>
> **VI -** Transparência: garantia, aos titulares, de informações claras, precisas e facilmente acessíveis sobre a realização do tratamento e os respectivos agentes de tratamento;
>
> **VII -** Segurança: utilização de medidas técnicas e administrativas aptas a proteger os dados pessoais de acessos não autorizados e de situações acidentais ou ilícitas de destruição, perda, alteração, comunicação ou difusão;
>
> **VIII -** Prevenção: adoção de medidas para prevenir a ocorrência de danos em virtude do tratamento de dados pessoais;
>
> **IX -** Não discriminação: impossibilidade de realização do tratamento para fins discriminatórios ilícitos ou abusivos;
>
> **X -** Responsabilização e prestação de contas: demonstração, pelo agente, da adoção de medidas eficazes e capazes de comprovar a observância e o cumprimento das normas de proteção de dados pessoais e, inclusive, da eficácia dessas medidas.

**Art. 5º** É expressamente vedada, no âmbito da SESAB, a realização de tratamento de dados de saúde com as seguintes finalidades:

> **I -** Obtenção de vantagem econômica em favor de terceiros, exceto quando expressamente autorizado em lei e mediante contraprestação institucional reconhecida pela SESAB;
>
> **II -** Discriminação ilícita ou abusiva de titulares com base em condição de saúde, origem racial ou étnica, orientação sexual, identidade de gênero, religião, opinião política ou qualquer outra condição protegida;
>
> **III -** Cessão ou compartilhamento com finalidade publicitária, comercial ou de marketing, ressalvadas as campanhas oficiais de saúde pública promovidas pelo SUS;
>
> **IV -** Decisões automatizadas que afetem direitos do titular sem possibilidade de revisão humana, nos termos do art. 20 da LGPD;
>
> **V -** Treinamento, validação ou refinamento de modelos de inteligência artificial fora dos parâmetros estabelecidos pela IN nº 14/2026 e sem autorização formal da CGTICS.

**CAPÍTULO III – DOS PAPÉIS E DAS RESPONSABILIDADES INSTITUCIONAIS**

**Art. 6º** A Secretaria da Saúde do Estado da Bahia – SESAB figura, em regra, como controladora dos dados pessoais e dos dados pessoais sensíveis de saúde produzidos, recebidos ou custodiados no exercício de suas competências legais, sendo responsável pelas decisões referentes às finalidades, aos meios e às condições do tratamento.

> **§ 1º** A condição de controladora compartilhada ou conjunta poderá ser reconhecida, em caráter excepcional, mediante instrumento jurídico formal celebrado entre a SESAB e outro ente público, nos termos do art. 26 da LGPD.
>
> **§ 2º** A SESAB designará, por ato próprio, o Encarregado pelo Tratamento de Dados Pessoais (DPO), cuja identidade e canais de contato serão publicizados no Portal de Gestão da Saúde – PGS e demais portais institucionais, em cumprimento ao art. 41 da LGPD.

**Art. 7º** As concessionárias, organizações sociais, fundações estatais, contratos de gestão, contratos de programa, fornecedoras de sistemas e demais entidades que realizem tratamento de dados pessoais por conta e em nome da SESAB figuram como operadoras, devendo:

> **I -** Tratar os dados exclusivamente conforme as finalidades e instruções fornecidas pela SESAB, vedado qualquer tratamento diverso;
>
> **II -** Adotar todas as medidas técnicas, administrativas e organizacionais de segurança previstas nesta Instrução Normativa e na IN nº 18/2026 desta CGTICS;
>
> **III -** Manter registros formais das operações de tratamento realizadas, disponibilizando-os à SESAB, à ANPD e aos órgãos de controle quando requeridos;
>
> **IV -** Submeter-se a auditorias periódicas conduzidas pela CGTICS, pela Auditoria-Geral do SUS-BA (AUDSUS-BA) ou pelos órgãos de controle interno e externo;
>
> **V -** Designar, formalmente, ponto focal interno em matéria de proteção de dados, articulado com o Encarregado da SESAB;
>
> **VI -** Comunicar, no prazo máximo de 24 (vinte e quatro) horas, qualquer incidente de segurança ao Encarregado da SESAB e à CGTICS, observados os arts. 28 a 31 desta Instrução Normativa;
>
> **VII -** Devolver ou eliminar, ao término da relação contratual, todos os dados pessoais sob sua guarda, comprovando o ato à SESAB mediante termo formal, ressalvadas as hipóteses legais de retenção.

**Art. 8º** Compete ao Encarregado pelo Tratamento de Dados Pessoais da SESAB:

> **I -** Aceitar reclamações e comunicações dos titulares, prestar esclarecimentos e adotar providências;
>
> **II -** Receber comunicações da Autoridade Nacional de Proteção de Dados e adotar providências;
>
> **III -** Orientar os colaboradores e a rede contratualizada sobre práticas a serem tomadas em relação à proteção de dados pessoais;
>
> **IV -** Manter, em conjunto com a CGTICS, o inventário de operações de tratamento e os Relatórios de Impacto à Proteção de Dados (RIPD), quando exigidos;
>
> **V -** Atuar como interlocutor da SESAB com o Comitê Gestor de Proteção de Dados, quando instituído, e com os comitês de governança de dados das demais Secretarias estaduais;
>
> **VI -** Executar demais atribuições determinadas pelo controlador ou previstas em regulamentos.

**Art. 9º** Os servidores, colaboradores, terceirizados, estagiários, residentes, profissionais da saúde, pesquisadores, fornecedores e quaisquer pessoas com acesso a dados pessoais sob a guarda da SESAB ou de sua rede contratualizada são obrigados a:

> **I -** Assinar o Termo de Confidencialidade e Sigilo – TCS, conforme modelo aprovado pela CGTICS, previamente à concessão de qualquer acesso;
>
> **II -** Tratar os dados pessoais com a estrita observância dos princípios desta Instrução Normativa e da LGPD;
>
> **III -** Não compartilhar credenciais de acesso, certificados digitais ou tokens com terceiros, ainda que colegas de equipe;
>
> **IV -** Comunicar imediatamente qualquer suspeita de incidente de segurança ao seu superior hierárquico e à CGTICS;
>
> **V -** Participar das ações de capacitação e conscientização periódicas em proteção de dados pessoais promovidas pela SESAB;
>
> **VI -** Observar o sigilo profissional aplicável à respectiva categoria, mesmo após o encerramento do vínculo funcional, contratual ou acadêmico, nos termos do art. 26 desta Instrução Normativa.

**CAPÍTULO IV – DAS BASES LEGAIS PARA O TRATAMENTO**

**Art. 10º** O tratamento de dados pessoais não sensíveis no âmbito da SESAB ampara-se, em regra, nas hipóteses do art. 7º da LGPD, em especial:

> **I -** Cumprimento de obrigação legal ou regulatória pelo controlador (art. 7º, II);
>
> **II -** Execução de políticas públicas previstas em leis e regulamentos ou respaldadas em contratos, convênios ou instrumentos congêneres (art. 7º, III), em integração com o art. 23 da LGPD;
>
> **III -** Realização de estudos por órgão de pesquisa, garantida, sempre que possível, a anonimização dos dados pessoais (art. 7º, IV);
>
> **IV -** Exercício regular de direitos em processo judicial, administrativo ou arbitral (art. 7º, VI);
>
> **V -** Proteção da vida ou da incolumidade física do titular ou de terceiros (art. 7º, VII);
>
> **VI -** Tutela da saúde, exclusivamente, em procedimento realizado por profissionais de saúde, serviços de saúde ou autoridade sanitária (art. 7º, VIII).

**Art. 11º** O tratamento de dados pessoais sensíveis de saúde ampara-se, em regra, nas hipóteses do art. 11 da LGPD, em especial:

> **I -** Cumprimento de obrigação legal ou regulatória pelo controlador (art. 11, II, "a");
>
> **II -** Tratamento compartilhado de dados necessários à execução, pela administração pública, de políticas públicas previstas em leis ou regulamentos (art. 11, II, "b");
>
> **III -** Realização de estudos por órgão de pesquisa, garantida, sempre que possível, a anonimização dos dados pessoais sensíveis (art. 11, II, "c");
>
> **IV -** Exercício regular de direitos, inclusive em contrato e em processo judicial, administrativo e arbitral (art. 11, II, "d");
>
> **V -** Proteção da vida ou da incolumidade física do titular ou de terceiro (art. 11, II, "e");
>
> **VI -** Tutela da saúde, exclusivamente, em procedimento realizado por profissionais de saúde, serviços de saúde ou autoridade sanitária (art. 11, II, "f").

**Art. 12º** A tutela da saúde é, em regra, a base legal preferencial para o tratamento de dados clínico-assistenciais realizado nos pontos da Rede de Atenção à Saúde, observados os arts. 13 e 14 da LGPD quanto à pesquisa em saúde pública e ao tratamento de dados de crianças e adolescentes.

**Art. 13º** É vedada a comunicação ou o uso compartilhado entre controladores de dados pessoais sensíveis de saúde com objetivo de obter vantagem econômica, ressalvadas as hipóteses excepcionais previstas no § 4º do art. 11 da LGPD, observada a manifestação prévia da Autoridade Nacional de Proteção de Dados quando exigida.

**CAPÍTULO V – DA CLASSIFICAÇÃO DA INFORMAÇÃO**

**Art. 14º** Toda informação tratada no âmbito da SESAB, inclusive a registrada em sistemas, documentos físicos, mensagens eletrônicas, mídias removíveis e relatórios, será classificada, quanto ao grau de sigilo, nas seguintes categorias:

> **I -** Pública: informação cuja divulgação irrestrita é desejável ou obrigatória, tais como estatísticas agregadas, atos administrativos publicados em diário oficial, painéis públicos de transparência e dados abertos.
>
> **II -** Interna: informação cuja divulgação é restrita ao público interno da SESAB e de sua rede contratualizada, sem caráter sigiloso, mas cuja exposição pública poderia gerar prejuízo reputacional ou operacional, como minutas, comunicações internas e documentos preparatórios.
>
> **III -** Restrita: informação que somente pode ser acessada por servidores e colaboradores cujo exercício funcional a justifique, segundo o princípio do menor privilégio, como informações cadastrais não sensíveis, dados gerenciais e operacionais.
>
> **IV -** Confidencial ou Sigilosa: informação cuja divulgação não autorizada possa causar dano à intimidade, à honra ou à imagem de pessoas, ou comprometer a segurança institucional, incluindo os dados pessoais sensíveis de saúde, prontuários, exames, prescrições, laudos, dados financeiros sigilosos, credenciais e chaves criptográficas.

**Art. 15º** Os dados pessoais sensíveis de saúde são, por natureza, classificados como confidenciais e sigilosos e demandam controles reforçados de acesso, armazenamento, transmissão e descarte, conforme detalhado no Capítulo VIII desta Instrução Normativa.

**Art. 16º** A reclassificação da informação, para grau maior ou menor de sigilo, deverá ser formalizada por meio de processo administrativo, mediante motivação técnica e jurídica, e validada pelo Encarregado da SESAB em articulação com a Coordenação-Geral da CGTICS.

**CAPÍTULO VI – DOS DIREITOS DOS TITULARES**

**Art. 17º** É assegurado aos titulares de dados pessoais o exercício dos direitos previstos no art. 18 da LGPD, em especial:

> **I -** Confirmação da existência de tratamento;
>
> **II -** Acesso aos dados;
>
> **III -** Correção de dados incompletos, inexatos ou desatualizados;
>
> **IV -** Anonimização, bloqueio ou eliminação de dados desnecessários, excessivos ou tratados em desconformidade com a LGPD;
>
> **V -** Portabilidade dos dados a outro fornecedor de serviço ou produto, mediante requisição expressa e observados os segredos comercial e industrial, conforme regulamentação da ANPD;
>
> **VI -** Eliminação dos dados tratados com o consentimento do titular, ressalvadas as hipóteses de guarda obrigatória previstas no art. 16 da LGPD;
>
> **VII -** Informação das entidades públicas e privadas com as quais o controlador realizou uso compartilhado de dados;
>
> **VIII -** Informação sobre a possibilidade de não fornecer consentimento e sobre as consequências da negativa;
>
> **IX -** Revogação do consentimento, nos termos do § 5º do art. 8º da LGPD.

**Art. 18º** A SESAB disponibilizará canal específico, acessível pelo Portal de Gestão da Saúde – PGS e pelos demais portais institucionais, para o exercício dos direitos dos titulares, observando o prazo legal de resposta e os procedimentos definidos pela ANPD e pela Política Estadual de Proteção de Dados Pessoais.

> **Parágrafo único.** O atendimento aos direitos dos titulares é gratuito, será conduzido pelo Encarregado da SESAB e seguirá, prioritariamente, meios eletrônicos, ressalvadas as solicitações que exijam comprovação documental presencial.

**CAPÍTULO VII – DO SIGILO PROFISSIONAL E DO PRONTUÁRIO DO PACIENTE**

**Art. 19º** O sigilo profissional aplicável às categorias da saúde, em especial ao exercício da medicina, enfermagem, odontologia, psicologia, farmácia, fisioterapia, terapia ocupacional, fonoaudiologia, nutrição, serviço social e demais profissões regulamentadas, é dever ético e legal de observância obrigatória e independe das obrigações previstas na LGPD, somando-se a elas.

**Art. 20º** O prontuário do paciente, físico ou eletrônico, é documento sigiloso de propriedade do paciente, sob guarda da unidade de saúde, e seu manuseio observará:

> **I -** O acesso restrito aos profissionais da equipe assistencial diretamente envolvidos no cuidado do paciente, segundo o princípio do menor privilégio;
>
> **II -** O registro de logs de auditoria inalteráveis para toda operação de leitura, escrita, alteração, impressão ou exportação, nos termos da IN nº 02/2024 e da IN nº 09/2024;
>
> **III -** A guarda mínima de 20 (vinte) anos, contados do último registro, em meio eletrônico, conforme a Resolução CFM nº 1.821/2007 e seus atos sucessores, ressalvada a guarda permanente quando aplicável;
>
> **IV -** A vedação à reprodução, fotografia, captura de tela ou qualquer forma de extração não autorizada de informações do prontuário por terceiros;
>
> **V -** A obrigatoriedade da assinatura eletrônica avançada ou qualificada, com certificado digital ICP-Brasil, para os documentos clínicos exigidos pela Resolução CFM nº 1.821/2007 e pelos atos normativos correlatos.

**Art. 21º** O paciente, ou seu representante legal devidamente comprovado, tem direito à cópia integral do seu prontuário, mediante requerimento formal à unidade de saúde, sendo vedada a cobrança pelo serviço quando se tratar de unidade pública ou contratualizada com o SUS.

> **§ 1º** A entrega da cópia será feita preferencialmente em meio eletrônico, em formato interoperável, observados os padrões da REDS, e com comprovação inequívoca da identidade do requerente.
>
> **§ 2º** O acesso de terceiros ao prontuário somente será autorizado mediante: autorização expressa e específica do paciente; requisição judicial ou de autoridade competente; ou nas demais hipóteses legais que afastem o sigilo profissional.

**Art. 22º** O acesso ao prontuário para fins de auditoria, perícia, regulação assistencial ou avaliação técnica institucional observará o princípio da necessidade, com identificação inequívoca do auditor, registro em log, motivação documentada e comunicação ao Encarregado quando envolver pessoa pública ou caso de repercussão.

**CAPÍTULO VIII – DAS MEDIDAS DE SEGURANÇA DA INFORMAÇÃO**

**Art. 23º** A SESAB e sua rede contratualizada adotarão controles administrativos mínimos, incluindo:

> **I -** Política de segurança da informação documentada, formalmente aprovada e periodicamente revisada;
>
> **II -** Programa contínuo de capacitação e conscientização em proteção de dados pessoais e segurança da informação, com participação obrigatória de colaboradores;
>
> **III -** Termo de Confidencialidade e Sigilo (TCS) firmado por todo colaborador, terceirizado, estagiário, residente ou pesquisador, previamente à concessão de acesso a sistemas e dados;
>
> **IV -** Procedimentos formais para admissão, movimentação e desligamento de colaboradores, articulados com a IN nº 13/2026 desta CGTICS, com revogação imediata de acessos quando do encerramento do vínculo;
>
> **V -** Gestão de fornecedores, incluindo cláusulas contratuais específicas de proteção de dados, auditorias periódicas e exigência de planos de continuidade de negócio.

**Art. 24º** Os controles técnicos mínimos a serem implementados, sem prejuízo de outros definidos pela CGTICS e pela IN nº 18/2026, são:

> **I -** Autenticação individual e nominal, vedados usuários genéricos ou compartilhados, ressalvadas situações excepcionais formalmente autorizadas;
>
> **II -** Autenticação multifator (MFA) obrigatória para acessos remotos, acessos privilegiados (contas administrativas) e acesso a sistemas que tratem dados pessoais sensíveis;
>
> **III -** Controle de acesso baseado em papéis (Role-Based Access Control – RBAC), com revisão semestral dos perfis e privilégios atribuídos;
>
> **IV -** Criptografia em trânsito (TLS 1.2 ou superior) para todas as comunicações de dados pessoais e sensíveis entre sistemas;
>
> **V -** Criptografia em repouso para bases de dados, backups e mídias removíveis que contenham dados pessoais sensíveis;
>
> **VI -** Segregação lógica das redes que tratam dados clínicos das redes administrativas, de visitantes e de dispositivos IoT médicos;
>
> **VII -** Filtragem de e-mail corporativo com mecanismos anti-phishing, anti-malware e classificação de mensagens;
>
> **VIII -** Solução de proteção de endpoint (antivírus ou EDR) corporativa, com gestão centralizada e atualização contínua de assinaturas;
>
> **IX -** Geração e retenção de logs de auditoria por, no mínimo, 12 (doze) meses online e 5 (cinco) anos em armazenamento frio, ressalvados prazos legais superiores;
>
> **X -** Backup conforme regra 3-2-1 (três cópias, em duas mídias distintas, com uma fora do sítio primário) e testes anuais de restauração;
>
> **XI -** Gestão contínua de vulnerabilidades, com varreduras automatizadas periódicas e aplicação tempestiva de correções de segurança.

**Art. 25º** Os controles físicos mínimos incluem a restrição do acesso físico aos data centers, salas técnicas e salas de prontuário; o controle por biometria, cartão ou senha; a instalação de CFTV nos ambientes críticos; e o controle de mídias removíveis, observada a IN nº 04/2024.

**Art. 26º** Os algoritmos criptográficos e os parâmetros utilizados pela SESAB e por sua rede contratualizada deverão observar, no mínimo, as recomendações vigentes do Centro de Estudos, Resposta e Tratamento de Incidentes de Segurança no Brasil (CERT.br) e do National Institute of Standards and Technology (NIST), sendo proibida a utilização de algoritmos reconhecidamente obsoletos ou comprometidos.

**Art. 27º** Os logs de auditoria devem registrar, no mínimo: identificação do usuário; data e hora do evento; ação realizada; sistema e recurso acessado; endereço de origem; e resultado da operação. É vedada a alteração, supressão ou desabilitação dos mecanismos de log fora dos procedimentos formais autorizados.

**CAPÍTULO IX – DA GESTÃO DE INCIDENTES DE SEGURANÇA**

**Art. 28º** Considera-se incidente de segurança qualquer evento, confirmado ou sob suspeita, que comprometa a confidencialidade, a integridade, a disponibilidade ou a autenticidade dos dados pessoais tratados pela SESAB ou por sua rede contratualizada, incluindo, sem limitação:

> **I -** Acesso não autorizado a sistemas, bases de dados ou prontuários;
>
> **II -** Vazamento, perda, furto, roubo ou exfiltração de dados;
>
> **III -** Alteração indevida, destruição ou indisponibilidade de dados;
>
> **IV -** Comprometimento de credenciais, chaves criptográficas ou certificados digitais;
>
> **V -** Ataques cibernéticos, incluindo ransomware, phishing, negação de serviço, exploração de vulnerabilidades, fraudes e engenharia social;
>
> **VI -** Falhas humanas ou de processo que resultem em exposição indevida de dados.

**Art. 29º** Qualquer colaborador, servidor, terceirizado ou parceiro que tomar conhecimento de um incidente de segurança, ou de sua suspeita, deverá comunicá-lo imediatamente ao seu superior hierárquico e à CGTICS, por meio do GLPI ou do canal específico do Encarregado, no prazo máximo de 4 (quatro) horas a contar do conhecimento do fato.

**Art. 30º** Confirmada a ocorrência de incidente que possa acarretar risco ou dano relevante aos titulares, a SESAB, por meio do Encarregado, comunicará o fato à Autoridade Nacional de Proteção de Dados (ANPD), no prazo razoável definido pela Autoridade, observado o disposto no art. 48 da LGPD e na regulamentação superveniente.

> **Parágrafo único.** A comunicação à ANPD conterá, no mínimo: a descrição da natureza dos dados afetados; informações sobre os titulares envolvidos; a indicação das medidas técnicas e de segurança utilizadas; os riscos relacionados ao incidente; os motivos da demora, se for o caso; e as medidas que foram ou serão adotadas para reverter ou mitigar os efeitos do prejuízo.

**Art. 31º** Quando o incidente puder acarretar risco ou dano relevante aos titulares, estes serão comunicados, observadas as orientações da ANPD, preferencialmente por meio eletrônico, com linguagem clara e indicação das providências adotadas e dos canais de atendimento.

**Art. 32º** A SESAB manterá Plano de Resposta a Incidentes (PRI) documentado, aprovado pela Coordenação-Geral da CGTICS, contemplando os processos de detecção, contenção, erradicação, recuperação, comunicação e lições aprendidas, com testes anuais de simulação e revisões periódicas.

**CAPÍTULO X – DO COMPARTILHAMENTO E DA TRANSFERÊNCIA DE DADOS**

**Art. 33º** O compartilhamento de dados entre a SESAB e outros entes públicos será realizado em conformidade com o art. 23 da LGPD, mediante instrumento jurídico formal que estabeleça a finalidade pública, os tipos de dados, as obrigações das partes, as medidas de segurança e a possibilidade de auditoria.

**Art. 34º** O compartilhamento de dados com prestadores privados, organizações sociais, concessionárias, contratadas, fundações e demais operadoras observará, cumulativamente:

> **I -** A existência de contrato, convênio ou instrumento congênere com cláusulas específicas de proteção de dados pessoais, incluindo as obrigações descritas no art. 7º desta Instrução Normativa;
>
> **II -** A demonstração da finalidade legítima, da adequação e da necessidade do compartilhamento;
>
> **III -** A adoção de medidas técnicas de proteção, incluindo, conforme o caso, anonimização, pseudonimização e segregação de bases;
>
> **IV -** A inclusão da operação no inventário de tratamento mantido pela CGTICS;
>
> **V -** O cumprimento das obrigações de interoperabilidade previstas na IN nº 09/2024 e na IN nº 18/2026 desta CGTICS.

**Art. 35º** A transferência internacional de dados pessoais de saúde será admitida apenas nas hipóteses do art. 33 da LGPD, com avaliação prévia pelo Encarregado e parecer jurídico, sendo vedada a transferência sem instrumento contratual ou base legal reconhecida pela ANPD.

**Art. 36º** A interoperabilidade dos sistemas e o intercâmbio de dados pela Rede Estadual de Dados em Saúde – REDS e pela Rede Nacional de Dados em Saúde – RNDS observará o padrão HL7 FHIR, os Conjuntos Mínimos de Dados (CMD) definidos pelo Ministério da Saúde e os requisitos de segurança definidos pela CGTICS, em harmonia com a IN nº 09/2024.

**CAPÍTULO XI – DO TERMO DE CONFIDENCIALIDADE E SIGILO**

**Art. 37º** É obrigatória a celebração do Termo de Confidencialidade e Sigilo (TCS), por todos os colaboradores, servidores, terceirizados, estagiários, residentes, pesquisadores e quaisquer pessoas com acesso a dados pessoais sob a guarda da SESAB ou de sua rede contratualizada, previamente à concessão de qualquer credencial de acesso.

**Art. 38º** O Termo de Confidencialidade e Sigilo conterá, no mínimo:

> **I -** A qualificação completa do signatário, incluindo CPF, matrícula e vínculo institucional;
>
> **II -** A descrição das obrigações de confidencialidade, sigilo profissional e proteção de dados pessoais;
>
> **III -** A vedação ao compartilhamento de credenciais e à reprodução não autorizada de informações;
>
> **IV -** As consequências administrativas, civis, éticas e penais do descumprimento;
>
> **V -** A vigência das obrigações de sigilo, inclusive após o encerramento do vínculo;
>
> **VI -** O reconhecimento das obrigações decorrentes da LGPD e das normas internas da SESAB.

**Art. 39º** O TCS terá vigência indeterminada e suas obrigações de sigilo persistirão após o encerramento do vínculo funcional, contratual, acadêmico ou de cooperação, observados os prazos prescricionais aplicáveis.

**CAPÍTULO XII – DA RETENÇÃO E DO DESCARTE SEGURO**

**Art. 40º** Os prazos mínimos de retenção observarão a legislação aplicável, em especial:

> **I -** 20 (vinte) anos para o prontuário do paciente, contados do último registro, conforme Resolução CFM nº 1.821/2007 e atos sucessores;
>
> **II -** 5 (cinco) anos para documentos fiscais e contábeis, salvo prazo superior previsto em lei específica;
>
> **III -** 5 (cinco) anos para logs de auditoria de sistemas críticos, ressalvado prazo superior em investigações em curso;
>
> **IV -** Prazos específicos previstos na Tabela de Temporalidade Documental da SESAB e em normativos do Conselho Nacional de Arquivos (CONARQ).

**Art. 41º** O descarte de dados pessoais e de mídias contendo dados pessoais será realizado de forma segura, mediante:

> **I -** Eliminação lógica com sobrescrita criptográfica para bases e arquivos digitais;
>
> **II -** Destruição física certificada para mídias removíveis, discos rígidos e SSDs descomissionados, com emissão de certificado de destruição;
>
> **III -** Fragmentação ou incineração para documentos em papel, observada a Tabela de Temporalidade Documental;
>
> **IV -** Registro formal do ato de eliminação, com identificação do responsável, data, método utilizado e descrição do conteúdo.

**CAPÍTULO XIII – DAS SANÇÕES E DA RESPONSABILIZAÇÃO**

**Art. 42º** O descumprimento das obrigações estabelecidas nesta Instrução Normativa, sem prejuízo de outras sanções legais, sujeitará o infrator às seguintes medidas, isolada ou cumulativamente:

> **I -** Apuração da responsabilidade funcional, mediante processo administrativo disciplinar regular, quando se tratar de servidor público;
>
> **II -** Apuração da responsabilidade contratual, com aplicação das sanções previstas em contrato e na legislação de licitações e contratos administrativos, quando se tratar de contratada, operadora ou fornecedora;
>
> **III -** Comunicação aos respectivos conselhos profissionais, para apuração ético-disciplinar, quando envolver profissional de saúde regulamentado;
>
> **IV -** Comunicação à Autoridade Nacional de Proteção de Dados (ANPD) e adoção das sanções previstas no art. 52 da LGPD, quando aplicáveis;
>
> **V -** Comunicação ao Ministério Público e demais órgãos competentes, quando houver indícios de ilícito civil, penal ou de improbidade administrativa;
>
> **VI -** Revogação imediata de credenciais de acesso e de autorizações de tratamento, quando necessário à proteção dos titulares.

**CAPÍTULO XIV – DAS DISPOSIÇÕES FINAIS**

**Art. 43º** A CGTICS manterá inventário centralizado e atualizado das operações de tratamento de dados pessoais realizadas pela SESAB e por sua rede contratualizada, em conjunto com o Encarregado, observados os arts. 37 e 38 da LGPD.

**Art. 44º** Os Relatórios de Impacto à Proteção de Dados Pessoais (RIPD) serão elaborados, pelo Encarregado em conjunto com a CGTICS, para os tratamentos de alto risco, em especial os que envolvam dados pessoais sensíveis em larga escala, decisões automatizadas e novas tecnologias.

**Art. 45º** A CGTICS promoverá, em articulação com a Diretoria de Gestão da Informação em Saúde – DGIS e com as áreas de Recursos Humanos, ações periódicas de capacitação, conscientização e treinamento em proteção de dados pessoais e segurança da informação, no mínimo anualmente.

**Art. 46º** A presente Instrução Normativa será revisada periodicamente, no mínimo a cada 24 (vinte e quatro) meses, a fim de incorporar a evolução legislativa, regulatória, tecnológica e institucional, em especial as deliberações supervenientes da ANPD.

**Art. 47º** Os casos omissos e as exceções não previstas nesta Instrução Normativa serão submetidos à análise e deliberação da Coordenação-Geral da CGTICS, ouvidos o Encarregado da SESAB e, quando necessário, a Assessoria Jurídica.

**Art. 48º** Esta Instrução Normativa entra em vigor na data de sua publicação, revogando-se as disposições em contrário.
