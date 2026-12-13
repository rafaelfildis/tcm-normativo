<!-- Fonte: 09-in-18-2026-padroes-tic-rede-indireta-sesab.docx (convertido automaticamente; consulte o original para formatação, timbre e tabelas) -->

**GOVERNO DO ESTADO DA BAHIA**

**SECRETARIA DA SAÚDE (SESAB)**

**INSTRUÇÃO NORMATIVA Nº 18/2026**

> *Institui as configurações tecnológicas, os padrões computacionais e os requisitos mínimos de tecnologia da informação e comunicação (TIC) a serem observados pelas unidades de saúde da Rede Indireta da SESAB – incluindo organizações sociais (OS), organizações da sociedade civil de interesse público (OSCIP), fundações estatais, concessionárias, contratos de gestão e contratos de programa – para assegurar o pleno funcionamento, a paridade tecnológica com a Rede Direta, a interoperabilidade com os sistemas estruturantes da SESAB (AGHUse, REDS/Minha Saúde, Sistema de Telessaúde – STT e demais), a segurança cibernética, a alta disponibilidade e o cumprimento das obrigações de proteção de dados pessoais, vedado qualquer retrocesso tecnológico.*

**A Coordenação de Gestão de Sistemas de Tecnologias de Informação e Comunicação na Saúde – CGTICS RESOLVE estabelecer as configurações tecnológicas e os padrões computacionais mínimos para as unidades de saúde da Rede Indireta da Secretaria da Saúde do Estado da Bahia – SESAB, nos termos a seguir.**

**CAPÍTULO I – DAS DISPOSIÇÕES PRELIMINARES**

**Art. 1º** Esta Instrução Normativa estabelece as configurações tecnológicas, os padrões computacionais e os requisitos mínimos de TIC a serem implementados, mantidos e evoluídos pelas unidades de saúde da Rede Indireta da SESAB, observados os princípios da interoperabilidade obrigatória, da paridade tecnológica com a Rede Direta, da segurança da informação, da continuidade dos serviços e da vedação ao retrocesso tecnológico.

**Art. 2º** Para os fins desta Instrução Normativa, considera-se Rede Indireta o conjunto de unidades de saúde de responsabilidade do Estado da Bahia, mas administradas parcial ou plenamente por terceiros mediante:

> **I -** Contrato de gestão firmado com Organização Social (OS) qualificada;
>
> **II -** Termo de parceria firmado com Organização da Sociedade Civil de Interesse Público (OSCIP);
>
> **III -** Contrato de programa firmado com fundação estatal de direito privado ou público;
>
> **IV -** Contrato de concessão administrativa, parceria público-privada (PPP) ou concessão patrocinada que envolva a prestação de serviços de saúde;
>
> **V -** Convênios ou instrumentos congêneres que impliquem a operação de unidades de saúde da rede estadual por entidades de direito privado ou de direito público externos à administração direta da SESAB;
>
> **VI -** Demais hipóteses em que a operação assistencial e administrativa seja desempenhada por terceiros sob supervisão da SESAB.

**Art. 3º** Para os fins desta Instrução Normativa, consideram-se as seguintes definições, sem prejuízo daquelas previstas nas demais normativas da CGTICS:

> **I -** Prontuário Eletrônico do Paciente (PEP): sistema de informação destinado ao registro longitudinal, individualizado, sigiloso e auditável da assistência prestada ao paciente, com suporte a prescrição eletrônica, evolução clínica, exames, laudos, sumário de alta e demais documentos clínicos, observados os requisitos do CFM e da SBIS.
>
> **II -** Sistema homologado pela CGTICS: sistema de informação avaliado tecnicamente pela CGTICS quanto à conformidade com os padrões de interoperabilidade, segurança, terminologia e suporte à legislação aplicável, mediante emissão de parecer técnico favorável.
>
> **III -** Interoperabilidade: capacidade de sistemas distintos trocarem informações e utilizarem as informações trocadas, observados os padrões HL7 FHIR, terminologias clínicas oficiais e políticas definidas pela SESAB e pelo Ministério da Saúde.
>
> **IV -** REDS – Rede Estadual de Dados em Saúde: plataforma de interoperabilidade e gestão de dados em saúde do Estado da Bahia, instituída pela IN nº 09/2024 da CGTICS, em suas modalidades REDS Profissional, REDS Cidadão (Minha Saúde) e REDS Unidade.
>
> **V -** Sistema de Telessaúde – STT: plataforma de telessaúde adotada pela SESAB para teleconsulta, telediagnóstico, telemonitoramento, teleinterconsulta e segunda opinião formativa, integrada à REDS.
>
> **VI -** ICP-Brasil: Infraestrutura de Chaves Públicas Brasileira, instituída pela Medida Provisória nº 2.200-2/2001, para garantir a autenticidade, integridade e validade jurídica de documentos eletrônicos e assinaturas digitais.
>
> **VII -** Certificado de Conformidade Tecnológica (CCT): documento emitido pela CGTICS que atesta a observância, por uma unidade da Rede Indireta, dos padrões mínimos estabelecidos nesta Instrução Normativa, condição para a operação plena e para a renovação de instrumentos contratuais.

