#!/usr/bin/env bash
#
# Tests the manuscript scripts against throwaway book projects.
# Needs bash and python3. Uses pandoc and pwsh when they are on PATH.

set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BANK="$REPO/book-writer/assets/book-memory-bank"
WORK="$(mktemp -d)"
trap 'chmod -R u+rw "$WORK" 2>/dev/null; rm -rf "$WORK"' EXIT

PASSED=0
FAILED=0
pass() { PASSED=$((PASSED + 1)); echo "  ok    $1"; }
fail() { FAILED=$((FAILED + 1)); echo "  FAIL  $1"; }
check() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1 (expected '$3', got '$2')"; fi; }

new_book() {
    BOOK="$WORK/$1"
    mkdir -p "$BOOK/Capitulos"
    cp -R "$BANK" "$BOOK/Memoria_do_Livro"
    cd "$BOOK" || exit 1
}
write() { printf '%b' "$2" > "Capitulos/$1.md"; }
bodies() { grep -o 'BODY-[A-Za-z0-9_-]*' Manuscrito/LIVRO_COMPILADO.md | sed 's/BODY-//' | tr '\n' ' ' | sed 's/ $//'; }

run_combine_suite() {
    local label="$1" strict="$2"; shift 2
    local combine=("$@")
    echo "combine ($label)"

    new_book "$label-order"
    for name in Epilogo Capitulo10 Interludio02 Capitulo02 Capitulo01 Prologo; do write "$name" "BODY-$name\n"; done
    "${combine[@]}" >/dev/null 2>&1
    check "reading order" "$(bodies)" "Prologo Capitulo01 Capitulo02 Interludio02 Capitulo10 Epilogo"

    new_book "$label-portuguese-only"
    write "Prólogo" "BODY-prologo\n"
    write "Capítulo01" "BODY-one\n"
    write "Interlúdio01" "BODY-interludio\n"
    write "Epílogo" "BODY-epilogo\n"
    for name in Chapter02 Prologue Interlude01 Epilogue; do write "$name" "BODY-unwanted\n"; done
    local output; output="$("${combine[@]}" 2>&1)"
    check "accented Portuguese chapters compiled in order" "$(bodies)" "prologo one interludio epilogo"
    for name in Chapter02 Prologue Interlude01 Epilogue; do
        case "$output" in *"Ignorando $name.md"*) pass "$name reported as unrecognized" ;; *) fail "$name reported as unrecognized" ;; esac
    done

    new_book "$label-names"
    write "capitulo-1" "BODY-one\n"; write "Capitulo_2" "BODY-two\n"; write "Capitulo 10 - A Estrada" "BODY-ten\n"; write "Capitulo3" "BODY-three\n"
    "${combine[@]}" >/dev/null 2>&1
    check "mixed names sort by number" "$(bodies)" "one two three ten"

    new_book "$label-old"
    write Capitulo01 "BODY-keep\n"; write Capitulo01_antigo "BODY-old\n"; write "Capitulo01 (copia)" "BODY-copy\n"; write "Capitulo 2 - Velhos Amigos" "BODY-title\n"
    output="$("${combine[@]}" 2>&1)"
    check "old copies skipped, real titles kept" "$(bodies)" "keep title"
    case "$output" in *Capitulo01_antigo*) pass "skipped file is reported" ;; *) fail "skipped file is reported" ;; esac

    new_book "$label-dup"
    write Capitulo01 "BODY-a\n"; write Capitulo1 "BODY-b\n"
    "${combine[@]}" >/dev/null 2>&1
    check "duplicate chapter number stops" "$?" "1"

    new_book "$label-gap"
    write Capitulo01 "x\n"; write Capitulo04 "x\n"
    output="$("${combine[@]}" 2>&1)"
    case "$output" in *"ausentes: 2-3"*) pass "gap is reported" ;; *) fail "gap is reported" ;; esac

    new_book "$label-keep"
    mkdir -p Manuscrito Capitulos; echo PREVIOUS > Manuscrito/LIVRO_COMPILADO.md
    "${combine[@]}" >/dev/null 2>&1
    check "no chapters is an error" "$?" "1"
    check "previous output kept on failure" "$(cat Manuscrito/LIVRO_COMPILADO.md)" "PREVIOUS"

    new_book "$label-flags"
    write Capitulo01 "Texto [PESQUISA NECESSARIA: uma data]\n"
    "${combine[@]}" "$strict" >/dev/null 2>&1
    check "strict stops on research flags" "$?" "3"
    "${combine[@]}" >/dev/null 2>&1
    check "normal run allows flags" "$?" "0"

    new_book "$label-scene"
    write Capitulo01 "# Capítulo 1\n\nPrimeira cena.\n---\nSegunda cena.\n\n\`\`\`\n---\n\`\`\`\n"
    "${combine[@]}" >/dev/null 2>&1
    check "scene break gets blank lines" "$(grep -n -x -e '---' Manuscrito/LIVRO_COMPILADO.md | head -1 | cut -d: -f1)" "5"
    check "line before scene break is blank" "$(sed -n 4p Manuscrito/LIVRO_COMPILADO.md)" ""
    check "line after scene break is blank" "$(sed -n 6p Manuscrito/LIVRO_COMPILADO.md)" ""
    check "code block untouched" "$(grep -A1 -F '```' Manuscrito/LIVRO_COMPILADO.md | sed -n 2p)" "---"

    new_book "$label-fence"
    write Capitulo01 "~~~~\n~~~\n---\n~~~~\n\nPrimeira cena.\n---\nSegunda cena.\n"
    "${combine[@]}" >/dev/null 2>&1
    check "shorter marker stays inside code block" "$(sed -n 2,4p Manuscrito/LIVRO_COMPILADO.md | tr '\n' ' ')" "~~~ --- ~~~~ "
    check "scene break works after nested code block" "$(sed -n 6,10p Manuscrito/LIVRO_COMPILADO.md | tr '\n' '|')" "Primeira cena.||---||Segunda cena.|"

    new_book "$label-empty"
    mkdir -p Manuscrito; echo PREVIOUS > Manuscrito/LIVRO_COMPILADO.md
    write Capitulo01 ""; write Capitulo02 "  \n\n"
    "${combine[@]}" >/dev/null 2>&1
    check "all-empty book is an error" "$?" "1"
    check "all-empty book keeps previous output" "$(cat Manuscrito/LIVRO_COMPILADO.md)" "PREVIOUS"

    new_book "$label-one-empty"
    write Capitulo01 "BODY-one\n"; write Capitulo02 ""; write Capitulo03 "BODY-three\n"
    output="$("${combine[@]}" 2>&1)"
    check "empty chapter does not stop the book" "$?" "0"
    check "empty chapter skipped" "$(bodies)" "one three"
    check "empty chapter adds no blank page" "$(grep -c 'page-break-before' Manuscrito/LIVRO_COMPILADO.md)" "1"
    case "$output" in *"Capitulo02.md (o arquivo está vazio)"*) pass "empty chapter is reported" ;; *) fail "empty chapter is reported" ;; esac
    check "no temp files or folders left" "$(find Manuscrito -name '.*' | wc -l | tr -d ' ')" "0"

    new_book "$label-unicode"
    write Capitulo01 "Caf\xc3\xa9 \xe2\x80\x94 cora\xc3\xa7\xc3\xa3o\n"
    "${combine[@]}" >/dev/null 2>&1
    check "unicode preserved" "$(cat Manuscrito/LIVRO_COMPILADO.md)" "$(printf 'Caf\xc3\xa9 \xe2\x80\x94 cora\xc3\xa7\xc3\xa3o')"
    check "no byte order mark" "$(head -c 3 Manuscrito/LIVRO_COMPILADO.md | od -An -tx1 | tr -d ' ')" "436166"
}

