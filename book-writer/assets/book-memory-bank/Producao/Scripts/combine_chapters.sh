#!/usr/bin/env bash
#
# Compila os capítulos em Manuscrito/LIVRO_COMPILADO.md.
#
# Ordem: prólogo, capítulos 1..N (InterludioN após CapituloN) e epílogo.
# Os nomes podem usar espaços, sublinhados ou hífens: Capitulo01.md, capitulo-1.md,
# "Capitulo 1 - A Estrada.md". Cópias como Capitulo01_antigo.md são ignoradas.
#
# Uso: combine_chapters.sh [--strict]
#   --strict  Interrompe a compilação se houver [PESQUISA NECESSARIA].
#
# Códigos: 0 sucesso, 1 erro de compilação, 2 opção inválida, 3 pesquisa pendente.
# O LIVRO_COMPILADO.md anterior só é substituído após uma compilação bem-sucedida.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
CHAPTERS_DIR="$PROJECT_ROOT/Capitulos"
MANUSCRIPT_DIR="$PROJECT_ROOT/Manuscrito"
OUTPUT_FILE="$MANUSCRIPT_DIR/LIVRO_COMPILADO.md"
FRONT_MATTER_FILE="$PROJECT_ROOT/Elementos_Iniciais.md"
BACK_MATTER_FILE="$PROJECT_ROOT/Elementos_Finais.md"
PAGE_BREAK="<div style='page-break-before: always;'></div>"
FLAG='[PESQUISA NECESSARIA'

STRICT=0
for arg in "$@"; do
    case "$arg" in
        --strict) STRICT=1 ;;
        -h|--help) sed -n '3,13p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "Opção desconhecida: $arg (use --help para obter ajuda)" >&2; exit 2 ;;
    esac
done

info() { echo "$1"; }
warn() { echo "Aviso: $1" >&2; }
die() { echo "Erro: $1" >&2; exit 1; }