**CAPÍTULO II – DOS PRINCÍPIOS NORTEADORES**

**Art. 4º** A operação tecnológica das unidades da Rede Indireta observará, obrigatoriamente, os seguintes princípios:

> **I -** Paridade tecnológica com a Rede Direta: as unidades da Rede Indireta não poderão operar em padrão tecnológico inferior ao adotado na Rede Direta, sendo vedada a manutenção de prontuários físicos como registro primário, a impressão sistemática de documentos clínicos como prática de rotina e a utilização de processos manuais para atividades que disponham de solução digital homologada;
>
> **II -** Interoperabilidade obrigatória: todos os sistemas adotados deverão integrar-se aos sistemas estruturantes da SESAB, em especial à REDS, ao AGHUse, ao STT, ao Cadweb SUS e aos sistemas administrativos definidos pela CGTICS, observados os padrões HL7 FHIR e as terminologias clínicas oficiais;
>
> **III -** Não retrocesso tecnológico: a substituição, a renovação ou a aditivação de contratos não poderá implicar redução de capacidade, funcionalidade, segurança ou padrões previamente alcançados pela unidade;
>
> **IV -** Centralidade do cidadão: a tecnologia adotada deverá assegurar ao cidadão o acesso ao seu histórico clínico longitudinal por meio da REDS Cidadão (Minha Saúde), a marcação de consultas, a consulta de resultados de exames e o exercício de seus direitos como titular de dados;
>
> **V -** Segurança por concepção e por padrão: os controles de segurança da informação e proteção de dados pessoais devem ser projetados desde a concepção dos sistemas e mantidos por padrão em todas as configurações;
>
> **VI -** Continuidade dos serviços: a infraestrutura de TIC deverá garantir alta disponibilidade, com mecanismos de redundância, contingência e plano de continuidade do negócio compatíveis com a criticidade dos serviços de saúde;
>
> **VII -** Gestão baseada em evidências: a adoção de qualquer solução tecnológica deverá ser precedida e acompanhada de indicadores de desempenho mensuráveis, integrados ao Centro de Inteligência em Saúde da Bahia – CIS-BA;
>
> **VIII -** Aderência à legislação de proteção de dados: o tratamento de dados pessoais e sensíveis observará a IN nº 17/2026 desta CGTICS, a LGPD e os atos da Autoridade Nacional de Proteção de Dados.

**CAPÍTULO III – DO PRONTUÁRIO ELETRÔNICO DO PACIENTE**

**Art. 5º** É obrigatória a utilização de Prontuário Eletrônico do Paciente (PEP) em todas as unidades da Rede Indireta, sendo vedada a operação assistencial baseada exclusivamente em prontuário físico ou em sistemas que não atendam aos requisitos mínimos estabelecidos nesta Instrução Normativa.

**Art. 6º** O Sistema AGHUse, instituído pela IN nº 06/2024 da CGTICS, é o padrão tecnológico preferencial para o PEP nas unidades da Rede Indireta, sendo recomendada sua adoção em todas as novas implantações e substituições de sistemas, mediante apoio técnico da Coordenação de Sistemas – CGTICS/COSIS.

**Art. 7º** Excepcionalmente, será admitida a utilização de sistemas de PEP diversos do AGHUse, desde que cumulativamente:

> **I -** Sejam homologados pela CGTICS mediante parecer técnico formal, observados os requisitos desta Instrução Normativa;
>
> **II -** Possuam certificação SBIS-CFM no padrão Nível de Garantia de Segurança 2 (NGS2) ou superior, ou apresentem cronograma vinculante de obtenção da certificação em prazo definido pela CGTICS;
>
> **III -** Implementem integração nativa com a REDS, em ambos os sentidos (envio e recebimento), nos padrões HL7 FHIR R4 e nos Conjuntos Mínimos de Dados (CMD) definidos pela CGTICS e pela RNDS;
>
> **IV -** Suportem assinatura eletrônica avançada e qualificada com certificado digital ICP-Brasil;
>
> **V -** Mantenham logs de auditoria inalteráveis, com identificação inequívoca do usuário, data e hora, ação realizada e recurso acessado, retidos por, no mínimo, 5 (cinco) anos;
>
> **VI -** Implementem controle de acesso baseado em papéis (RBAC), autenticação multifator para acessos administrativos e revisões periódicas de permissões;
>
> **VII -** Não imponham barreiras técnicas, contratuais ou comerciais à exportação integral dos dados em formato interoperável, ao término da relação contratual, sob pena de retenção indevida de dados públicos.