run_combine_suite bash --strict bash Memoria_do_Livro/Producao/Scripts/combine_chapters.sh

if command -v pwsh >/dev/null 2>&1; then
    run_combine_suite powershell -Strict pwsh -NoProfile -File Memoria_do_Livro/Producao/Scripts/combine_chapters.ps1
elif command -v powershell >/dev/null 2>&1; then
    run_combine_suite powershell -Strict powershell -NoProfile -ExecutionPolicy Bypass -File Memoria_do_Livro/Producao/Scripts/combine_chapters.ps1
else
    echo "combine (powershell): SKIPPED, PowerShell not found"
fi

echo "docx"
GENERATE=Memoria_do_Livro/Producao/Scripts/generate_docx.sh
NO_PANDOC="$WORK/no-pandoc"
case "$(uname -s)" in
    MINGW*|MSYS*)
        git_bin="$(dirname "$(command -v bash)")"
        if ! PATH="$git_bin" command -v pandoc >/dev/null 2>&1; then NO_PANDOC="$git_bin"; fi
        ;;
esac
if [ "$NO_PANDOC" = "$WORK/no-pandoc" ]; then
    mkdir -p "$NO_PANDOC"
    for tool in bash dirname; do ln -s "$(command -v "$tool")" "$NO_PANDOC/$tool"; done
