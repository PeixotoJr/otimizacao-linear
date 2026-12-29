#!/usr/bin/env bash
# Executa todos os exemplos python/topicos/tNN/exemplo.py e informa falhas.
# Uso: bash scripts/executar-exemplos.sh
set -uo pipefail
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ" || exit 2
shopt -s nullglob
exemplos=(python/topicos/t*/exemplo.py)
if [ ${#exemplos[@]} -eq 0 ]; then
    echo "Nenhum exemplo encontrado em python/topicos/ (previstos a partir da Fase 2)."
    exit 0
fi
falhas=0
for ex in "${exemplos[@]}"; do
    printf '== %s ... ' "$ex"
    if saida=$(python "$ex" 2>&1); then
        echo "ok"
    else
        echo "FALHOU"; echo "$saida" | tail -n 20; falhas=$((falhas + 1))
    fi
done
echo "${#exemplos[@]} exemplo(s) executado(s), $falhas falha(s)."
exit "$falhas"