**Art. 8º** É vedada a manutenção de prontuário físico como registro primário, bem como a impressão sistemática de documentos clínicos quando houver alternativa eletrônica com assinatura digital ICP-Brasil, ressalvadas as hipóteses de:

> **I -** Contingência por indisponibilidade temporária do PEP, observado plano de contingência aprovado pela CGTICS;
>
> **II -** Requisição expressa do paciente ou de seu representante legal;
>
> **III -** Cumprimento de determinação judicial ou de autoridade competente;
>
> **IV -** Casos pontuais previstos em norma sanitária específica.
>
> **Parágrafo único.** Documentos eventualmente produzidos em meio físico em razão das hipóteses acima deverão ser digitalizados, indexados e incorporados ao PEP no menor prazo possível, com posterior eliminação segura do original em papel, ressalvadas as hipóteses de guarda física obrigatória.

**CAPÍTULO IV – DA INTEROPERABILIDADE COM OS SISTEMAS DA SESAB**

**Art. 9º** A integração com a Rede Estadual de Dados em Saúde – REDS é requisito obrigatório e indispensável para a operação das unidades da Rede Indireta, abrangendo:

> **I -** REDS Profissional, para acompanhamento da trajetória integral do paciente pelos profissionais de saúde, da atenção básica à atenção especializada;
>
> **II -** REDS Cidadão (Minha Saúde), permitindo ao cidadão consultar agendamentos, marcar consultas, acessar resultados de exames, consultar prescrições, verificar vacinas aplicadas e visualizar seu histórico de atendimento;
>
> **III -** REDS Unidade, para acompanhamento dos pacientes da unidade e da rede de atenção, com inclusão de dados complementares essenciais à assistência.

**Art. 10º** Os padrões técnicos de interoperabilidade obrigatórios são:

> **I -** HL7 FHIR R4 ou versão superior estabelecida pela CGTICS, em harmonia com a Rede Nacional de Dados em Saúde – RNDS;
>
> **II -** Terminologias clínicas oficiais: CID-10/CID-11, SNOMED CT (na medida da disponibilidade), TUSS, SIGTAP, CIAP-2 para atenção básica e LOINC para resultados laboratoriais;
>
> **III -** Identificação inequívoca do paciente por meio do Cartão Nacional de Saúde (CNS), integrado ao Cadweb SUS;
>
> **IV -** Conjuntos Mínimos de Dados (CMD) definidos pelo Ministério da Saúde e complementados pela CGTICS para o contexto baiano;
>
> **V -** Webservices REST autenticados, com utilização de OAuth 2.0 ou padrão equivalente aprovado pela CGTICS.

**Art. 11º** É obrigatória a integração com o Sistema de Telessaúde – STT da SESAB para as unidades que prestem teleconsulta, telediagnóstico, telemonitoramento, teleinterconsulta ou segunda opinião formativa, observados:

> **I -** Os requisitos técnicos de captura e armazenamento de áudio, vídeo e laudos, com vinculação ao PEP do paciente;
>
> **II -** As normas do CFM e dos conselhos profissionais aplicáveis à telessaúde;
>
> **III -** Os critérios de qualidade e segurança definidos pela CGTICS, incluindo banda mínima dedicada para a teleconsulta, com qualidade de serviço (QoS) priorizada;
>
> **IV -** A integração com a REDS para o registro longitudinal das interações de telessaúde.

**Art. 12º** As unidades da Rede Indireta deverão integrar-se aos demais sistemas estruturantes da SESAB pertinentes às suas atividades, conforme definição da CGTICS, em especial:

> **I -** SIMPAS – Sistema Integrado de Material, Patrimônio e Serviços, para gestão de aquisições, catalogação, distribuição e controle de materiais e bens patrimoniais;
>
> **II -** SUREM – Sistema de Urgência e Emergência, quando se tratar de unidade que opere com regulação estadual;
>
> **III -** Sistemas de regulação ambulatorial e hospitalar definidos pela SESAB;
>
> **IV -** e-SUS APS, para unidades que prestem atenção primária;
>
> **V -** SI-PNI – Sistema de Informação do Programa Nacional de Imunizações;
>
> **VI -** LACEN e HEMOBA, para integração laboratorial e hemoterápica;
>
> **VII -** Sistema de Gestão de Contratos da SESAB, nos termos da IN nº 02/2024;
>
> **VIII -** Sistemas administrativos correlatos definidos por ato superveniente da CGTICS.

**CAPÍTULO V – DA CERTIFICAÇÃO DIGITAL**