fi

new_book docx-missing
write Capitulo01 "x\n"; mkdir -p Manuscrito; echo PREVIOUS > Manuscrito/LIVRO.docx
PATH="$NO_PANDOC" bash "$GENERATE" --no-open >/dev/null 2>&1
check "missing Pandoc is an error" "$?" "1"
check "missing Pandoc keeps previous docx" "$(cat Manuscrito/LIVRO.docx)" "PREVIOUS"

if command -v pandoc >/dev/null 2>&1; then
    new_book docx-empty
    mkdir -p Manuscrito; echo PREVIOUS > Manuscrito/LIVRO.docx
    bash "$GENERATE" --no-open >/dev/null 2>&1
    check "no chapters keeps previous docx" "$(cat Manuscrito/LIVRO.docx)" "PREVIOUS"

    new_book docx-flags
    write Capitulo01 "Texto [PESQUISA NECESSARIA: uma data]\n"; mkdir -p Manuscrito; echo PREVIOUS > Manuscrito/LIVRO.docx
    bash "$GENERATE" --no-open >/dev/null 2>&1
    check "final build stops on flags" "$?" "3"
    check "flags keep previous docx" "$(cat Manuscrito/LIVRO.docx)" "PREVIOUS"
    bash "$GENERATE" --draft --no-open >/dev/null 2>&1
    check "draft build allows flags" "$?" "0"
    if [ -f Manuscrito/LIVRO_RASCUNHO.docx ]; then pass "draft file written"; else fail "draft file written"; fi

    new_book docx-real
    write Prologo "# Prólogo\n\nAbertura.\n"
    write Capitulo01 "# Capítulo 1\n\nPrimeira cena.\n---\nSegunda cena.\n"
    write Capitulo02 "# Capítulo 2\n\nTexto.\n"
    bash "$GENERATE" --no-open >/dev/null 2>&1
    check "docx build succeeds" "$?" "0"
    PYTHON=python3
    if ! "$PYTHON" -c 'import sys; assert sys.version_info >= (3, 8)' >/dev/null 2>&1; then PYTHON=python; fi
    result="$("$PYTHON" - <<'PY'
import re, zipfile
xml = zipfile.ZipFile('Manuscrito/LIVRO.docx').read('word/document.xml').decode()
breaks = len(re.findall(r'w:br w:type="page"', xml))
headings = len(re.findall(r'w:pStyle w:val="Heading2"', xml))
print(breaks, headings)
PY
)"
    check "two page breaks, no false headings" "$result" "2 0"
    leftovers="$(find Manuscrito -name '.*' -type f | wc -l | tr -d ' ')"
    check "no temp files left" "$leftovers" "0"
else
    echo "docx conversion: SKIPPED, pandoc not found"
fi

echo
echo "$PASSED passed, $FAILED failed"
[ "$FAILED" -eq 0 ]