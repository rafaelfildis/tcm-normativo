# Catálogo dos normativos internos

`gerar.sh` produz, na raiz do repositório, `catalogo-normativos-internos.xlsx`, `.csv` e `.md`.

**Escopo.** Itens das categorias 04 a 17 (submenu "Legislação/Orientação Interna" do site do TCM-BA). Ficam de fora a legislação externa (01 a 03: CF, Constituição Estadual, Outras Leis) e os boletins informativos (18 e 19: outros tribunais e temas de controle externo).

**Etapas.**

1. `extrair_texto.py`: texto das 3 primeiras páginas de cada arquivo (pdftotext; LibreOffice para .doc/.odt).
2. `ementa.py`: usa o título do site quando ele já descreve o objeto. Quando o título é genérico ("ORDEM DE SERVIÇO 14 – 2026", "Portaria – BIRITINGA"), extrai do documento o bloco de ementa ou o primeiro dispositivo do "RESOLVE". OS 15 e 16/2026 e a Lei Orgânica (PDFs digitalizados, sem texto) têm ementa informada manualmente.
3. `build.py` + `classify.py` + `mun.py`: padroniza as ementas dos atos de fiscalização (sem nomes de servidores), identifica o município fiscalizado, a natureza do normativo, anotações de alteração/revogação e os temas (regras de palavras-chave em `classify.py`; o tema principal é o primeiro assunto citado na ementa).
4. `export.py`: grava planilha (abas Catálogo, Resumo por categoria, Temas, Notas), CSV e Markdown.

**Limites.** A classificação é automática: cerca de 25 itens ficam como "Outros / não classificado" (em geral ementas do tipo "Altera dispositivos da Resolução nº X") e merecem revisão manual. A coluna "Alterações / situação" registra só o que consta do título ou do cabeçalho do documento; a ausência de anotação não garante vigência.