**Art. 13º** É obrigatório o uso de certificação digital ICP-Brasil em todos os documentos eletrônicos produzidos no âmbito assistencial, administrativo e gerencial das unidades da Rede Indireta sempre que a natureza do negócio exigir validação de documento oficial, observada a IN nº 02/2024 desta CGTICS.

**Art. 14º** Os padrões mínimos exigidos para certificados digitais são:

> **I -** Certificados pessoais e-CPF tipo A3, armazenados em token criptográfico, cartão inteligente ou cofre de chaves homologado, para profissionais de saúde e gestores responsáveis por assinatura de documentos clínicos e oficiais;
>
> **II -** Certificado e-CNPJ tipo A3 ou A1 para a unidade, conforme suas necessidades de assinatura institucional, atribuídos a representante legalmente designado;
>
> **III -** Servidores de carimbo do tempo (timestamp) homologados pelo ITI-Brasil para documentos com exigência de marcação temporal qualificada;
>
> **IV -** Compatibilidade com os protocolos PAdES, CAdES e XAdES, conforme o tipo de documento.

**Art. 15º** A assinatura eletrônica avançada ou qualificada é obrigatória nas seguintes situações, sem prejuízo de outras estabelecidas pela legislação aplicável:

> **I -** Prescrição médica e odontológica (Lei nº 14.063/2020 e Resolução CFM correlata);
>
> **II -** Atestados médicos, laudos e relatórios clínicos;
>
> **III -** Solicitação e laudo de exames complementares;
>
> **IV -** Sumário de alta hospitalar;
>
> **V -** Termos de consentimento livre e esclarecido, quando produzidos em meio eletrônico;
>
> **VI -** Documentos administrativos com efeitos jurídicos perante terceiros;
>
> **VII -** Atas, pareceres e demais documentos que exijam autenticidade e integridade comprovadas.

**Art. 16º** Os documentos eletrônicos assinados nos termos desta Instrução Normativa possuem a mesma validade jurídica dos documentos em papel com firma reconhecida, observados os termos da Medida Provisória nº 2.200-2/2001 e da Lei nº 14.063/2020, sendo vedada, em regra, a exigência de reapresentação em meio físico.

**CAPÍTULO VI – DA CONECTIVIDADE E DA ALTA DISPONIBILIDADE**

**Art. 17º** As unidades da Rede Indireta deverão dispor de conectividade à internet com alta disponibilidade, mediante redundância de enlaces de dados, observando, no mínimo:

> **I -** Contratação de, no mínimo, 2 (duas) operadoras distintas, com tecnologias de última milha preferencialmente diversas (fibra óptica como principal e rádio ou fibra de operadora alternativa como contingência);
>
> **II -** Failover automático entre os enlaces, com tempo de convergência inferior a 60 (sessenta) segundos, gerenciado por roteador de borda corporativo (SD-WAN ou equivalente);
>
> **III -** Endereçamento IP público e suporte a IPv4 e IPv6;
>
> **IV -** Monitoramento contínuo da disponibilidade dos enlaces, com alertas automáticos à equipe de TI local e à CGTICS para incidentes que excedam os limites operacionais.

**Art. 18º** A banda mínima contratada por unidade observará a tipologia e o porte da unidade, conforme tabela referencial constante do Anexo I desta Instrução Normativa, sendo admissível ajuste fundamentado na demanda observada e em projeção homologada pela CGTICS.

**Art. 19º** Os contratos de prestação de serviços de telecomunicações conterão, obrigatoriamente, cláusulas de Acordo de Nível de Serviço (SLA), com os seguintes parâmetros mínimos:

> **I -** Disponibilidade mensal mínima de 99,5% (noventa e nove vírgula cinco por cento), apurada por enlace e cumulativa quando aplicada redundância ativa-ativa;
>
> **II -** Tempo médio para reparo (MTTR) máximo de 4 (quatro) horas em horário comercial e de 6 (seis) horas em horário não comercial, para falhas de classificação crítica;
>
> **III -** Latência média máxima de 30 (trinta) milissegundos para destinos nacionais relevantes (REDS, RNDS, sistemas da SESAB);
>
> **IV -** Perda de pacotes máxima de 0,1% (zero vírgula um por cento) em condições normais de operação;
>
> **V -** Penalidades contratuais progressivas pelo descumprimento dos parâmetros.

**Art. 20º** É obrigatória a separação lógica entre a rede sem fio corporativa (assistencial e administrativa) e a rede sem fio destinada a pacientes e visitantes, com SSIDs distintos, VLANs segregadas e políticas de segurança específicas, observada a IN nº 04/2024 desta CGTICS.

**Art. 21º** As unidades manterão Plano de Continuidade do Negócio (PCN) e Plano de Recuperação de Desastres (DRP) documentados, com testes anuais e revisões periódicas, contemplando, no mínimo, cenários de indisponibilidade do PEP, falhas de conectividade, queda de energia, incêndio, ataques cibernéticos e indisponibilidade de pessoal-chave.

