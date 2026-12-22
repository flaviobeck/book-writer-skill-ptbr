#!/usr/bin/env bash
#
# Cria um documento Word a partir dos capítulos.
#
# Uso: generate_docx.sh [--draft] [--no-open]
#   --draft    Permitir marcadores [PESQUISA NECESSARIA] e escrever LIVRO_RASCUNHO.docx.
#   --no-open  Não abre o arquivo concluído (útil para execuções automáticas).
#
# O documento anterior só é substituído após uma conversão bem-sucedida.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
MANUSCRIPT_DIR="$PROJECT_ROOT/Manuscrito"
COMBINED_FILE="$MANUSCRIPT_DIR/LIVRO_COMPILADO.md"
REF_DOCX="$SCRIPT_DIR/reference.docx"
LUA_FILTER="$SCRIPT_DIR/page_breaks.lua"

DRAFT=0
OPEN=1
for arg in "$@"; do
    case "$arg" in
        --draft) DRAFT=1 ;;
        --no-open) OPEN=0 ;;
        -h|--help) sed -n '3,9p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "Opção desconhecida: $arg (use --help para obter ajuda)" >&2; exit 2 ;;
    esac
done

if ! command -v pandoc >/dev/null 2>&1; then
    echo "Erro: o Pandoc não está instalado. Seus arquivos não foram alterados." >&2
    echo "Instale-o a partir de https://pandoc.org/installing.html" >&2
    echo "  Mac: brew install pandoc" >&2
    echo "  Linux: sudo apt-get install pandoc" >&2
    exit 1
fi

if [ "$DRAFT" -eq 1 ]; then
    DOCX_FILE="$MANUSCRIPT_DIR/LIVRO_RASCUNHO.docx"
    bash "$SCRIPT_DIR/combine_chapters.sh"
else
    DOCX_FILE="$MANUSCRIPT_DIR/LIVRO.docx"
    status=0
    bash "$SCRIPT_DIR/combine_chapters.sh" --strict || status=$?
    if [ "$status" -ne 0 ]; then
        if [ "$status" -eq 3 ]; then
            echo "Para criar uma cópia de revisão com os marcadores, execute: generate_docx.sh --draft" >&2
        fi
        exit "$status"
    fi
fi

TEMP_DOCX="$(mktemp "$MANUSCRIPT_DIR/.book.XXXXXX")"
trap 'rm -f "$TEMP_DOCX"' EXIT

PANDOC_ARGS=(-s "$COMBINED_FILE" -o "$TEMP_DOCX" --from markdown --to docx --lua-filter="$LUA_FILTER")
if [ -f "$REF_DOCX" ]; then
    PANDOC_ARGS+=(--reference-doc="$REF_DOCX")
else
    echo "Nota: reference.docx não encontrado; será usada a formatação padrão do Pandoc."
fi

pandoc "${PANDOC_ARGS[@]}"
mv -f "$TEMP_DOCX" "$DOCX_FILE"
echo "Documento Word pronto: $DOCX_FILE"

if [ "$OPEN" -eq 1 ]; then
    if [[ "$OSTYPE" == darwin* ]]; then
        open "$DOCX_FILE" || echo "Abra $DOCX_FILE manualmente."
    elif command -v xdg-open >/dev/null 2>&1 && [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then
        xdg-open "$DOCX_FILE" >/dev/null 2>&1 || echo "Abra $DOCX_FILE manualmente."
    fi
fi
