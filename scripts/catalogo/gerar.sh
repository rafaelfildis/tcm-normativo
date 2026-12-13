#!/usr/bin/env bash
# Regenera catalogo-normativos-internos.{xlsx,csv,md} na raiz do repositório.
# Requisitos: python3 + openpyxl, pdftotext (poppler-utils), libreoffice.
set -euo pipefail
cd "$(dirname "$0")/../.."
export REPO="$PWD" WORK="${WORK:-$(mktemp -d)}"
S=scripts/catalogo
python3 $S/extrair_texto.py
python3 $S/ementa.py
python3 $S/build.py
python3 $S/export.py