**CAPÍTULO VII – DA SEGURANÇA E DA CIBERSEGURANÇA**

**Art. 22º** As unidades da Rede Indireta implementarão, no mínimo, os seguintes controles cibernéticos, sem prejuízo dos requisitos da IN nº 04/2024 e da IN nº 17/2026:

> **I -** Firewall Next-Generation (NGFW) de borda, com funcionalidades de IDS/IPS, controle de aplicações, filtragem de URL, inspeção SSL e proteção contra ameaças avançadas;
>
> **II -** Solução de proteção de endpoints (EDR – Endpoint Detection and Response), instalada em todas as estações de trabalho e servidores, com gerenciamento centralizado;
>
> **III -** Solução anti-spam e anti-phishing para o serviço de correio eletrônico;
>
> **IV -** Solução de gerenciamento de eventos e informações de segurança (SIEM), com coleta centralizada de logs e correlação de eventos, integrada, quando disponível, ao SOC institucional definido pela SAEB ou pela CGTICS;
>
> **V -** Mecanismo de proteção contra DDoS (negação de serviço distribuída), provido pela operadora de telecomunicações ou por solução em nuvem, para serviços expostos à internet;
>
> **VI -** Política formal de gestão de vulnerabilidades, com varreduras automatizadas trimestrais, priorização baseada em risco e prazos definidos para mitigação;
>
> **VII -** Política formal de gestão de patches, com aplicação tempestiva de correções de segurança em sistemas operacionais, aplicações, firmwares de dispositivos e equipamentos médicos conectados.

**Art. 23º** A segmentação da rede será implementada por meio de VLANs lógicas e segmentos físicos quando apropriado, observando-se, no mínimo, a separação entre:

> **I -** Rede assistencial e clínica;
>
> **II -** Rede administrativa e financeira;
>
> **III -** Rede de dispositivos médicos e equipamentos clínicos conectados;
>
> **IV -** Rede de dispositivos de Internet das Coisas (IoT) e automação predial;
>
> **V -** Rede de visitantes e pacientes;
>
> **VI -** Rede de servidores e infraestrutura crítica.

**Art. 24º** A política de backup observará, no mínimo:

> **I -** Regra 3-2-1: três cópias dos dados, em pelo menos duas mídias distintas, com ao menos uma cópia armazenada em sítio geograficamente distinto;
>
> **II -** Periodicidade compatível com o objetivo de ponto de recuperação (RPO) definido para cada sistema, sendo o RPO máximo de 24 (vinte e quatro) horas para sistemas críticos e de 4 (quatro) horas para o PEP em produção;
>
> **III -** Objetivo de tempo de recuperação (RTO) máximo de 4 (quatro) horas para sistemas críticos;
>
> **IV -** Cópia imutável (immutable backup) ou backup com proteção contra ransomware como medida obrigatória adicional;
>
> **V -** Testes de restauração formalizados, no mínimo, semestralmente, com registro dos resultados;
>
> **VI -** Criptografia dos arquivos de backup em repouso, com gestão segura das chaves.

**Art. 25º** A gestão de identidades e acessos observará, no mínimo:

> **I -** Diretório centralizado (Active Directory, LDAP corporativo ou solução equivalente);
>
> **II -** Autenticação individual e nominal, vedados usuários genéricos compartilhados;
>
> **III -** Autenticação multifator (MFA) obrigatória para acessos remotos via VPN, acessos a sistemas que tratem dados pessoais sensíveis e para todas as contas com privilégios administrativos;
>
> **IV -** Política de senhas alinhada ao NIST SP 800-63B, com tamanho mínimo, vedação a senhas reconhecidamente comprometidas e bloqueio após tentativas malsucedidas;
>
> **V -** Provisionamento e desprovisionamento automatizados de acessos, integrados aos eventos de admissão, movimentação e desligamento, conforme IN nº 13/2026;
>
> **VI -** Revisão semestral dos perfis de acesso (recertificação), com remoção dos acessos desnecessários.

**Art. 26º** É obrigatória a realização de teste de intrusão (penetration test) anual em sistemas e infraestrutura expostos à internet, por empresa especializada distinta da que opera a infraestrutura, com plano de remediação acompanhado pela CGTICS.

**Art. 27º** Incidentes de segurança serão tratados nos termos do Capítulo IX da IN nº 17/2026, com comunicação imediata à CGTICS e ao Encarregado pelo Tratamento de Dados Pessoais da SESAB.

**CAPÍTULO VIII – DO PARQUE TECNOLÓGICO MÍNIMO**