# Prints "section number order" for a recognized name, "retired" for an old
# copy, and nothing for a file that is not part of the book.
classify() {
    local stem rest section number order
    stem="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')"
    if [[ "$stem" =~ ^pr(o|ó|Ó)logo(.*)$ ]]; then
        section=0; number=0; order=0; rest="${BASH_REMATCH[2]}"
    elif [[ "$stem" =~ ^cap(i|í|Í)tulo[[:space:]_.-]*([0-9]+)(.*)$ ]]; then
        section=1; number=$((10#${BASH_REMATCH[2]})); order=0; rest="${BASH_REMATCH[3]}"
    elif [[ "$stem" =~ ^interl(u|ú|Ú)dio[[:space:]_.-]*([0-9]+)(.*)$ ]]; then
        section=1; number=$((10#${BASH_REMATCH[2]})); order=1; rest="${BASH_REMATCH[3]}"
    elif [[ "$stem" =~ ^ep(i|í|Í)logo(.*)$ ]]; then
        section=2; number=0; order=0; rest="${BASH_REMATCH[2]}"
    else
        return 0
    fi

    rest="${rest//[()]/ }"
    while [[ "$rest" =~ ^[[:space:]_.-](.*)$ ]]; do rest="${BASH_REMATCH[1]}"; done
    while [[ "$rest" =~ ^(.*)[[:space:]_.-]$ ]]; do rest="${BASH_REMATCH[1]}"; done
    if [[ "$rest" =~ ^(antigo|rascunho|backup|copia|copy|bak|draft|old|reserva|arquivo|anterior|prev|previous|archive|wip|v[0-9]+|rev[0-9]*)([[:space:]_.-]*[0-9]+)?$ ]]; then
        echo "retired"
    else
        echo "$section $number $order"
    fi
}

# Puts blank lines around "---" so Pandoc reads a scene break, not a heading.
normalize_scene_breaks() {
    awk '
    function emit(text) {
        if (need_blank && text != "") print ""
        need_blank = 0
        print text
        previous = text
    }
    function scene_break() {
        if (previous != "") print ""
        print "---"
        previous = "---"
        need_blank = 1
    }
    {
        line = $0
        sub(/\r$/, "", line)
        if (NR == 1 && line ~ /^ *--- *$/) { pending = 1; next }
        if (pending) {
            pending = 0
            if (line ~ /^[A-Za-z0-9_-]+:/) { print "---"; in_yaml = 1 } else scene_break()
        }
        if (in_yaml) {
            print line
            if (line ~ /^(---|\.\.\.) *$/) { in_yaml = 0; previous = line }
            next
        }
        if (match(line, /^ ? ? ?(```+|~~~+)/)) {
            marker = substr(line, RSTART, RLENGTH)
            rest = substr(line, RSTART + RLENGTH)
            gsub(/ /, "", marker)
            if (!fence_length) {
                fence_char = substr(marker, 1, 1)
                fence_length = length(marker)
                emit(line)
                next
            }
            if (substr(marker, 1, 1) == fence_char && length(marker) >= fence_length && rest ~ /^[ \t]*$/) {
                fence_length = 0
                emit(line)
                next
            }
        }
        if (!fence_length && line ~ /^ *--- *$/) { scene_break(); next }
        emit(line)
    }
    END { if (pending) print "---" }
    ' "$1"
}

[ -d "$CHAPTERS_DIR" ] || die "Pasta de capítulos não encontrada em $CHAPTERS_DIR"
mkdir -p "$MANUSCRIPT_DIR"

INDEX="$(mktemp "$MANUSCRIPT_DIR/.chapters.XXXXXX")"
TEMP_OUTPUT="$(mktemp "$MANUSCRIPT_DIR/.combined.XXXXXX")"
SNAPSHOT_DIR="$(mktemp -d "$MANUSCRIPT_DIR/.sources.XXXXXX")"
trap 'rm -rf "$INDEX" "$TEMP_OUTPUT" "$SNAPSHOT_DIR"' EXIT

shopt -s nullglob
for file in "$CHAPTERS_DIR"/*.md; do
    name="$(basename "$file")"
    key="$(classify "${name%.md}")"
    case "$key" in
        "") warn "Ignorando $name (o nome não corresponde a prólogo, capítulo, interlúdio ou epílogo)" ;;
        retired) warn "Ignorando $name (parece uma cópia antiga)" ;;
        *) printf '%s\t%s\n' "$key" "$file" >> "$INDEX" ;;
    esac
done

[ -s "$INDEX" ] || die "Nenhum capítulo encontrado em $CHAPTERS_DIR"

SORTED="$(LC_ALL=C sort -t ' ' -k1,1n -k2,2n -k3,3n "$INDEX")"

DUPLICATES="$(printf '%s\n' "$SORTED" | cut -f1 | uniq -d)"
if [ -n "$DUPLICATES" ]; then
    while IFS= read -r key; do
        echo "Erro: estes arquivos ocupam a mesma posição no livro:" >&2
        printf '%s\n' "$SORTED" | awk -F '\t' -v k="$key" '$1 == k { print "  " $2 }' >&2
    done <<< "$DUPLICATES"
    exit 1
fi

FILES=()
while IFS=$'\t' read -r _ file; do FILES+=("$file"); done <<< "$SORTED"

GAPS="$(printf '%s\n' "$SORTED" | cut -f1 | awk '
    $1 == 1 && $3 == 0 { if (seen && $2 > last + 1) printf "%d-%d ", last + 1, $2 - 1; last = $2; seen = 1 }')"
[ -z "$GAPS" ] || warn "Números de capítulo ausentes: $GAPS"

SOURCES=()
[ ! -f "$FRONT_MATTER_FILE" ] || SOURCES+=("$FRONT_MATTER_FILE")
SOURCES+=("${FILES[@]}")
[ ! -f "$BACK_MATTER_FILE" ] || SOURCES+=("$BACK_MATTER_FILE")

# Check and assemble the same copy of each file, even if a chapter is edited mid-build.
SNAPSHOTS=()
for index in "${!SOURCES[@]}"; do
    file="${SOURCES[$index]}"
    [ -r "$file" ] || die "Não foi possível ler $file"
    cp "$file" "$SNAPSHOT_DIR/$index" || die "Não foi possível ler $file"
    SNAPSHOTS+=("$SNAPSHOT_DIR/$index")
done

FLAGGED=0
for index in "${!SNAPSHOTS[@]}"; do
    count="$(grep -Fc "$FLAG" "${SNAPSHOTS[$index]}" || true)"
    if [ "$count" -gt 0 ]; then
        warn "$(basename "${SOURCES[$index]}") tem $count marcador(es) [PESQUISA NECESSARIA] aberto(s)"
        FLAGGED=$((FLAGGED + count))
    fi
done
if [ "$STRICT" -eq 1 ] && [ "$FLAGGED" -gt 0 ]; then
    echo "Erro: resolva $FLAGGED marcador(es) de pesquisa antes da compilação final." >&2
    exit 3
fi

info "Compilando ${#FILES[@]} arquivo(s) de capítulo..."
for index in "${!SNAPSHOTS[@]}"; do
    if ! grep -q '[^[:space:]]' "${SNAPSHOTS[$index]}"; then
        warn "Ignorando $(basename "${SOURCES[$index]}") (o arquivo está vazio)"
        continue
    fi
    if [ -s "$TEMP_OUTPUT" ]; then
        printf '\n\n%s\n\n' "$PAGE_BREAK" >> "$TEMP_OUTPUT"
    fi
    normalize_scene_breaks "${SNAPSHOTS[$index]}" >> "$TEMP_OUTPUT"
done

[ -s "$TEMP_OUTPUT" ] || die "Todos os capítulos estão vazios. O manuscrito anterior foi preservado."

mv -f "$TEMP_OUTPUT" "$OUTPUT_FILE"

WORDS="$({ grep -Fv "$PAGE_BREAK" "$OUTPUT_FILE" || true; } | wc -w | tr -d ' ')"
info "Manuscrito concluído: $OUTPUT_FILE"
info "Arquivos de capítulo: ${#FILES[@]}. Palavras estimadas: $WORDS."
