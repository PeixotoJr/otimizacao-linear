#!/usr/bin/env bash
# Compila os decks Beamer com pdflatex + biber e aponta erros e avisos relevantes.
# Os decks ficam em slides/capNN/*.tex e usam o template em slides/libs/
# (\documentclass{libs/unifor_format}); por isso a compilação roda a partir de slides/.
# Uso: bash scripts/compilar-beamer.sh [--estrito] [slides/capNN ...]
#   --estrito  (CI) também falha com conteúdo que excede o frame (Overfull \vbox),
#              citações/referências indefinidas ou erro do biber.
# No GitHub Actions, emite anotações (::error/::warning) e um resumo do passo.
set -uo pipefail
estrito=0
if [ "${1:-}" = "--estrito" ]; then estrito=1; shift; fi
anotar() { [ -n "${GITHUB_ACTIONS:-}" ] && echo "::$1 file=$2::$3"; return 0; }
resumo() { [ -n "${GITHUB_STEP_SUMMARY:-}" ] && echo "$1" >> "$GITHUB_STEP_SUMMARY"; return 0; }
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SLIDES="$RAIZ/slides"
cd "$SLIDES" || exit 2
shopt -s nullglob

for cmd in pdflatex biber; do
    command -v "$cmd" >/dev/null || { echo "Erro: '$cmd' não encontrado. Instale o TeX Live."; exit 2; }
done

if [ $# -gt 0 ]; then
    pastas=(); for p in "$@"; do pastas+=("$(basename "$p")"); done
else
    pastas=(cap[0-9][0-9] deck-sintese)
fi

decks=()
for p in "${pastas[@]}"; do
    [ -d "$p" ] || { echo "Aviso: pasta slides/$p não existe."; continue; }
    for f in "$p"/*.tex; do decks+=("$f"); done
done
if [ ${#decks[@]} -eq 0 ]; then
    echo "Nenhum deck .tex encontrado em slides/ (migração prevista na Fase 2)."
    exit 0
fi

falhas=0
resumo "| Deck | Páginas | Overfull vbox | Overfull hbox | Indefinidas | Situação |"
resumo "|---|---|---|---|---|---|"
for tex in "${decks[@]}"; do
    dir="$(dirname "$tex")"; nome="$(basename "$tex" .tex)"; log="$dir/$nome.log"
    printf '== %s\n' "$tex"
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$dir" "$tex" >/dev/null 2>&1
    erro_biber=0
    if grep -q '\\abx@aux' "$dir/$nome.aux" 2>/dev/null || grep -q 'biblatex' "$dir/$nome.bcf" 2>/dev/null; then
        if ! biber --input-directory "$dir" --output-directory "$dir" "$nome" >"$dir/$nome.biber.txt" 2>&1; then
            echo "   aviso: biber retornou erro (ver $dir/$nome.biber.txt)"; erro_biber=1
        fi
    fi
    pdflatex -interaction=nonstopmode -output-directory="$dir" "$tex" >/dev/null 2>&1
    pdflatex -interaction=nonstopmode -output-directory="$dir" "$tex" >/dev/null 2>&1
    if [ ! -f "$dir/$nome.pdf" ] || grep -q '^!' "$log"; then
        echo "   ERRO de compilação:"; grep -A3 '^!' "$log" | head -n 20
        anotar error "slides/$tex" "erro de compilação: $(grep -m1 '^!' "$log")"
        resumo "| \`$tex\` | — | — | — | — | erro de compilação |"
        falhas=$((falhas + 1)); continue
    fi
    paginas=$(grep -oE 'Output written on .* \(([0-9]+) pages?' "$log" | grep -oE '[0-9]+ pages?' || true)
    echo "   PDF gerado: $dir/$nome.pdf ($paginas)"
    vbox=$(grep -c 'Overfull \\vbox' "$log" || true)
    hbox=$(grep -c 'Overfull \\hbox' "$log" || true)
    indef=$(grep -cE 'Citation .* undefined|undefined references' "$log" || true)
    echo "   avisos: Overfull vbox=$vbox | Overfull hbox=$hbox | citações/referências indefinidas=$indef"
    situacao="ok"
    if [ "$vbox" -gt 0 ]; then
        echo "   atenção: conteúdo excede a altura de algum frame"
        anotar "$([ $estrito -eq 1 ] && echo error || echo warning)" "slides/$tex" "$vbox Overfull \\vbox (conteúdo excede o frame)"
    fi
    [ "$indef" -gt 0 ] && anotar "$([ $estrito -eq 1 ] && echo error || echo warning)" "slides/$tex" "$indef citação/referência indefinida"
    [ "$hbox" -gt 0 ] && anotar warning "slides/$tex" "$hbox Overfull \\hbox"
    if [ $estrito -eq 1 ] && { [ "$vbox" -gt 0 ] || [ "$indef" -gt 0 ] || [ "$erro_biber" -eq 1 ]; }; then
        situacao="reprovado (modo estrito)"; falhas=$((falhas + 1))
    fi
    resumo "| \`$tex\` | ${paginas:-?} | $vbox | $hbox | $indef | $situacao |"
done
echo "${#decks[@]} deck(s), $falhas com erro."
exit "$falhas"