**Art. 28º** O parque tecnológico das unidades da Rede Indireta observará, no mínimo, as configurações de referência constantes do Anexo II desta Instrução Normativa, admitidos ajustes para cima sempre que a evolução tecnológica e a criticidade dos serviços assim recomendarem, sendo vedada a operação com equipamentos defasados que comprometam a usabilidade, a segurança ou a produtividade.

**Art. 29º** O número mínimo de estações de trabalho será dimensionado de modo a garantir o acesso simultâneo ao PEP em todos os pontos de atendimento (consultórios, leitos, enfermarias, recepções, salas de medicação, postos de enfermagem, salas de exame, centro cirúrgico, farmácia, regulação e administrativos), evitando filas e compartilhamento que comprometam a confidencialidade.

**Art. 30º** Servidores e cargas de trabalho críticos poderão ser hospedados em data center próprio da unidade, em data center da SESAB ou em provedor de nuvem homologado, observados:

> **I -** Conformidade com a Lei Geral de Proteção de Dados e armazenamento preferencial em território nacional, salvo manifestação favorável do Encarregado da SESAB;
>
> **II -** Adoção de provedores de nuvem com certificações reconhecidas (ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, SOC 2 Tipo II ou equivalentes);
>
> **III -** Cláusulas contratuais que assegurem auditoria, portabilidade dos dados e devolução ao término do contrato;
>
> **IV -** Replicação geográfica para sítio de contingência, quando se tratar de carga crítica.

**Art. 31º** Os dispositivos médicos e equipamentos clínicos conectados (monitores multiparamétricos, eletrocardiógrafos, equipamentos de imagem, infusores e demais) deverão, sempre que tecnicamente possível, suportar integração no padrão HL7 e fornecer dados ao PEP de forma automatizada, observando o disposto na IN nº 12/2026 sobre rastreabilidade de equipamentos.

**Art. 32º** As estações de teleconsulta e telessaúde disporão de webcam de alta definição, microfone direcional ou headset profissional, iluminação adequada e largura de banda dedicada, em ambiente reservado que assegure o sigilo profissional, observada a IN nº 11/2026 desta CGTICS.

**CAPÍTULO IX – DA INFRAESTRUTURA DE REDE LÓGICA E ELÉTRICA**

**Art. 33º** A infraestrutura de cabeamento estruturado, sala de equipamentos, pontos de rede lógica, pontos de Wi-Fi, videomonitoramento e demais elementos passivos e ativos observará, no mínimo, os requisitos da IN nº 05/2024 desta CGTICS, sendo aplicável às obras de ampliação, reforma e construção de novas unidades da Rede Indireta.

**Art. 34º** A energia elétrica destinada aos equipamentos de TI será fornecida por meio de circuitos dedicados, com aterramento adequado, no-break (UPS) dimensionado para autonomia mínima compatível com a criticidade do serviço e, para unidades hospitalares e de urgência, grupo gerador automático que assegure a continuidade dos sistemas críticos.

**Art. 35º** A sala técnica destinada à hospedagem de equipamentos ativos será climatizada, com controle de acesso restrito, monitoramento de temperatura e umidade, sistema de detecção de incêndio e plano de manutenção preventiva.

**CAPÍTULO X – DA EQUIPE DE TI LOCAL E DA GOVERNANÇA**

**Art. 36º** É obrigatória, em cada unidade da Rede Indireta, a existência de Núcleo de Tecnologia da Informação – NTI, dotado de coordenador formalmente designado e de equipe técnica dimensionada conforme o porte da unidade, observados os parâmetros do Anexo III desta Instrução Normativa.

**Art. 37º** Compete ao NTI da unidade da Rede Indireta:

> **I -** Operar e manter a infraestrutura local de TIC, assegurando o cumprimento desta Instrução Normativa;
>
> **II -** Atuar como ponto focal junto à CGTICS, recebendo e cumprindo as orientações técnicas;
>
> **III -** Manter inventário atualizado dos ativos de hardware e software, das licenças e dos contratos de TIC;
>
> **IV -** Operacionalizar a gestão de identidades e acessos local, em articulação com os procedimentos corporativos da CGTICS;
>
> **V -** Apoiar a equipe assistencial e administrativa no uso do PEP e dos demais sistemas;
>
> **VI -** Reportar mensalmente, à CGTICS, os indicadores de desempenho técnico e os incidentes relevantes;
>
> **VII -** Conduzir o plano de continuidade e os testes periódicos;
>
> **VIII -** Participar das ações de capacitação e de governança de TIC promovidas pela CGTICS.

**Art. 38º** As unidades manterão inventário atualizado dos ativos de TIC e indicadores de desempenho (KPIs) integrados ao Centro de Inteligência em Saúde da Bahia – CIS-BA, incluindo, no mínimo:

> **I -** Disponibilidade mensal dos sistemas críticos;
>
> **II -** Disponibilidade mensal dos enlaces de internet;
>
> **III -** Tempo médio de atendimento e resolução de chamados;
>
> **IV -** Número de incidentes de segurança e respectivos tempos de contenção;
>
> **V -** Indicadores de adoção do PEP pelas equipes assistenciais;
>
> **VI -** Indicadores de interoperabilidade efetiva com a REDS (volume e qualidade dos dados enviados).

**CAPÍTULO XI – DA HOMOLOGAÇÃO E DOS PRAZOS DE ADEQUAÇÃO**

**Art. 39º** A CGTICS emitirá, mediante vistoria técnica e análise documental, Certificado de Conformidade Tecnológica (CCT) atestando a observância, pela unidade da Rede Indireta, dos requisitos desta Instrução Normativa.

> **§ 1º** O CCT terá validade de 24 (vinte e quatro) meses, devendo ser renovado mediante nova vistoria, sendo a sua manutenção condição para a renovação de contratos de gestão, termos de parceria, contratos de programa e instrumentos congêneres.
>
> **§ 2º** A CGTICS poderá realizar vistorias extraordinárias, motivadas por incidente, alteração relevante no parque tecnológico ou denúncia consistente.

**Art. 40º** As unidades já em operação na data de publicação desta Instrução Normativa terão os seguintes prazos máximos para a adequação plena, observada a complexidade e o porte:

> **I -** Unidades de pequeno porte: 12 (doze) meses;
>
> **II -** Unidades de médio porte: 18 (dezoito) meses;
>
> **III -** Unidades de grande porte: 24 (vinte e quatro) meses.
>
> **Parágrafo único.** Os prazos acima poderão ser excepcionalmente prorrogados, uma única vez, por até 50% (cinquenta por cento) do período original, mediante plano de adequação fundamentado e cronograma vinculante aprovado pela CGTICS.

**Art. 41º** Novos instrumentos contratuais celebrados a partir da publicação desta Instrução Normativa deverão prever, em cláusula expressa, a obrigatoriedade de pleno atendimento aos requisitos aqui dispostos, desde o início da operação, sob pena das sanções previstas no Capítulo XII.

**CAPÍTULO XII – DAS SANÇÕES**

**Art. 42º** O descumprimento desta Instrução Normativa, observado o devido processo legal, sujeitará a unidade da Rede Indireta e seus prepostos às seguintes medidas, isolada ou cumulativamente:

> **I -** Notificação formal para regularização em prazo definido pela CGTICS;
>
> **II -** Bloqueio temporário de integrações com sistemas estruturantes da SESAB, com manutenção apenas dos canais essenciais à assistência ao paciente;
>
> **III -** Aplicação das sanções contratuais previstas no respectivo contrato de gestão, termo de parceria, contrato de programa ou instrumento congênere, incluindo glosas, retenções e multas;
>
> **IV -** Suspensão da renovação contratual e do Certificado de Conformidade Tecnológica;
>
> **V -** Comunicação à Auditoria-Geral do SUS-BA, à Controladoria-Geral do Estado e ao Tribunal de Contas, quando aplicável;
>
> **VI -** Demais sanções previstas nas IN nº 02/2024, IN nº 09/2024 e IN nº 17/2026 desta CGTICS, e na legislação aplicável.

**CAPÍTULO XIII – DAS DISPOSIÇÕES FINAIS**

**Art. 43º** As Superintendências da SESAB responsáveis pela gestão dos contratos com entidades da Rede Indireta deverão revisar os instrumentos vigentes para incluir cláusulas que materializem as obrigações desta Instrução Normativa e prevejam as sanções aplicáveis ao descumprimento, observando a IN nº 02/2024.

**Art. 44º** A CGTICS prestará apoio técnico às unidades da Rede Indireta na implantação dos requisitos desta Instrução Normativa, em especial quanto à adoção do AGHUse, à integração com a REDS, à utilização do STT e às boas práticas de segurança da informação.

**Art. 45º** Os anexos referidos nesta Instrução Normativa fazem parte integrante do presente ato e poderão ser atualizados, pela CGTICS, sempre que necessário para refletir a evolução tecnológica, observado o princípio do não retrocesso.

**Art. 46º** Os casos omissos e as situações excepcionais serão dirimidos pela Coordenação-Geral da CGTICS, em articulação com a Coordenação de Planejamento de TIC, a Coordenação de Infraestrutura, a Coordenação de Sistemas, a Coordenação de Suporte Técnico, a Coordenação de Tecnologia da Informação e Comunicação e o Gabinete da SESAB.

**Art. 47º** Esta Instrução Normativa entra em vigor na data de sua publicação, revogando-se as disposições em contrário.

**ANEXO I – BANDA MÍNIMA REFERENCIAL POR PORTE DA UNIDADE**

| **Porte**     | **Características**                                                                      | **Banda mínima principal**                   | **Banda mínima de contingência**               |
|---------------|------------------------------------------------------------------------------------------|----------------------------------------------|------------------------------------------------|
| Pequeno       | Atendimento ambulatorial, posto de saúde, até 50 leitos ou equivalente                   | 200 Mbps simétricos                          | 100 Mbps simétricos                            |
| Médio         | Hospital ou policlínica de 51 a 150 leitos ou equivalente                                | 500 Mbps simétricos                          | 200 Mbps simétricos                            |
| Grande        | Hospital com mais de 151 leitos, UTI, centro cirúrgico, urgência e emergência            | 1 Gbps simétrico                             | 500 Mbps simétricos                            |
| Especializado | Unidades com forte demanda de imagem (PACS), telessaúde intensiva, oncologia ou pesquisa | A definir pela CGTICS, não inferior a 1 Gbps | A definir pela CGTICS, não inferior a 500 Mbps |

Nota: os valores constantes deste Anexo I são referenciais mínimos. Estudos de tráfego e a evolução do uso de telessaúde, imagem, REDS e demais serviços poderão demandar dimensionamento superior, mediante orientação técnica da CGTICS.

**ANEXO II – CONFIGURAÇÕES MÍNIMAS DO PARQUE TECNOLÓGICO**

As configurações abaixo são referenciais mínimos para aquisição e operação. A CGTICS atualizará periodicamente este Anexo de modo a refletir a evolução do mercado e o princípio do não retrocesso.

| **Item**                    | **Especificação mínima de referência**                                                                                                                                                                                            |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Estação de trabalho         | Processador moderno de classe corporativa (i5/Ryzen 5 ou superior, geração vigente), 16 GB RAM, SSD 256 GB, monitor mínimo 21,5", interface gráfica adequada à interface clínica, Windows 11 Pro ou Linux corporativo homologado. |
| Notebook clínico            | Processador i5/Ryzen 5 ou superior, 16 GB RAM, SSD 256 GB, bateria mínima de 6 horas, webcam HD integrada, certificação de uso institucional.                                                                                     |
| Workstation de imagem       | Processador i7/Ryzen 7 ou superior, 32 GB RAM, SSD NVMe 512 GB, GPU dedicada, monitor diagnóstico calibrado quando aplicável (≥ 3 MP para radiologia geral, ≥ 5 MP para mamografia).                                              |
| Servidor local              | Processador classe Xeon ou EPYC, mínimo 64 GB RAM, armazenamento RAID 10 ou superior, fontes redundantes, gerenciamento out-of-band (iLO/iDRAC/IMM).                                                                              |
| Switch de acesso            | Gerenciável, gigabit, PoE+ quando atender pontos de acesso, suporte a VLANs, SNMP, syslog, padrão CAT 6 conforme IN nº 05/2024.                                                                                                   |
| Firewall NGFW               | Throughput compatível com a banda contratada, IDS/IPS, controle de aplicações, inspeção SSL, filtragem de URL, antimalware, alta disponibilidade em cluster ativo-passivo para unidades de médio e grande porte.                  |
| Ponto de acesso Wi-Fi       | Wi-Fi 6 (802.11ax), suporte a múltiplos SSIDs, isolamento entre SSIDs, autenticação WPA3 ou 802.1X para rede corporativa, gestão centralizada (controladora ou nuvem).                                                            |
| Equipamento de teleconsulta | Webcam Full HD, microfone direcional ou headset profissional com cancelamento de ruído, iluminação adequada, sala reservada e acusticamente tratada quando possível.                                                              |
| No-break (UPS)              | Autonomia mínima de 30 minutos para estações de trabalho críticas e de 60 minutos para servidores; complementação por grupo gerador para unidades hospitalares e de urgência.                                                     |

**ANEXO III – DIMENSIONAMENTO MÍNIMO DO NÚCLEO DE TI**

| **Porte da Unidade** | **Composição mínima do NTI**                                                                                                                                                                |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pequeno              | 1 (um) Coordenador de TI e 1 (um) Técnico de Suporte, com possibilidade de cobertura em regime de plantão remoto pactuado com a CGTICS.                                                     |
| Médio                | 1 (um) Coordenador de TI, 2 (dois) Técnicos de Suporte e 1 (um) Analista de Sistemas, com regime de plantão local nas 24 horas para unidades com pronto atendimento.                        |
| Grande               | 1 (um) Coordenador de TI, equipe técnica dimensionada para cobertura 24x7, profissionais distintos para suporte, infraestrutura e sistemas, e referente local para segurança da informação. |

A composição constante deste Anexo III é referencial. A unidade poderá dimensionar equipe superior conforme a complexidade do seu parque, sua carga assistencial e as recomendações técnicas da CGTICS.
